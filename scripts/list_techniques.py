"""Browse the 424-technique cinematic library.

  python scripts/list_techniques.py                       # category overview
  python scripts/list_techniques.py --category lighting   # every lighting technique
  python scripts/list_techniques.py --search rain         # search names, definitions and prompts
  python scripts/list_techniques.py --industry nollywood  # curated starting points
  python scripts/list_techniques.py --show dolly-zoom     # one technique in full
  python scripts/list_techniques.py --markdown > references/cinematic_techniques.md

Copyright (c) 2026 Petros AI-Tech Agency. All rights reserved.
"""

from __future__ import annotations

import argparse
import json
import sys

import _bootstrap  # noqa: F401
from ecp import techniques as T


def _row(t: dict) -> str:
    flags = (" [no dialogue]" if t.get("no_dialogue") else "") + (" [interpreted]" if t.get("interpreted") else "")
    return f"  {t['id']:30} {t['name']}{flags}\n  {'':30} {t['what']}"


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--category", choices=[c["id"] for c in T.categories()])
    ap.add_argument("--search", default="")
    ap.add_argument("--industry", choices=sorted(T.INDUSTRY_PICKS))
    ap.add_argument("--show", help="technique id or name")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--markdown", action="store_true", help="print the full reference document")
    a = ap.parse_args()

    if a.markdown:
        sys.stdout.write(T.to_markdown())
        return
    if a.show:
        t = T.get(a.show)
        if not t:
            sys.exit(f"Unknown technique '{a.show}'. Try --search.")
        print(json.dumps(t, indent=2, ensure_ascii=False) if a.json else
              f"{t['name']} ({t['id']}) — {t['category']}\n\nWhat: {t['what']}\n\nPrompt phrase: {t['prompt']}")
        return
    if a.industry:
        for group, ids in T.INDUSTRY_PICKS[a.industry].items():
            print(f"\n{group.upper()}")
            for i in ids:
                print(_row(T.get(i)))
        return
    if a.category or a.search:
        rows = T.search(a.search, a.category)
        if a.json:
            print(json.dumps(rows, indent=2, ensure_ascii=False))
            return
        for t in rows:
            print(_row(t))
        print(f"\n{len(rows)} techniques")
        return
    total = 0
    for c in T.categories():
        total += c["count"]
        print(f"{c['id']:18} {c['count']:3}  {c['name']}  ({c['scope']})")
    print(f"\n{total} techniques. Use --category, --search, --industry or --show.")


if __name__ == "__main__":
    main()
