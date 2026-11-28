# 🎬 Epic Cinema Pro

### The AI Film Studio Skill — by **Petros AI-Tech Agency**

*A complete veteran film crew inside your AI agent: director, screenwriter, director of photography,
production designer, costume and props master, continuity supervisor and editor. Fluent in
**Nollywood, Hollywood and Bollywood**, and in **advertising**. It works with **any image tool, any
video tool and any AI agent**.*

> © 2026 Petros AI-Tech Agency. All rights reserved. · Source-available under the [LICENSE](LICENSE).

---

## What It Does

| | |
|---|---|
| ✍️ **Writes scripts in the right industry format** | Nollywood (scene-numbered, multilingual: English, Pidgin, Yoruba, Igbo, Hausa with translations), Hollywood (industry-standard Fountain screenplay), Bollywood (Hinglish and Devanagari dialogue, song picturisation, interval), and **advert AV scripts** (:30/:15/:06, hooks, PAS/AIDA, CTA, mandatories) |
| 📖 **Builds the story bible** | Cast with precise physical specs for people of any background (skin tone on the Monk scale with undertone, eyes, hair texture, build and weight, marks, voice), costumes per scene, hero props, locations, environments with locked lighting recipes, visual style and grade |
| 🎨 **Creates every design sheet** | Character turnarounds, expression sheets, costume sheets, prop sheets, location scout sheets, environment and lighting plates, storyboard grids or per-shot keyframes, in each image tool's own prompt dialect |
| 🎥 **Plans beats for your video tool** | Beat length and cuts come from the model you choose: Kling 4.0 → 15–30 s multi-shot, Veo 3.1 → 8 s, Runway → single shots, HeyGen → presenter segments… never a one-size 10 s |
| 🎬 **424 cinematic techniques** | Every camera move, shot size, angle, lighting setup, composition, lens, colour grade, time effect, optical effect, edit, atmosphere, genre look and viral look, each with a definition and an AI prompt phrase, applied shot by shot ([library](references/cinematic_techniques.md)) |
| 🗣️ **Locks performance** | Lip-sync (only the visible speaker talks), eyeline (no staring into the lens), vocal delivery (pitch, pace, status), continuity (faces, wardrobe, props, light) |
| ✅ **Checks before you spend** | A validator catches wrong beat lengths, off-screen voices over faces, wrong costumes, time-of-day jumps and more |
| 🎞️ **Finishes the film** | Hook montage, title, cast and "Produced by" cards, copyright card, −14 LUFS master, **Petros AI-Tech Agency watermark**, up to 2160p; scales to 2-hour features |

## Works With

**Video:** Kling 4.0 / 4.0 Flash / 3.0 · Seedance 2.5 / 2.0 · Google Veo 3.1 · Gemini Omni 1.2 Flash ·
MiniMax H3 (Hailuo) · Wan 3.0 / 2.7 · Grok Imagine 1.5 · Runway Gen-4.5 · Luma Ray3.2 · HeyGen Video
and Avatars · LTX-2 · any new tool via `--tool custom`.
**Image:** Nano Banana Pro · Nano Banana 2 · GPT Image 2.6 / 2.5 · Midjourney V8 · Seedream 5.0 Pro ·
FLUX 3 / 2 · Ideogram 4.5 · Grok Imagine 2 · Recraft · Stable Diffusion / ComfyUI.
**Platforms:** Higgsfield · HeyGen · Google Flow · Gemini · Grok · ChatGPT · Kie.ai · fal.ai · Kling ·
Dreamina/CapCut · Hailuo · Runway · Luma · Magnific · Krea · OpenArt · ComfyUI.
**Agents:** Claude Code · Claude · ChatGPT / Codex · Gemini / Gemini CLI · Google Antigravity · Grok ·
Cursor and others ([how to install](references/agent_platforms.md)).

*Tool specs verified 28 Nov 2026 and stored in `tools/*.json`. The skill tells the agent to re-check
anything that may have changed.*

## The Pipeline

```mermaid
flowchart LR
  A[Intake: industry, runtime,<br/>aspect, image and video tool] --> B[Pitch and logline]
  B --> C[Script in industry format]
  C --> D[Story bible]
  D --> E[Beats sized to the video tool]
  E --> F[Validate]
  F --> G[Design sheets and prompts]
  G --> H{Approval gate}
  H -->|Go ahead| I[Generate images]
  I --> J[Generate video beats]
  J --> K[Stitch, brand, master]
```

## Quick Start

**1. Give the skill to your agent** (see [agent platforms](references/agent_platforms.md)), e.g.
Claude Code: copy this folder to `.claude/skills/epic-cinema-pro/`. Or point any agent at this repo
and say *"Follow SKILL.md."*

**2. Pitch your idea:** *"A 5-minute Nollywood family thriller, 9:16, Igbo and Pidgin, Nano Banana Pro
for images, Kling 4.0 for video."* The crew handles the rest and stops at the approval gate before
spending any credits.

**3. Or drive it yourself:**

```bash
pip install -r requirements.txt                       # plus FFmpeg
python scripts/list_tools.py                          # all tools and their limits
python scripts/list_techniques.py --industry nollywood # cinematic techniques by industry
python scripts/render_script.py --script examples/nollywood/script.json
python scripts/plan_beats.py --tool kling-4.0 --scenes examples/nollywood/scenes.json --industry nollywood --out beats.json
python scripts/validate_project.py --bible examples/nollywood/bible.json --beats examples/nollywood/beats.json
python scripts/compile_prompts.py --bible examples/nollywood/bible.json --beats examples/nollywood/beats.json \
       --video-tool kling-4.0 --image-tool nano-banana-pro
python scripts/generate_images.py --bible bible.json --beats beats.json --image-tool nano-banana-pro \
       --provider kie --resolution 4K          # or --provider fal / manual (any app)
python scripts/stitch_movie.py --clips-dir output/clips --output output/final_film.mp4 \
       --bible bible.json --beats beats.json --hook-seconds 30 --title-card --cast-card --produced-by-card
```

## Repository

```
SKILL.md                 the crew's brain: phases, laws, approval gate
references/              industries, script formats, cinematography, 424 cinematic techniques, character design,
                         design sheets, continuity, tool prompting, 4K, agent platforms, schemas
tools/                   video_tools.json · image_tools.json · platforms.json · techniques.json (424)
ecp/                     Python package (planning, prompts, validation, screenplay, media)
scripts/                 CLI tools listed above + watermark.py
examples/                nollywood (full bible/beats/script) · bollywood · hollywood · advert
tests/                   117 tests: python -m pytest -q
brand.json               owner, watermark, "Produced by", copyright line
AGENTS.md · GEMINI.md    pointers for Codex, Antigravity and Gemini CLI
```

## Branding

`brand.json` holds the studio identity used for the watermark, the "Produced by" card and the copyright
card. Add a logo by setting `"watermark_image": "path/to/logo.png"`. Reference sheets are never
watermarked (models would copy the text); only finished films and published stills are.

---

**Petros AI-Tech Agency** · petrosaitechagency@gmail.com · Instagram, TikTok and Facebook:
**@Petrosaitechagency**

Technique categories and names follow the public [Méliès Cinematic Techniques](https://melies.co/cinematic-techniques)
library; all definitions and prompt phrases are original.

© 2026 Petros AI-Tech Agency. All rights reserved. Third-party tool names are trademarks of their
owners and are used only to describe compatibility.
