# Changelog — Epic Cinema Pro

© 2026 Petros AI-Tech Agency. All rights reserved.

## 2.1.0 — 2026-11-28 · Cinematic techniques
- New 424-technique library in 13 categories (camera movement, framing, angles, lighting, composition, lenses, colour, time and motion, effects, editing, atmosphere, genre looks, viral looks), following the Méliès Cinematic Techniques taxonomy, with original definitions and AI prompt phrases (`tools/techniques.json`, `references/cinematic_techniques.md`).
- `techniques` per shot and `look` per beat in beats.json; the compiler turns them into prompt language for every video and image tool, and editing techniques into edit notes.
- Validator: unknown techniques, more than one camera movement per shot, and time effects on lip-synced dialogue.
- `scripts/list_techniques.py` to browse, search and see industry picks (Nollywood, Hollywood, Bollywood, advert).
- Nollywood example annotated with techniques; 117 tests.

## 2.0.0 — 2026-11-28 · Petros AI-Tech Agency edition
- Rebuilt as a full veteran film crew (director, screenwriter, DP, production designer, costume and props, continuity, editor).
- Industry engines for Nollywood, Hollywood, Bollywood and advertising, with proper script formats and a renderer (Fountain, HTML, Markdown, AV tables).
- Tool-agnostic: registries for 18 video models, 12 image models and 17 platforms; beats sized to each model's real limits.
- Full design-sheet kit (turnarounds, expressions, costumes, props, locations, environments, storyboards and keyframes) in each image tool's dialect.
- Video prompt dialects: multi-shot, timestamped, Veo paragraph, single-shot, shot list, presenter script.
- Pre-flight validator for continuity, lip-sync and tool limits.
- Scalable stitcher with hook montage, title, cast, produced-by and copyright cards, -14 LUFS, brand watermark, up to 2160p.
- Image generation via Kie.ai, fal.ai or manual mode for any app; resumable; keeps local master copies.
- Branding, proprietary licence, 113 tests.

## 1.0.0
- Original Grok-focused skill (2x2 grids, 10 s beats, Kie.ai GPT Image 2.5, FFmpeg stitcher).
