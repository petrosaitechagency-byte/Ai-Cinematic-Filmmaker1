"""Render script.json into a professional script document.

  python scripts/render_script.py --script script.json --format nollywood --out-dir output/script

Formats: hollywood (.fountain + .md + .html), nollywood, bollywood, advert (two-column AV).
Open the .fountain in Final Draft / Highland / Fade In / WriterSolo; print the .html to PDF.
Copyright (c) 2026 Petros AI-Tech Agency. All rights reserved.
"""

from __future__ import annotations

import argparse
import re
from pathlib import Path

import _bootstrap  # noqa: F401
from ecp.screenplay import FORMATS, render
from ecp.util import load_json


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--script", required=True)
    ap.add_argument("--format", choices=FORMATS, help="defaults to script.json 'format'")
    ap.add_argument("--out-dir", default="output/script")
    a = ap.parse_args()
    script = load_json(a.script)
    files = render(script, a.format)
    out = Path(a.out_dir)
    out.mkdir(parents=True, exist_ok=True)
    stem = re.sub(r"[^a-z0-9]+", "_", str(script.get("title", "script")).lower()).strip("_") or "script"
    for ext, text in files.items():
        p = out / f"{stem}.{ext}"
        p.write_text(text, encoding="utf-8")
        print(f"wrote {p}")


if __name__ == "__main__":
    main()
