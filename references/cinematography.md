# Cinematography & Lighting — The Director of Photography's Handbook

*Epic Cinema Pro · © 2026 Petros AI-Tech Agency. All rights reserved.*

AI models respond to the **language of real cinematography**. Name the shot size, angle, lens, movement
and light (direction, quality, colour temperature, ratio) and you get cinema. Leave them out and you get
stock footage.

---

> The full 424-technique vocabulary (movement, framing, angles, lighting, composition, lenses, colour,
> time, effects, editing, atmosphere, genre and viral looks) is in [cinematic_techniques.md](cinematic_techniques.md).

## 1. Shot Sizes (use these words in `shot_size`)

| Size | Frames | Use |
|---|---|---|
| Extreme wide / establishing | Location dwarfs people | Open a scene, show scale, transitions |
| Wide (full) | Head to toe with environment | Blocking, power positions, entrances |
| Medium wide (cowboy) | Mid-thigh up | Groups, walking dialogue |
| Medium | Waist up | Standard dialogue |
| Medium close-up | Chest up | Primary dialogue, emotion and body together |
| Close-up | Face | Emotion, decisions, **silent reactions** |
| Extreme close-up | Eyes, lips, hands | Tension peaks, tells |
| Insert | Object only | Clues, props, **face-free voice-over shots** |
| Over-the-shoulder | Past one character to another | Conversation, natural eyelines |
| Two-shot | Two characters | Relationship, power balance |
| POV | Character's view | Discovery, menace |

**Angles:** eye-level (neutral), low angle (power, menace, hero entry), high angle (vulnerability),
Dutch tilt (unease, use rarely), overhead or top-down (fate, ritual, food), profile and 3/4 profile
(the default for AI, because it prevents lens-staring).

## 2. Lenses (`lens_mm`, full-frame equivalent)

| Lens | Feel | Use |
|---|---|---|
| 14–24 mm | Expansive, distorted near edges | Epic establishers, cramped rooms, unease |
| 28–35 mm | Natural-wide, immersive | Handheld drama, walk-and-talks, interiors |
| 40–50 mm | Human eye, honest | Dialogue, documentary realism |
| 65–85 mm | Flattering compression, shallow focus | Close-ups, romance, Bollywood glamour |
| 100–135 mm | Isolation, voyeur | Tension, surveillance, ECUs |
| Macro | Texture | Props, jewellery, food, inserts |
| Anamorphic | Oval bokeh, flares, widescreen | Prestige drama and epics |

## 3. Camera Movement (`movement`)

Static (authority, tension) · slow push-in (realisation, threat) · pull-out (isolation, reveal) ·
dolly or track (follow, parallel walks) · pan or tilt (reveal) · crane or jib (grandeur, Bollywood
songs, epic arrivals) · drone (geography: Lagos skyline, palace grounds) · handheld (chaos, intimacy,
fights) · steadicam (fluid long takes, weddings) · orbit or arc (romance, heroic moments) · whip pan
(energy, comedy, songs) · rack focus (shift attention from prop to face).

**AI rule:** one clear movement per shot. Two compound movements in one shot makes faces melt.

## 4. Light Language

- **Key:** the main light. Its *direction* sets the mood: front (flat, commercial), 45° (classic),
  side (drama), back or rim (separation, mystery), under (horror).
- **Fill ratio:** key:fill of 2:1 is bright comedy or ads; 4:1 is drama; 8:1 and up is noir or thriller.
- **Quality:** soft (diffused, large source) for beauty and romance; hard (small source) for grit,
  noon sun and suspense.
- **Colour temperature:** tungsten 3200K (warm), daylight 5600K (neutral), golden hour about 3500K,
  blue hour and moonlight about 7000–9000K (cool). Mixing warm and cool creates instant drama.
- **Practicals:** lamps, candles, neon, phones and TVs in frame. They motivate light and sell realism.
- **Atmosphere:** haze, smoke, harmattan dust, rain and dust beams make light visible.

