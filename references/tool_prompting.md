# Tool-by-Tool Prompting Guide

*Epic Cinema Pro · © 2026 Petros AI-Tech Agency. All rights reserved.*

Limits live in `tools/video_tools.json` and `tools/image_tools.json` (checked 28 Nov 2026).
**Re-verify** anything marked medium or low confidence; the field moves monthly. `compile_prompts.py`
already applies the dialects below.

## Universal Rules (every video tool)

1. Front-load: references → "candid live-action film, characters never look into the lens" → set,
   light and wardrobe → shots → style → locks.
2. One clear action and one camera move per shot.
3. Quote dialogue exactly, name the speaker, give the delivery, and lock other mouths closed.
4. Positive phrasing beats negatives ("eyes on her brother" works better than "don't look at camera").
5. Keep the same wording for a character's description in every beat; models key on repeated text.

## Video Models

| Tool | Per generation | Best at | How to prompt |
|---|---|---|---|
| **Kling 4.0 / 3.0** | 3–30 s (4.0), 3–15 s (3.0); up to 6 shots; 4K | Multi-shot scenes, motion, 4K, multilingual dialogue | Numbered shots with timestamps: `Shot 1 (0-3.8s): …`. Camera-first wording. Use Omni Reference for characters; up to 10 keyframes on 4.0 |
| **Seedance 2.5 / 2.0** | 4–30 s / 4–15 s; up to 30 / 9 image refs + video and audio refs | Reference-locked characters, commercials, rhythm | Name refs in-prompt as `@Image1`, `@Video1`, `@Audio1`. Timestamped shots. Use a reference video for motion and reference audio for beat-matching |
| **Veo 3.1** | 4, 6 or 8 s (8 s with refs, 1080p or 4K); 3 refs | Audio realism, lip-sync, cinematic polish, 4K | A cinematic paragraph: shot → subject → action → dialogue in quotes → audio. 1–2 shots per clip. Extend scenes with Scene Extend |
| **Gemini Omni 1.2 Flash** | 3–15 s; refs; up to 4K (verify) | Conversational editing | Generate, then edit by instruction ("warmer light, slower push-in") instead of re-rolling |
| **MiniMax H3 (Hailuo 3)** | 5–15 s; native 2K; 9 image + 3 video + 3 audio refs | Faces, voice transfer, value | Timestamped shots; pass a voice reference to keep a character's voice across the film |
| **Wan 3.0 / 2.7** | 2–30 s at 1080p / 5, 10, 15 s at 4K | Long single takes (3.0), 4K (2.7), open weights | Timestamped shots; 3.0 can read a document (your script page) as reference |
| **Grok Imagine 1.5** | 1–15 s; 1 reference | Fast, cheap, inside Grok | Pass the **unsliced storyboard grid** as the only reference; "animate panels in reading order as hard cuts" |
| **Runway Gen-4.5** | 5 or 10 s; 1 shot | Precise single-shot control | `camera move. subject action. set. light. style.` One shot per clip. Add dialogue in post |
| **Luma Ray3.2** | 5–20 s (verify); 1 shot; HDR/EXR | Animating stills, B-roll, VFX plates | First-frame image + one camera move; keyframes for paths |
| **HeyGen Video** | short clips (verify); refs | Scene generation next to avatars | Shot-list: subject and action / setting / light / camera / dialogue / ambience |
| **HeyGen Avatar / Digital Twin** | minutes | Presenters, UGC ads, explainers, translation | Presenter script with pauses, avatar look, voice, background, framing. Eye contact with the lens is correct here |
| **Higgsfield** | depends on the chosen model | One studio for many models plus Cinema, Marketing and Lipsync Studios | Plan against the selected model's limits |
| **Google Flow** | Veo / Omni | Ingredients-to-video, scene building | Upload sheets as ingredients; one scene per Flow scene |
| **LTX-2.x** | short; open model | Self-hosted pipelines | Timestamped, short shots |
| **Sora 2** | — | Deprecated (left OpenAI's API in Sept 2026) | Migrate to Kling, Seedance or Veo |

## Image Models

| Tool | Max native | Best for | Prompt style |
|---|---|---|---|
| **Nano Banana Pro** (Gemini 3 Pro Image) | 4K, 14 refs, 5 consistent people | Identity sheets, multi-character keyframes, native 4K | Full sentences; reference images by role ("the woman in image 1") |
| **GPT Image 2.6 / 2.5** | 2K (4K on some hosts) | Top quality, precise edits, text | Full sentences; edits as instructions |
| **Midjourney V8** | ~2K + upscalers | The most cinematic look | Sentences + `--ar 16:9 --raw --v 8`, `--oref <url> --ow 100` for a character, `--sref` for style |
| **Seedream 5.0 Pro** | 4K | Photoreal skin; pairs with Seedance | Full sentences |
| **FLUX 3 / FLUX 2** | ~4MP | Layout control, multi-reference, local use | Full sentences, structured |
| **Ideogram 4.5** | 2K | Title cards, posters, ad supers (text) | Put exact text in quotes |
| **Recraft V4** | vector | Logos, title treatments | Design brief style |
| **Stable Diffusion / ComfyUI** | 1K + tiled upscale | Free and private; LoRA for recurring actors | Weighted tags + a negative prompt |
| **Grok Imagine 2** | 2K | Speed inside Grok | Full sentences |

## Choosing Fast

- **Best overall quality film:** Nano Banana Pro sheets → Kling 4.0 (4K, 15–30 s multi-shot) or Veo 3.1 (8 s, best audio).
- **Many characters and long references:** Seedance 2.5.
- **Tight budget:** MiniMax H3 or Wan 3.0 with Nano Banana Pro sheets.
- **Ads with a presenter:** HeyGen Avatar + Kling or Seedance B-roll.
- **Everything inside Grok:** GPT Image or Grok sheets → Grok Imagine with storyboard grids.
