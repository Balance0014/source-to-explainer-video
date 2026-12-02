#!/usr/bin/env python3
"""Count the demo's tiles with the tracker's own code, and copy each chain's icon.

Run it against a checkout of Balance0014/post-quantum-blockchains at the commit the
facts are pinned to:

    git -C pq checkout <commit>
    python3 examples/post-quantum-tracker/tiles.py --tracker pq --icons examples/post-quantum-tracker/icons

It imports the tracker's scripts/build_site.py and uses the same functions as the
website's home page: site_views() for the chains, headline() for "3 of the 43" and
"26 of all N", and x_stats() for the chains and posts on X. It prints the CHAINS
array that scene.html draws, one tile per chain, plus the counts, so the numbers
in the captions can be compared with what the tracker itself computes.
"""

from __future__ import annotations

import argparse
import json
import shutil
import sys
from pathlib import Path


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--tracker", type=Path, required=True, help="checkout of post-quantum-blockchains")
    p.add_argument("--icons", type=Path, help="copy each chain's icon and its recorded source here")
    a = p.parse_args()
    root = a.tracker.resolve()
    sys.path.insert(0, str(root / "scripts"))
    import build_site as b  # the tracker's own code

    _, _, _, checked, views = b.site_views()
    head = b.headline(views, checked)
    xs, posts = b.x_stats(views, checked)
    per_chain = {}
    for post in posts:
        per_chain[post["chain"]] = per_chain.get(post["chain"], 0) + 1
    # The 43 largest in CoinGecko rank order fill the first rows; the others follow A-Z.
    top = sorted((v for v in views if v["rank"] is not None), key=lambda v: v["rank"])
    rest = sorted((v for v in views if v["rank"] is None), key=lambda v: v["name"].lower())
    chains = [[v["id"], int(v["rank"] is not None), v["stage"], per_chain.get(v["id"], 0), int(bool(v["icon"])), v["ticker"]]
              for v in top + rest]
    counts = {
        "checked": checked, "top": head["top"], "top_usable": [n["en"] for n in head["usable_top"]],
        "all": head["all"], "use": head["use"], "default": head["default"], "optin": head["optin"],
        "x_chains": xs["chains"], "x_posts": xs["posts"], "x_top": xs["top_talk"],
        "icons": sum(c[4] for c in chains),
    }
    if a.icons:
        a.icons.mkdir(parents=True, exist_ok=True)
        recorded = json.loads((root / "data" / "icons.json").read_text(encoding="utf-8"))
        sources = {}
        for c in chains:
            if c[4]:
                shutil.copyfile(root / "scripts" / "site" / "icons" / f"{c[0]}.png", a.icons / f"{c[0]}.png")
                sources[c[0]] = recorded["icons"][c[0]]
        (a.icons / "SOURCES.json").write_text(json.dumps(
            {"about": recorded["about"], "fetched": recorded["fetched"], "icons": sources},
            ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(json.dumps({"counts": counts, "chains": chains}, ensure_ascii=False))


if __name__ == "__main__":
    main()
