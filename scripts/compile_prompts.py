"""Compile the bible + beats into ready-to-paste prompts for ANY image tool and ANY video tool.

  python scripts/compile_prompts.py --bible bible.json --beats beats.json \
      --video-tool kling-4.0 --image-tool nano-banana-pro --aspect-ratio 16:9

Writes to output/prompts/:
  image_jobs.json / image_prompts.md   every design sheet, in generation order (characters -> costumes ->
                                        props -> locations -> environments -> storyboards/keyframes)
  video_prompts.json / video_prompts.md one prompt per beat, in the chosen video tool's dialect, with the
                                        reference images to attach and any post-production notes

Copyright (c) 2026 Petros AI-Tech Agency. All rights reserved.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import _bootstrap  # noqa: F401
from ecp import registry
from ecp.prompts import asset_manifest, video_prompt
from ecp.util import beats_list, load_json, save_json

FOOT = "\n---\n*Epic Cinema Pro · © 2026 Petros AI-Tech Agency. All rights reserved.*\n"


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--bible", required=True)
    ap.add_argument("--beats", required=True)
    ap.add_argument("--video-tool", help="defaults to the tool recorded in beats.json")
    ap.add_argument("--image-tool", default="nano-banana-pro")
    ap.add_argument("--aspect-ratio", default="16:9", choices=["16:9", "9:16", "1:1", "4:5", "21:9", "4:3", "3:4"])
    ap.add_argument("--music", action="store_true", help="allow score/music under dialogue (songs always allow it)")
    ap.add_argument("--out-dir", default="output/prompts")
    a = ap.parse_args()

    bible = load_json(a.bible)
    doc = load_json(a.beats)
    beats = beats_list(doc)
    vtool = a.video_tool or (doc.get("video_tool") if isinstance(doc, dict) else None) or "custom"
    vspec, ispec = registry.video_tool(vtool), registry.image_tool(a.image_tool)
    out = Path(a.out_dir)

    jobs = asset_manifest(bible, beats, ispec, vspec, a.aspect_ratio)
    clean_jobs = [{k: v for k, v in j.items() if not k.startswith("_")} for j in jobs]
    save_json(out / "image_jobs.json", clean_jobs)
    md = [f"# Design-sheet prompts — {bible.get('title', '')}",
          f"Image tool: **{ispec['name']}** · render at **{ispec['max_native']}**"
          + ("" if ispec.get("native_4k") else " then upscale to 4K (see references/quality_4k.md)"), ""]
    for i, j in enumerate(clean_jobs, 1):
        md += [f"## {i}. {j['kind'].title()} — `{j['id']}`", f"- Save as: `{j['path']}`  · aspect {j['aspect_ratio']}"]
        if j["refs"]:
            md.append("- Attach references: " + ", ".join(f"`{r}`" for r in j["refs"]))
        md += ["", "```text", j["prompt"], "```"]
        if j["negative_prompt"]:
            md += ["Negative / avoid:", "```text", j["negative_prompt"], "```"]
        md.append("")
    (out / "image_prompts.md").write_text("\n".join(md) + FOOT, encoding="utf-8")

    vids = [video_prompt(b, bible, vspec, a.aspect_ratio, a.music) for b in beats]
    save_json(out / "video_prompts.json", vids)
    md = [f"# Video prompts — {bible.get('title', '')}",
          f"Video tool: **{vspec['name']}** · {len(vids)} generations · max {vspec['max_resolution']}", ""]
    for v in vids:
        md += [f"## {v['beat_id']} · {v['duration']}s · {v['aspect_ratio']}",
               f"- Save clip as: `{v['target_clip']}`"]
        if v["references"]:
            md.append("- Attach: " + "; ".join(f"{r['token']} → `{r['path']}`" for r in v["references"]))
        md += ["", "```text", v["prompt"], "```"]
        if v["post_notes"]:
            md += ["**Notes:**"] + [f"- {n}" for n in v["post_notes"]]
        md.append("")
    (out / "video_prompts.md").write_text("\n".join(md) + FOOT, encoding="utf-8")
    print(f"{len(clean_jobs)} image jobs and {len(vids)} video prompts written to {out}/")


if __name__ == "__main__":
    main()
