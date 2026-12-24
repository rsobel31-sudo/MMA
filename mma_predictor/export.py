"""Export fighter snapshots + model for the web interface (``app/``).

The page re-implements the feature, method and pattern logic in
JavaScript (``app/engine.js``) so it can recompute instantly as you edit.
``tests/test_engine_parity.py`` checks the two implementations agree.
"""

from __future__ import annotations

import dataclasses
import json
from datetime import date
from pathlib import Path
from collections import Counter
from typing import Any, Dict, List, Optional, Tuple

from .features import FEATURE_LABELS, FEATURES
from .history import DEFAULT_PRIORS, FightHistory, FighterSnapshot
from .model import PRIOR_WEIGHTS, WinModel
from .analysis import upcoming_flags
from .bios import division_label, write_bio
from .sources.events import link_names
from .intangibles import INTANGIBLE_HELP, INTANGIBLE_LABELS, INTANGIBLES
from .intangibles import WEIGHT as INTANGIBLE_WEIGHT
from .skills import CATEGORIES, RATING_HELP, SUB_LABELS

SNAPSHOT_FIELDS = (
    "elo", "fights", "wins", "losses", "age", "minutes", "stat_minutes",
    "slpm", "sapm", "sig_diff5", "str_acc", "str_def", "kd_per15", "kd_absorbed_per15",
    "td_per15", "td_acc", "td_def", "sub_per15", "ctrl_share", "ctrl_against_share",
    "win_methods", "loss_methods", "finish_rate", "ko_loss_rate", "sub_loss_rate",
    "recent_ko_losses", "late_win_rate", "five_round_fights", "form", "streak",
    "layoff_days", "sos", "quality_win_elo", "striking", "wrestling", "grappling",
    "ko_losses", "kd_absorbed", "sig_absorbed", "pedigree", "rd", "proven", "ext_rating", "fight_weight",
)


def _round(v: Any) -> Any:
    if isinstance(v, float):
        return round(v, 5)
    if isinstance(v, dict):
        return {k: _round(x) for k, x in v.items()}
    return v


def snapshot_json(s: FighterSnapshot) -> Dict[str, Any]:
    out = {k: _round(getattr(s, k)) for k in SNAPSHOT_FIELDS}
    # Sub-ratings flattened as r_<key>, the same names adjustments use.
    out.update({"r_" + k: _round(v) for k, v in s.ratings.items()})
    out.update(
        name=s.name,
        prior_wins=s.bio.prior_wins,
        prior_losses=s.bio.prior_losses,
        reach_cm=s.bio.reach_cm,
        height_cm=s.bio.height_cm,
        stance=s.bio.stance,
        dob=s.bio.dob.isoformat() if s.bio.dob else None,
        recent=[
            {
                "date": a.fight.date.isoformat(),
                "opponent": a.opponent,
                "result": {True: "W", False: "L", None: "D"}[a.result],
                "method": a.method.value,
                "round": a.fight.end_round,
                "event": a.fight.event,
            }
            for a in reversed(s.recent)
        ],
    )
    return out


def infer_weight_class(history: FightHistory, name: str, as_of: date, known: Dict[str, str]) -> Tuple[str, bool]:
    """A fighter's listed class, or else the most common class among recent opponents."""
    if name in known:
        return known[name], False
    votes: Counter = Counter()
    apps = history.appearances_before(name, as_of)
    for i, app in enumerate(reversed(apps[-6:])):
        if app.opponent in known:
            votes[known[app.opponent]] += 1.0 / (1 + i)  # recent opponents count more
    if not votes:
        return "", False
    return votes.most_common(1)[0][0], True


