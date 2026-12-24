"""Which app/ files a routine should publish to the page, split into publishes under the host's per-call cap.

The page's files keep growing in number (data.json, fighters-<i>.json, profiles-<i>.json re-shard themselves), so the
routines don't list them by hand: they run `python -m mma_predictor publish-plan` and make one Artifact publish of
app/index.html per batch it prints, in order. With --published (the live artifact's {path: bytes} listing, as the
watchdog takes it) only the files that differ from the live page are included.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Dict, List, Optional

from .watchdog import APP, PAGE_FILES

BATCH_BYTES = 56_000_000  # the host takes at most 64 MiB per publish; index.html rides along with every batch


def page_files(app: Path = APP) -> List[str]:
    """Every file the page serves beside index.html: data.json and its fighters shards first, so they go out together."""
    first = ["engine.js", "data.json"] + [p.name for p in sorted(app.glob("fighters-*.json"))]
    rest = [n for n in PAGE_FILES if n not in first] + [p.name for p in sorted(app.glob("profiles-*.json"))]
    return [n for n in first + rest if (app / n).exists()]


def plan(app: Path = APP, published: Optional[Dict[str, int]] = None) -> List[Dict[str, str]]:
    names = page_files(app)
    if published is not None:
        changed = {n for n in names if int(published.get(n, -1)) != (app / n).stat().st_size}
        # data.json and its fighters shards are one dataset: publish them together or not at all.
        core = {n for n in names if n == "data.json" or n.startswith("fighters-")}
        if changed & core:
            changed |= core
        names = [n for n in names if n in changed]
    batches: List[Dict[str, str]] = []
    size = 0
    for n in names:
        b = (app / n).stat().st_size
        if not batches or size + b > BATCH_BYTES:
            batches.append({})
            size = 0
        batches[-1][n] = f"app/{n}"
        size += b
    return batches


def cmd_publish_plan(args) -> int:
    published = json.loads(Path(args.published).read_text()) if args.published else None
    batches = plan(APP, published)
    if not batches:
        print("nothing to publish: the live page already has every file")
    for i, b in enumerate(batches, 1):
        mb = sum((APP / n).stat().st_size for n in b) / 1e6
        print(f"publish {i} of {len(batches)} ({mb:.1f} MB): files = {json.dumps(b)}")
    return 0


def register(sub) -> None:
    p = sub.add_parser("publish-plan", help="the app/ files to publish to the page, in batches under the host's cap")
    p.add_argument("--published", help="the live artifact's {path: bytes} file listing; only files that differ are listed")
    p.set_defaults(func=cmd_publish_plan)