## 5. Mood → Lighting Recipes (paste into `lighting_recipe` or `lighting_lock`)

| Mood | Recipe |
|---|---|
| Tense discovery / secrets | Single warm practical as key (3200K), cool moonlight rim through blinds (5600K+), 6:1 ratio, deep shadows, haze |
| Romance | Soft golden-hour backlight, warm bounce fill, 2:1, gentle lens flare, 85mm shallow focus |
| Grief / mourning | Overcast soft top light, desaturated warm-grey, low contrast, window light from one side, no hard highlights |
| Power / villain | Hard top-side key, little fill (8:1), underlit eyes or a strong rim, cold or green-tinted shadows |
| Joy / celebration | High-key, bright 5600K with colourful practicals, 2:1, fairy lights and festival colour |
| Horror / spiritual dread | Under or side hard light, flicker (candles, lightning), deep blacks, cold-green or red accents |
| Thriller night exterior | Sodium-vapour orange street light against cyan sky ambience, wet reflective ground, backlit rain |
| Corporate / ad clean | Large soft key at 45°, clean fill, white or brand-colour background, crisp edge light on product |
| Epic / palace | Firelight and torches (2000–2500K), smoke, gold reflections, low-angle key |
| Village morning (Nollywood) | Low sun through dust and smoke from cooking fires, warm 3800K, soft fill from bare earth bounce |
| Bollywood song glamour | Soft frontal beauty key, strong backlight halo, coloured gels, bloom, crane movement |

## 6. Lighting Deep and Varied Skin Tones (critical)

AI models and cameras have historically under-served dark skin. Every prompt must protect it.

- **Expose for the darkest skin in frame.** Never let deep skin fall into the shadows to save a
  highlight elsewhere.
- **Use warm bounce** (gold or amber reflector) for rich undertones. Avoid cold, green or grey fill,
  which makes skin look ashy.
- **Add specular highlights** (a slight natural sheen) on cheekbones, forehead and nose bridge. Deep
  skin reads as three-dimensional through highlights, not through flat brightness.
- **Mixed-tone scenes:** light the darker-skinned actor first, then shape light on the lighter-skinned
  actor with flags or scrims, rather than overexposing them.
- **Colour grade:** protect skin hue (red-orange vector). Never desaturate skin to get a "look"; grade
  the backgrounds instead.
- **Prompt language that works:** "rich deep brown skin with warm red-gold undertones and natural sheen,
  correctly exposed, luminous, never ashy or greyed, no skin lightening".

## 7. Colour Grades by Industry

| Look | Grade |
|---|---|
| New Nollywood prestige | Warm amber skin, teal or emerald shadows, rich golds, controlled contrast, gentle halation |
| Nollywood epic | Earthy ochres, firelight orange, deep reds, dusty atmosphere |
| Hollywood thriller | Teal-orange or cool steel, crushed blacks, desaturated mids |
| Hollywood drama | Naturalistic, slightly warm, soft contrast, film grain |
| Bollywood romance or musical | Saturated primaries, pinks and golds, bloom, glamour softness |
| Bollywood gritty | Desaturated dust, sepia or green tint |
| Ad / product | Clean whites, brand-colour accents, high micro-contrast on product |

## 8. Staging and Continuity Rules

- **180° rule:** keep the camera on one side of the line between two talking characters. State screen
  direction in the action ("Adaeze, frame left, faces right").
- **Eyeline match:** if A looks frame-right at B, B looks frame-left at A in the reverse shot.
- **30° rule:** consecutive shots of the same subject must change angle by at least 30° or change size.
- **Status blocking:** the powerful stand, sit high or move freely; the subordinate kneels, sits low
  or stays near the door.
- **Coverage pattern for dialogue:** wide master → over-the-shoulder pair → close-ups for the turn → a
  silent reaction close-up after the key line.
