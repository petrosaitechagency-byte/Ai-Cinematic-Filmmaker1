# Crystal-Clear 4K — Stills and Video

*Epic Cinema Pro · © 2026 Petros AI-Tech Agency. All rights reserved.*

**Honest truth:** "4K" in a prompt does not create 4K. Resolution comes from the model's native output
plus a proper AI upscale. This pipeline gets the sharpest result each tool can give.

## Stills (sheets, keyframes, posters)

1. **Pick a native-4K model for hero assets:** Nano Banana Pro (4K) and Seedream 5.0 Pro (4K). Set the
   resolution parameter to 4K (`generate_images.py --resolution 4K`).
2. **Other models:** generate at their maximum native size, then upscale ×2–×4 with **Magnific**,
   **Topaz Gigapixel** or free **Real-ESRGAN / 4x-UltraSharp** in ComfyUI. Use a "creativity" or detail
   setting of low to medium on faces so identity doesn't change.
3. **Prompt for detail the model *can* render:** tack-sharp eyes, visible skin pores, individual hair
   strands, fabric weave, clean exposure, no noise. Avoid "8K masterpiece" spam on natural-language
   models (it only helps SD-style models).
4. **Neutral, even light on identity sheets.** Mood light hides detail and confuses later references.
5. **Export PNG** for sheets (no compression artefacts carried into video).

## Video

| Route | How |
|---|---|
| Native 4K | Kling 4.0 / 3.0 (4K), Veo 3.1 (4K on 8 s clips), Wan 2.7 (4K), Seedance 2.0 4K variant |
| Native 2K | MiniMax H3 (1440p), then upscale |
| 1080p and below | Upscale with **Topaz Video AI**, the host's built-in 4K upscale (Kling, Luma, Veo/Flow), or similar |

Then stitch at 4K: `stitch_movie.py --resolution 2160p`. The stitcher's own resize is Lanczos (clean
but not new detail), so AI-upscale the clips first when they aren't native 4K.

**Delivery specs:** 3840×2160 (16:9) or 2160×3840 (9:16), H.264 CRF 17 (or H.265 for archive),
24 fps, AAC 48 kHz stereo, −14 LUFS. For social, also export 1080p; platforms re-encode 4K harshly.

## Sharpness Killers to Avoid

- Two camera moves in one shot (motion smear)
- Busy patterns on clothing (moiré and shimmer): prefer solids and large prints
- Tiny faces in wide shots (models lose identity under about 10% of frame height); add a closer shot
- Night scenes with no motivated light (noise and mush): always give a practical source
- Re-encoding the same clip many times: the stitcher normalises once and masters once