def export(
    history: FightHistory,
    model: Optional[WinModel] = None,
    min_fights: int = 2,
    active_years: float = 4.0,
    as_of: Optional[date] = None,
    backtest: Optional[Dict[str, Any]] = None,
    source: str = "",
    upcoming: Optional[Dict[str, Any]] = None,
    aliases: Optional[Dict[str, str]] = None,
    rankings: Optional[List[Dict[str, str]]] = None,
    insights: Optional[Dict[str, Any]] = None,
    checks: Optional[Dict[str, Dict[str, str]]] = None,
    verification: Optional[Dict[str, Any]] = None,
    outside: Optional[Dict[str, Dict[str, Any]]] = None,
    upcoming_market: Optional[List[dict]] = None,
) -> Dict[str, Any]:
    model = model or WinModel()
    as_of = as_of or history.default_date()
    known_wc = {n: b.weight_class for n, b in history.bios.items() if b.weight_class}
    fighters: List[Dict[str, Any]] = []
    picked: List[Tuple[FighterSnapshot, Dict[str, Any]]] = []
    # Fighters on upcoming cards or in the official rankings are always exported.
    dataset_names = set(history.names())
    card_names = [str(b[k]) for e in (upcoming or {}).get("events", []) for b in e.get("bouts", []) for k in ("a", "b")]
    ranked_names = [r["name"] for r in (rankings or [])]
    linked = link_names(set(card_names) | set(ranked_names), dataset_names, aliases)
    must = set(linked.values())
    for name in history.names():
        s = history.snapshot(name, as_of)
        researched = name in history.scouting.backgrounds and s.fights >= 1
        inactive = s.layoff_days is None or s.layoff_days > active_years * 365
        if name not in must and not researched and (s.fights < min_fights or inactive):
            continue
        row = snapshot_json(s)
        wc, inferred = infer_weight_class(history, name, as_of, known_wc)
        row.update(weight_class=wc, weight_class_inferred=inferred, gender=s.bio.gender,
                   division=division_label(wc, s.bio.gender),
                   weight_class_source="inferred" if inferred else (s.bio.weight_class_source or ("sherdog" if wc else "")),
                   nationality=s.bio.nationality, team=s.bio.team, height_cm=s.bio.height_cm,
                   complete=s.bio.complete)
        if checks and name in checks:
            row["checks"] = checks[name]  # how each attribute was cross-verified (verify.py)
        if outside and name in outside:
            row["fightmatrix"] = outside[name]  # Fight Matrix profile metrics
        bg = history.scouting.backgrounds.get(name)
        if bg:
            row["background"] = {"summary": bg.summary, "credentials": [dataclasses.asdict(c) for c in bg.credentials]}
        row["notes"] = [
            {"date": n.date.isoformat(), "fighter": n.fighter, "opponent": n.opponent, "category": n.category,
             "rating": n.rating, "note": n.note, "source": n.source}
            for n in history.scouting.notes if name in (n.fighter, n.opponent)
        ]
        row["history"] = [
            {"date": a.fight.date.isoformat(), "opponent": a.opponent, "result": {True: "W", False: "L", None: "D"}[a.result],
             "method": a.method.value, "round": a.fight.end_round, "time": f"{a.fight.end_seconds // 60}:{a.fight.end_seconds % 60:02d}",
             "event": a.fight.event, "opp_rating": round(a.opp_elo)}
            for a in reversed(s.all_appearances[-40:])
        ]
        picked.append((s, row))
    # Bios compare each fighter with the others in their division.
    divisions: Dict[str, List[FighterSnapshot]] = {}
    for s, row in picked:
        divisions.setdefault(row["division"], []).append(s)
    for s, row in picked:
        peers = divisions.get(row["division"], []) if row["division"] else []
        row["bio"] = write_bio(s, peers, row["division"], history.scouting.backgrounds.get(s.name))
        fighters.append(row)
    fighters.sort(key=lambda f: -f["elo"])
    # Official UFC rank(s), for comparing our order with the UFC's.
    by_name = {f["name"]: f for f in fighters}
    # Other names a fighter goes by (e.g. Bobby Green -> King Green), for search.
    for other, canonical in (aliases or {}).items():
        if not other.startswith("_") and canonical in by_name:
            by_name[canonical].setdefault("aka", []).append(other)
    for r in rankings or []:
        target = linked.get(r["name"])
        if target in by_name:
            by_name[target].setdefault("official", {})[r["system"]] = {"rank": r["rank"], "division": r["division"]}
    cards = []
    for e in (upcoming or {}).get("events", []):
        bouts = []
        for b in e.get("bouts", []):
            a_id = linked.get(str(b["a"])) if linked.get(str(b["a"])) in by_name else None
            b_id = linked.get(str(b["b"])) if linked.get(str(b["b"])) in by_name else None
            row = dict(b, a_id=a_id, b_id=b_id)
            if upcoming_market:
                from .odds import line_for

                when = date.fromisoformat(e["date"]) if e.get("date") else None
                mk = line_for(upcoming_market, a_id or str(b["a"]), b_id or str(b["b"]), when)
                if mk:
                    row["market"] = mk  # BestFightOdds: opening and current lines, A's price over time
            if a_id and b_id:
                # Which historical matchup patterns this bout fits ("a"/"b" = who has the edge).
                row["patterns"] = [{"key": k, "side": "a" if s > 0 else "b", "detail": d}
                                   for k, s, d in upcoming_flags(history, a_id, b_id, int(b.get("rounds") or 3), as_of)]
            bouts.append(row)
        cards.append(dict(e, bouts=bouts))
    return {
        "meta": {
            "as_of": as_of.isoformat(),
            "last_fight": history.last_date().isoformat(),
            "bouts": len(history.fights),
            "fighters_total": len(history.bios),
            "fighters_exported": len(fighters),
            "trained_on": model.trained_on,
            "source": source,
            "backtest": backtest,
            "verification": verification,
        },
        "priors": dataclasses.asdict(DEFAULT_PRIORS),
        "features": FEATURES,
        "feature_labels": FEATURE_LABELS,
        "weights": model.weights,
        "calibration_scale": model.scale,
        "prior_weights": PRIOR_WEIGHTS,
        "rating_categories": {k: list(v) for k, v in CATEGORIES.items()},
        "rating_labels": SUB_LABELS,
        "rating_help": RATING_HELP,
        "intangibles": {"keys": list(INTANGIBLES), "labels": INTANGIBLE_LABELS, "help": INTANGIBLE_HELP,
                        "weight": INTANGIBLE_WEIGHT, "scale": [1, 10]},
        "category_weights": history.skills.config.category_weights,
        "insights": insights,
        "upcoming": {"fetched": (upcoming or {}).get("fetched"), "source": (upcoming or {}).get("source"), "events": cards},
        "fighters": fighters,
    }


