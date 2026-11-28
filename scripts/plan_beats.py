"""Split a film's runtime into beats sized for the chosen video model.

  python scripts/plan_beats.py --tool kling-4.0 --runtime 5m --industry nollywood --out beats.json
  python scripts/plan_beats.py --tool veo-3.1 --scenes scenes.json --industry hollywood --out beats.json
  python scripts/plan_beats.py --tool custom --min 4 --max 12 --shots 3 --runtime 90s

scenes.json (optional) = [{"scene_id": "scene_01", "seconds": 45, "environment_id": "...", "pacing": "dialogue"}, ...]
Beats never cross a scene boundary, so wardrobe/light/time-of-day stay locked inside each generation.

Copyright (c) 2026 Petros AI-Tech Agency. All rights reserved.
"""

from __future__ import annotations

import argparse
import json

import _bootstrap  # noqa: F401
from ecp import registry
from ecp.beats import PACING, plan_beats, summarize
from ecp.util import beats_list, load_json, parse_runtime, save_json


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--tool", required=True, help="video model id (see scripts/list_tools.py video)")
    ap.add_argument("--runtime", help="total runtime: 60s, 5m, 1h30m ... (ignored when --scenes is given)")
    ap.add_argument("--scenes", help="scenes.json with per-scene seconds")
    ap.add_argument("--industry", default="hollywood", choices=sorted(PACING))
    ap.add_argument("--beat-seconds", type=float, help="preferred beat length (default: the tool's sweet spot)")
    ap.add_argument("--cut-seconds", type=float, help="average seconds per camera cut (default: industry pacing)")
    ap.add_argument("--min", type=int, help="override min seconds (new/custom tools)")
    ap.add_argument("--max", type=int, help="override max seconds")
    ap.add_argument("--shots", type=int, help="override max shots per generation")
    ap.add_argument("--refs", type=int, help="override max reference images")
    ap.add_argument("--append", action="store_true", help="append to an existing --out file (long films in chunks)")
    ap.add_argument("--out", default="beats.json")
    a = ap.parse_args()

    spec = registry.video_tool(a.tool, {"min": a.min, "max": a.max, "max_shots": a.shots, "max_ref_images": a.refs})
    if spec.get("status") == "deprecated":
        print(f"WARNING: {spec['name']} is deprecated: {spec['notes']}")
    scenes = load_json(a.scenes) if a.scenes else None
    if not scenes and not a.runtime:
        ap.error("give --runtime or --scenes")
    total = sum(float(s["seconds"]) for s in scenes) if scenes else parse_runtime(a.runtime)

    existing: list = []
    if a.append:
        try:
            existing = beats_list(load_json(a.out))
        except FileNotFoundError:
            existing = []
    beats = plan_beats(total, spec, a.industry, beat_seconds=a.beat_seconds, cut_seconds=a.cut_seconds,
                       scenes=scenes, start_index=len(existing) + 1)
    doc = {"video_tool": spec["id"], "industry": a.industry, "target_seconds": total + sum(b["duration"] for b in existing),
           "beats": existing + beats}
    save_json(a.out, doc)
    s = summarize(beats, total)
    print(json.dumps({"tool": spec["name"], **s,
                      "cuts_per_beat": sorted({len(b['cuts']) for b in beats}),
                      "beat_lengths": sorted({b['duration'] for b in beats}), "written": a.out}, indent=2))


if __name__ == "__main__":
    main()
