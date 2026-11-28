"""Stamp the Petros AI-Tech Agency watermark on finished stills (posters, sheets you share, thumbnails).

  python scripts/watermark.py --input assets/posters --out-dir output/branded

Never watermark the reference sheets you feed into image/video models: the models will copy the
text into every frame. Stamp only the copies you publish.
Copyright (c) 2026 Petros AI-Tech Agency. All rights reserved.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import _bootstrap  # noqa: F401
from ecp import registry
from ecp.media import stamp_image

EXTS = {".png", ".jpg", ".jpeg", ".webp"}


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--input", required=True, help="image file or folder")
    ap.add_argument("--out-dir", default="output/branded")
    ap.add_argument("--brand")
    a = ap.parse_args()
    brand = registry.brand(a.brand)
    src = Path(a.input)
    files = [src] if src.is_file() else sorted(p for p in src.rglob("*") if p.suffix.lower() in EXTS)
    for f in files:
        out = Path(a.out_dir) / f.name
        stamp_image(f, out, brand)
        print(f"stamped {out}")


if __name__ == "__main__":
    main()
