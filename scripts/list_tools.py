"""Show the video tools, image tools and platforms the studio supports, with their limits.

  python scripts/list_tools.py            # everything
  python scripts/list_tools.py video      # video models only
  python scripts/list_tools.py --json     # machine-readable

Copyright (c) 2026 Petros AI-Tech Agency. All rights reserved.
"""

from __future__ import annotations

import argparse
import json

import _bootstrap  # noqa: F401
from ecp import registry


def _dur(d: dict) -> str:
    return "/".join(str(x) for x in d["allowed"]) + "s" if d.get("allowed") else f"{d['min']}-{d['max']}s"


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("kind", nargs="?", choices=["video", "image", "platforms", "all"], default="all")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    data = {"video": registry.video_models(), "image": registry.image_models(), "platforms": registry.platforms()}
    if a.json:
        print(json.dumps(data if a.kind == "all" else data[a.kind], indent=2))
        return
    if a.kind in ("video", "all"):
        print("\nVIDEO MODELS  (per generation)")
        print(f"{'id':24} {'length':10} {'shots':5} {'refs':4} {'audio':5} {'max res':30} status")
        for m in data["video"]:
            print(f"{m['id']:24} {_dur(m['durations']):10} {m['max_shots']:<5} {m['max_ref_images']:<4} "
                  f"{'yes' if m['native_audio'] else 'no':5} {m['max_resolution'][:30]:30} {m['status']}")
    if a.kind in ("image", "all"):
        print("\nIMAGE MODELS")
        print(f"{'id':24} {'max native':28} {'refs':4} best for")
        for m in data["image"]:
            print(f"{m['id']:24} {m['max_native'][:28]:28} {m['max_ref_images']:<4} {', '.join(m['strengths'][:2])}")
    if a.kind in ("platforms", "all"):
        print("\nPLATFORMS (plan against the model you pick inside them)")
        for p in data["platforms"]:
            print(f"- {p['name']}: video {', '.join(p['video_models']) or '-'} | image {', '.join(p['image_models']) or '-'}")
    print("\nSpecs checked 2026-11-28 — re-verify medium/low confidence entries before planning.")


if __name__ == "__main__":
    main()
