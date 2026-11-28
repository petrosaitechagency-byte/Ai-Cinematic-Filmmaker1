# Data Schemas

*Epic Cinema Pro · © 2026 Petros AI-Tech Agency. All rights reserved.*

Complete working examples: `examples/nollywood/` (bible, scenes, beats, script),
`examples/bollywood/`, `examples/hollywood/`, `examples/advert/`.

## `script.json`, narrative formats (nollywood / hollywood / bollywood)

```json
{
  "title": "…", "format": "nollywood", "genre": "…", "logline": "…",
  "languages": ["English", "Nigerian Pidgin", "Igbo"], "writer": "Petros AI-Tech Agency",
  "runtime": "…", "rating": "PG-13", "synopsis": "…",
  "cast": [{"name": "Adaeze Obiora", "description": "early 30s, …"}],
  "scenes": [{
    "number": 1, "int_ext": "INT", "location": "Obiora mansion, Chief's study", "time": "NIGHT",
    "characters": ["Adaeze"], "costume_notes": ["…"], "props": ["…"], "mood": "…",
    "elements": [
      {"type": "action", "text": "…"},
      {"type": "dialogue", "character": "Adaeze", "parenthetical": "whispering", "extension": "V.O.",
       "language": "Igbo", "text": "…", "script_native": "(optional, e.g. Devanagari)", "translation": "…"},
      {"type": "shot", "text": "CLOSE ON the signature"},
      {"type": "transition", "text": "CUT TO:"},
      {"type": "song", "title": "…", "situation": "…", "mood": "…", "picturisation": "…",
       "locations": "…", "choreography": "…", "lyrics": ["original lines"], "lyrics_translation": ["…"]},
      {"type": "interval"},
      {"type": "note", "text": "…"}
    ]
  }]
}
```

## `script.json`, advert

```json
{
  "title": "…", "format": "advert", "writer": "…",
  "spot": {"brand": "…", "product": "…", "duration": 30, "version": "…", "platforms": ["TikTok"],
           "objective": "…", "audience": "…", "key_message": "…", "framework": "PAS",
           "cta": "…", "mandatories": ["…"]},
  "rows": [{"time": "0:00–0:02", "video": "…", "audio": "…", "super": "…"}],
  "cutdowns": [{"duration": 15, "notes": "…"}]
}
```

## `bible.json`

```json
{
  "title": "…", "industry": "nollywood", "genre": "…", "languages": ["…"], "rating": "PG-13",
  "visual_style": {"medium": "…", "look": "…", "camera_and_lens": "…", "film_stock": "…",
                   "grade": "…", "color_palette": ["…"], "aspect_ratio": "16:9"},
  "characters": [{
    "id": "adaeze", "name": "…", "role": "…", "age": "…", "gender": "…", "ethnicity": "…",
    "skin_tone": "…Monk 8, warm red-gold undertone…", "face": "…", "eyes": "…", "nose": "…", "lips": "…",
    "hair": "…", "facial_hair": "…", "build": "…", "height": "…", "distinguishing_marks": "…", "makeup": "…",
    "appearance": "(optional free text)",
    "voice": {"timbre": "…", "pitch": "…", "accent": "…", "pace": "…", "signature": "…"},
    "default_outfit_id": "…",
    "base_sheet_url": "(written by generate_images.py)", "expression_sheet_url": "…"
  }],
  "costumes": [{"id": "…", "character_id": "…", "name": "…", "description": "…", "fabric": "…",
                "colors": "…", "accessories": "…", "footwear": "…", "hair_and_makeup": "…",
                "condition": "pristine", "scenes": ["scene_01"], "sheet_url": ""}],
  "props": [{"id": "…", "name": "…", "description": "…", "materials": "…", "condition": "…",
             "hero": true, "sheet_url": ""}],
  "locations": [{"id": "…", "name": "…", "description": "…", "geography": "…", "architecture": "…",
                 "set_dressing": "…", "sheet_url": ""}],
  "environments": [{"id": "…", "location_id": "…", "name": "…", "time_of_day": "night",
                    "weather": "…", "lighting_lock": "…", "description": "…", "sheet_url": ""}]
}
```

`outfits` is accepted as an alias of `costumes` (v1 projects). Every `*_url` field may get a
`*_url_remote` twin (the host URL); the local file is the master copy.

## `scenes.json` (input to `plan_beats.py`)

```json
[{"scene_id": "scene_01", "seconds": 30, "environment_id": "study_night", "time_of_day": "night",
  "pacing": "dialogue", "mood": "tense discovery", "lighting_recipe": "…"}]
```

`pacing`: hollywood · nollywood · bollywood · advert · song · action · dialogue · documentary.

## `beats.json`

```json
{
  "video_tool": "kling-4.0", "industry": "nollywood", "target_seconds": 60,
  "beats": [{
    "beat_id": "beat_001", "scene_id": "scene_01", "duration": 15, "video_tool": "kling-4.0",
    "storyboard": {"mode": "keyframes", "grid": "2x2"},
    "environment_id": "study_night", "time_of_day": "night", "lighting_recipe": "…", "mood": "…",
    "active_character_ids": ["adaeze"], "character_outfits": {"adaeze": "adaeze_mourning"},
    "active_prop_ids": ["forged_will"], "dramatic_function": "hook", "hook_candidate": false,
    "look": ["low-key-lighting", "atmospheric-haze", "warm-amber"],
    "cuts": [{
      "panel": 1, "position": "top-left", "start": 0.0, "end": 3.8, "time_range": "0.0s-3.8s",
      "word_budget": 9, "shot_size": "Wide", "angle": "eye-level", "lens_mm": 32,
      "movement": "slow push-in", "action": "…", "eyeline": "…", "micro_expression": "…",
      "audio_mode": "on_camera | silent_reaction | offscreen_vo | narration | song | ambient",
      "techniques": ["dolly-in", "rembrandt-lighting", "85mm-portrait"],
      "speaker_id": "adaeze", "speech_text": "…", "language": "English", "delivery": "…", "sfx": "…"
    }]
  }]
}
```

Rules: `offscreen_vo` only on shots whose action says there's no face in frame (for example "no faces
in frame"). `dramatic_function`: hook, status_trap, escalation, turn, reveal, confrontation, climax,
cliffhanger, resolution.

## `series_memory.json`

```json
{"premise_and_tone": "…", "episode_recaps": ["Episode 1: …"], "active_plot_threads": ["…"],
 "user_directives": ["Keep Adaeze calm, never screaming."]}
```