PROFILE_FIELDS = ("history", "bio", "recent")
# Fighters outside the UFC (not on the roster or an upcoming card) keep only these in data.json: what the lists,
# filters, division medians and search use. The rest of their record goes to their profile file with the history
# and is merged in when their profile or a matchup opens. Halves data.json, most of whose fighters are regional.
SUMMARY_FIELDS = {
    "name", "aka", "division", "weight_class", "weight_class_source", "weight_class_inferred", "gender", "age",
    "nationality", "team", "stance", "height_cm", "reach_cm", "background", "complete", "pedigree",
    "wins", "losses", "draws", "prior_wins", "prior_losses", "fights", "streak", "stat_minutes", "minutes",
    "elo", "proven", "rd", "striking", "grappling", "wrestling", "intangibles",
    "td_per15", "ctrl_share", "sub_per15", "slpm", "kd_per15", "str_def", "sapm", "td_def",  # style tags
    "ko_losses", "kd_absorbed", "sig_absorbed",  # wear index
    "layoff_days",  # the refresh's rotation order
    "summary",  # the flag itself, so writing an already-written data.json again changes nothing
}
SHARD_BYTES = 7_000_000      # each profiles-<i>.json stays far below the page host's 16 MB per-file limit
FIGHTER_SHARD_BYTES = 7_000_000  # same for each fighters-<i>.json (the summary-only fighters)
DATA_WARN_BYTES = 15_000_000


def profile_shard(name: str, n: int) -> int:
    """Which profiles-<i>.json holds a fighter: the sum of the name's code points mod n (index.html does the same)."""
    return sum(ord(c) for c in name) % n


