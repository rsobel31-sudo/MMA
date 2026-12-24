"""Source audit: is every outlet we read still open to us, and is any candidate worth adding?

For each feed in news.FEEDS and each outlet in data/sources/candidates.json (rejected ones too, so a change is seen):
robots.txt for our user-agent and Claude-User (sources.common.Fetcher.allowed), one fetch of the feed, its item count,
newest date, and how many items name a fighter on our roster. One request per feed plus robots.txt; never around a
block (403, Cloudflare, 402). Prints a table; changes nothing.

    python scripts/source_audit.py
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from mma_predictor import news as N  # noqa: E402
from mma_predictor.scout_cli import _roster  # noqa: E402
from mma_predictor.sources.common import Fetcher  # noqa: E402


def main() -> int:
    f = Fetcher(ROOT / ".cache" / "audit", delay=1.0)
    roster = _roster(str(ROOT / "app" / "data.json"), str(ROOT / "data" / "name_aliases.json"))
    rows = [(n, u, "used") for n, u in N.FEEDS.items()]
    cands = json.loads((ROOT / "data" / "sources" / "candidates.json").read_text())["outlets"]
    rows += [(c["name"], c["feed"], c["status"]) for c in cands if c["name"] not in N.FEEDS]
    for name, url, status in rows:
        try:
            if not f.allowed(url):
                print(f"{status:9} {name:22} robots.txt refuses (us or Claude-User)")
                continue
            items = N.parse_feed(f.get(url, cache=False, fresh=True), name)
            named = sum(bool(roster.find(i["title"] + " " + i.get("teaser", ""))) for i in items)
            newest = max((i["date"] for i in items), default="")
            print(f"{status:9} {name:22} {len(items):3} items, {named:3} name a roster fighter, newest {newest}")
        except Exception as exc:  # noqa: BLE001 - a failure is a result here
            print(f"{status:9} {name:22} {type(exc).__name__}: {str(exc)[:70]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
