"""Assemble beat clips into the finished, branded film.

  python scripts/stitch_movie.py --clips-dir output/clips --output output/final.mp4 \
      --aspect-ratio 16:9 --resolution 1080p --bible bible.json --beats beats.json \
      --hook-seconds 30 --title-card --cast-card --produced-by-card

Order: [hook montage] -> [title card] -> beats -> [cast cards] -> [produced-by] -> copyright card.
Every clip is normalised (H.264, 24 fps, yuv420p, AAC 48 kHz stereo), joined without a giant filter
graph (works for 2-hour films), then mastered once: -14 LUFS loudness + Petros AI-Tech Agency watermark.

--resolution 2160p resizes to 3840x2160 with Lanczos. That is a resize, not new detail: for true 4K
run the clips through an AI upscaler first (Topaz Video AI, the video host's 4K upscale, etc.).
Copyright (c) 2026 Petros AI-Tech Agency. All rights reserved.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import _bootstrap  # noqa: F401
from ecp import registry
from ecp.media import SIZES, stitch
from ecp.util import beats_list, load_json


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--clips-dir", default="output/clips")
    ap.add_argument("--output", default="output/final_film.mp4")
    ap.add_argument("--aspect-ratio", default="16:9", choices=["16:9", "9:16", "1:1", "4:5"])
    ap.add_argument("--resolution", default="1080p", choices=sorted(SIZES))
    ap.add_argument("--fit", default="crop", choices=["crop", "pad"], help="crop to fill, or pad (letterbox)")
    ap.add_argument("--bible")
    ap.add_argument("--beats", help="lets the hook montage pick the most intense beats")
    ap.add_argument("--hook-seconds", type=float, default=0, help="cold-open highlight montage length (0 = none)")
    ap.add_argument("--title-card", action="store_true")
    ap.add_argument("--tagline", default="")
    ap.add_argument("--cast-card", action="store_true")
    ap.add_argument("--produced-by-card", action="store_true")
    ap.add_argument("--produced-by", help="defaults to brand.json produced_by")
    ap.add_argument("--no-watermark", action="store_true")
    ap.add_argument("--no-copyright-card", action="store_true")
    ap.add_argument("--brand", help="alternative brand.json")
    ap.add_argument("--keep-work", action="store_true")
    a = ap.parse_args()

    brand = registry.brand(a.brand)
    report = stitch(
        Path(a.clips_dir), Path(a.output), aspect_ratio=a.aspect_ratio, resolution=a.resolution, fit=a.fit,
        bible=load_json(a.bible) if a.bible else None,
        beats=beats_list(load_json(a.beats)) if a.beats else None,
        packaging={"hook_seconds": a.hook_seconds, "title_card": a.title_card, "tagline": a.tagline,
                   "cast_card": a.cast_card, "produced_by_card": a.produced_by_card,
                   "produced_by": a.produced_by, "watermark": not a.no_watermark,
                   "copyright_card": not a.no_copyright_card},
        brand=brand, keep_work=a.keep_work,
    )
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