def write(data: Dict[str, Any], path: Path) -> None:
    """Write data.json. Each fighter's fight history, bio and recent fights (only the profile and matchup views need
    them, and they are most of the bytes), and everything but a summary of fighters outside the UFC, go to
    profiles-<i>.json beside it, loaded on demand, so data.json stays under the page host's per-file limit as the
    dataset grows."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    profiles = {}
    on_card = {n for e in (data.get("upcoming") or {}).get("events", []) for b in e.get("bouts", [])
               for n in (b.get("a"), b.get("b"), b.get("a_id"), b.get("b_id")) if n}
    for f in data.get("fighters", []):
        p = {k: f.pop(k) for k in PROFILE_FIELDS if k in f}
        if f.get("weight_class_source") != "ufc-roster" and f["name"] not in on_card:
            p.update({k: f.pop(k) for k in list(f) if k not in SUMMARY_FIELDS and not k.startswith("r_")})
            f["summary"] = True
        if p:
            profiles[f["name"]] = p
    if profiles:
        total = len(json.dumps(profiles, separators=(",", ":")))
        n = max(1, -(-total // SHARD_BYTES))
        shards: List[Dict[str, Any]] = [{} for _ in range(n)]
        for name, p in profiles.items():
            shards[profile_shard(name, n)][name] = p
        for old in path.parent.glob("profiles-*.json"):
            old.unlink()
        for i, sh in enumerate(shards):
            (path.parent / f"profiles-{i}.json").write_text(json.dumps(sh, separators=(",", ":")))
        data.setdefault("meta", {})["profile_shards"] = n
    # The summary-only fighters (outside the UFC and off the upcoming cards) are most of data.json's bytes: they go to
    # fighters-<i>.json, which the page fetches right after data.json and merges back (load() does the same here).
    summaries = [f for f in data.get("fighters", []) if f.get("summary")]
    for old in path.parent.glob("fighters-*.json"):
        old.unlink()
    data.setdefault("meta", {}).pop("fighter_shards", None)
    if summaries:
        data["fighters"] = [f for f in data["fighters"] if not f.get("summary")]
        chunks: List[List[Dict[str, Any]]] = [[]]
        size = 0
        for f in summaries:
            b = len(json.dumps(f, separators=(",", ":"))) + 1
            if chunks[-1] and size + b > FIGHTER_SHARD_BYTES:
                chunks.append([])
                size = 0
            chunks[-1].append(f)
            size += b
        for i, ch in enumerate(chunks):
            (path.parent / f"fighters-{i}.json").write_text(json.dumps(ch, separators=(",", ":")))
        data["meta"]["fighter_shards"] = len(chunks)
    text = json.dumps(data, separators=(",", ":"))
    path.write_text(text)
    if len(text) > DATA_WARN_BYTES:
        print(f"WARNING: {path} is {len(text) / 1e6:.1f} MB; the page host refuses files over 16 MB", flush=True)


def load(path: Path) -> Dict[str, Any]:
    """Read data.json with the summary-only fighters from its fighters-<i>.json merged back in, in Elo order."""
    path = Path(path)
    data = json.loads(path.read_text())
    n = (data.get("meta") or {}).get("fighter_shards") or 0
    if n:
        for i in range(n):
            data["fighters"].extend(json.loads((path.parent / f"fighters-{i}.json").read_text()))
        data["fighters"].sort(key=lambda f: -(f.get("elo") or 0))
    return data


def fightmatrix_metrics(path: Path, data_dir: Path, names) -> Dict[str, Dict[str, Any]]:
    """Fight Matrix profile metrics per fighter in the dataset (linked by Sherdog URL, else unique name)."""
    import csv

    from .sources.wikipedia import match_key
    from .verify import load_jsonl

    urls: Dict[str, str] = {}
    if (Path(data_dir) / "fighters.csv").exists():
        with open(Path(data_dir) / "fighters.csv", newline="", encoding="utf-8") as fh:
            urls = {r["url"].rstrip("/").lower(): r["name"] for r in csv.DictReader(fh) if r.get("url")}
    by_key: Dict[str, List[str]] = {}
    for n in names:
        by_key.setdefault(match_key(n), []).append(n)
    out: Dict[str, Dict[str, Any]] = {}
    for prof in load_jsonl(Path(path)):
        name = urls.get((prof.get("sherdog_url") or "").rstrip("/").lower())
        if not name:
            cands = by_key.get(match_key(prof["name"]), [])
            name = cands[0] if len(cands) == 1 else None
        if not name:
            continue
        st = prof.get("stats") or {}
        out[name] = {"url": prof["url"], "combat_age": st.get("Combat Age"), "quality_perf": st.get("Quality Perf. %"),
                     "opp_metric_540": st.get("540 Metric"), "rating_points": st.get("Rating Points"),
                     "big_league": st.get("'Big League' Record"), "octagon_time": st.get("Octagon Time"),
                     "rankings": (prof.get("rankings") or [])[:3]}
    return out
