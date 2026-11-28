# Continuity System

*Epic Cinema Pro · © 2026 Petros AI-Tech Agency. All rights reserved.*

AI films fall apart on continuity: a face drifts, a gele changes colour, night becomes day mid-scene.
Prevent this with **locks**, a **log** and **automatic checks**.

## The Locks

| Lock | Where it lives | Rule |
|---|---|---|
| Identity | `characters[]` + turnaround and expression sheets | Every character prompt reuses the full description and the approved sheet |
| Wardrobe | `costumes[]` + `beats[].character_outfits` | One costume ID per character per scene; changes must be motivated |
| Props | `props[]` + `beats[].active_prop_ids` | Hero props have sheets; record their *state* in the action ("seal now broken") |
| Place and light | `environments[]` + `beats[].environment_id`, `time_of_day`, `lighting_recipe` | Beats never cross scenes; one lighting recipe per scene |
| Screen direction | `cuts[].eyeline`, action text | 180° rule; state "frame left / frame right" in dialogue scenes |
| Voice | `characters[].voice` | The same timbre, accent and pace in every line; voice-transfer tools (MiniMax H3) for long projects |

## The Log (`continuity_log.md`, kept by the Continuity Supervisor)

```
beat_007 | scene_03 | Adaeze: gele removed (argument) -> stays off through scene_04
beat_009 | regenerated: Emeka looked into lens -> added "eyes on Adaeze across the desk", 3/4 profile
beat_012 | prop forged_will: torn in half -> torn version in all later beats
```

## Automatic Checks — `scripts/validate_project.py`

Errors (must fix): invalid beat length for the tool; too many cuts; unknown characters, costumes,
props or environments; a costume worn by the wrong character; **off-screen voice over a visible face**;
dialogue on a silent shot; cut timing that doesn't add up.

Warnings (review): a costume change mid-scene; a time-of-day jump in a scene; a missing eyeline; a
missing voice profile; dialogue too fast for lip-sync; a lip-sync-less tool given dialogue; runtime
drift.

## Series Memory (`series_memory.json`)

For episodes and long features, keep: premise and tone, episode recaps (2–3 lines each), open threads,
and user directives. **Never rename existing IDs or regenerate approved sheets** between episodes; reuse
them so faces stay identical across the whole series. Keep the image files themselves (`assets/`) as
master copies, because hosted URLs expire.
