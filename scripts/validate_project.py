"""Pre-flight check before spending credits: continuity, lip-sync safety and video-tool limits.

  python scripts/validate_project.py --bible bible.json --beats beats.json [--video-tool kling-4.0]

Exit code 1 when there are errors (so agents and CI can stop the pipeline).
Copyright (c) 2026 Petros AI-Tech Agency. All rights reserved.
"""

from __future__ import annotations

import argparse
import sys

import _bootstrap  # noqa: F401
from ecp import registry
from ecp.util import beats_list, load_json
from ecp.validate import validate


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--bible", required=True)
    ap.add_argument("--beats", required=True)
    ap.add_argument("--video-tool")
    ap.add_argument("--strict", action="store_true", help="treat warnings as errors")
    a = ap.parse_args()
    doc = load_json(a.beats)
    tool = a.video_tool or (doc.get("video_tool") if isinstance(doc, dict) else None) or "custom"
    target = doc.get("target_seconds") if isinstance(doc, dict) else None
    res = validate(load_json(a.bible), beats_list(doc), registry.video_tool(tool), target)
    for e in res["errors"]:
        print(f"ERROR   {e}")
    for w in res["warnings"]:
        print(f"WARN    {w}")
    print(f"\n{len(res['errors'])} errors, {len(res['warnings'])} warnings")
    if res["errors"] or (a.strict and res["warnings"]):
        sys.exit(1)


if __name__ == "__main__":
    main()
