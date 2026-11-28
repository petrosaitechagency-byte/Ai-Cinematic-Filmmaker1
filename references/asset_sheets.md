# Design Sheets — The Full Pre-Production Kit

*Epic Cinema Pro · © 2026 Petros AI-Tech Agency. All rights reserved.*

`scripts/compile_prompts.py` generates all of these automatically from `bible.json` and `beats.json`.
The templates below are the logic behind them, for when you work by hand in any app.

**Order matters:** characters → expressions → costumes → props → locations → environments →
storyboards or keyframes → poster and title art. Each later sheet uses earlier ones as references, so
identity carries forward.

| # | Sheet | Purpose | Layout | Reference inputs |
|---|---|---|---|---|
| 1 | **Character turnaround** | Lock the face and body | Front, 3/4, profile, back (full body) + head close-up, neutral base clothes, grey backdrop | none (text only) |
| 2 | **Expression sheet** | Lock the face across emotions | 3×2 head-and-shoulders: neutral, joy, anger, grief, fear, contempt | turnaround |
| 3 | **Costume sheet** (one per look) | Lock the wardrobe on that face | Front, back, 3/4 full body + 3 detail close-ups (fabric, accessories, footwear) | turnaround |
| 4 | **Prop sheet** | Lock hero props | Hero 3/4, front, side, top, in-hand scale | none, or a real product photo |
| 5 | **Location sheet** | Lock the place | 2×2: exterior establisher, interior master, reverse angle, texture detail | none, or real location photos |
| 6 | **Environment / lighting plate** | Lock time of day, weather, light | Empty set, master angle, the scene's lighting recipe | location sheet |
| 7a | **Storyboard grid** (single-reference video tools such as Grok) | All cuts of a beat in one image | 1×1, 2×1, 3×1, 2×2, 3×2 or 3×3 grid, hairline dividers, no text | costume + environment sheets |
| 7b | **Keyframes** (multi-reference tools such as Kling, Seedance, Veo, Wan) | One still per cut | Single frame per shot | costume + environment sheets |
| 8 | **Poster / key art / title card** | Marketing and packaging | Poster layout; text best with Ideogram or GPT Image | everything |

## Universal Quality Clauses (in every sheet)

- *Medium lock:* "Real human actor photographed on a cinema camera — photorealistic, not illustration,
  not CGI" (or the stylised equivalent for animation).
- *Skin truth:* "Render every skin tone exactly as described… never lightened, greyed, ashy or
  over-smoothed."
- *Detail:* "Ultra-high-resolution photographic detail, tack-sharp eyes, visible skin pores, fine hair
  strands, true fabric weave, no noise, no blur."
- *Clean:* "No text, captions, logos, watermarks, panel numbers or speech bubbles."
- *Neutral light for sheets:* even 5600K studio light, so the true colours read. Mood lighting belongs
  in keyframes and video, not in identity sheets.

## Sheet QA (Continuity Supervisor)

Reject and regenerate when: the face changes between views; the skin tone shifts or lightens; there
are extra or missing fingers; garment details differ from the description; text or watermarks appear;
the background is busy on an identity sheet; or the image is soft or low-resolution.

## Manual Workflow in Popular Apps

- **Google Flow / Gemini (Nano Banana Pro):** upload the turnaround as an "ingredient", then generate
  costume sheets referencing it. Choose 4K output.
- **Midjourney V8:** generate the turnaround, then use it with `--oref <url> --ow 100` for costumes and
  keyframes, and `--sref` for a consistent look.
- **Higgsfield:** pick the image model (Nano Banana Pro, GPT Image 2.6, Seedream) and use its character
  or Soul ID features with the turnaround.
- **ChatGPT (GPT Image 2.6):** attach the turnaround and ask for "the same person" in each costume.
- **ComfyUI / Stable Diffusion:** for recurring leads in a series, train a LoRA on 15–30 approved sheet
  crops.
