"""Pre-flight validation: catch continuity, lip-sync and tool-limit mistakes before credits are spent.

Copyright (c) 2026 Petros AI-Tech Agency. All rights reserved.
"""

from __future__ import annotations

from typing import Any

from . import techniques as tech
from .beats import valid_durations
from .prompts import by_id, outfits_of

AUDIO_MODES = {"on_camera", "silent_reaction", "offscreen_vo", "narration", "song", "ambient",
               "offscreen_l_cut", "offscreen_j_cut"}
import re

FACE_WORDS = ("face", "eyes", "mouth", "lips", "portrait", "close-up of", "smiles", "frowns")
FACE_FREE = re.compile(r"\bno (living |human |visible )?(faces?|people|one)\b|face-free|faceless|empty (room|frame)", re.I)


def validate(bible: dict[str, Any], beats: list[dict[str, Any]], spec: dict[str, Any],
             target_seconds: float | None = None) -> dict[str, list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    chars = by_id(bible.get("characters"))
    costumes = by_id(outfits_of(bible))
    envs = by_id(bible.get("environments"))
    props = by_id(bible.get("props"))
    locs = by_id(bible.get("locations"))
    valid = set(valid_durations(spec))

    # ---- bible integrity
    for o in costumes.values():
        if o.get("character_id") not in chars:
            errors.append(f"costume '{o['id']}' points to unknown character '{o.get('character_id')}'")
    for e in envs.values():
        if e.get("location_id") and e["location_id"] not in locs:
            warnings.append(f"environment '{e['id']}' points to unknown location '{e['location_id']}'")
    for c in chars.values():
        if not any(c.get(k) for k in ("appearance", "skin_tone", "face", "hair")):
            errors.append(f"character '{c['id']}' has no physical description — faces will drift")
        if not c.get("voice"):
            warnings.append(f"character '{c['id']}' has no locked voice profile")

    # ---- beats
    seen_ids: set[str] = set()
    scene_wardrobe: dict[tuple[str, str], str] = {}
    scene_tod: dict[str, str] = {}
    for b in beats:
        bid = b.get("beat_id", "?")
        if bid in seen_ids:
            errors.append(f"{bid}: duplicate beat_id")
        seen_ids.add(bid)
        if b.get("duration") not in valid:
            errors.append(f"{bid}: {b.get('duration')}s is not a valid length for {spec['name']} "
                          f"(valid: {sorted(valid)[0]}-{sorted(valid)[-1]}{', allowed ' + str(sorted(valid)) if spec['durations'].get('allowed') else ''})")
        cuts = b.get("cuts") or []
        if not cuts:
            errors.append(f"{bid}: no cuts")
        if len(cuts) > int(spec.get("max_shots") or 1):
            errors.append(f"{bid}: {len(cuts)} cuts but {spec['name']} holds at most {spec.get('max_shots')} per generation")
        if b.get("environment_id") and b["environment_id"] not in envs:
            errors.append(f"{bid}: unknown environment '{b['environment_id']}'")
        for cid in b.get("active_character_ids", []):
            if cid not in chars:
                errors.append(f"{bid}: unknown character '{cid}'")
            elif cid not in (b.get("character_outfits") or {}):
                warnings.append(f"{bid}: '{cid}' is on screen with no costume assigned")
        for cid, oid in (b.get("character_outfits") or {}).items():
            if oid not in costumes:
                errors.append(f"{bid}: unknown costume '{oid}' for '{cid}'")
            elif costumes[oid].get("character_id") != cid:
                errors.append(f"{bid}: costume '{oid}' belongs to '{costumes[oid].get('character_id')}', not '{cid}'")
            key = (b.get("scene_id", ""), cid)
            if key in scene_wardrobe and scene_wardrobe[key] != oid:
                warnings.append(f"{bid}: '{cid}' changes costume mid-scene {key[0]} ({scene_wardrobe[key]} -> {oid}). "
                                "Intentional? Log it in the continuity notes.")
            scene_wardrobe.setdefault(key, oid)
        for pid in b.get("active_prop_ids", []):
            if pid not in props:
                errors.append(f"{bid}: unknown prop '{pid}'")
        tod = b.get("time_of_day") or envs.get(b.get("environment_id", ""), {}).get("time_of_day", "")
        sid = b.get("scene_id", "")
        if tod and sid in scene_tod and scene_tod[sid] != tod:
            warnings.append(f"{bid}: time of day jumps inside {sid} ({scene_tod[sid]} -> {tod})")
        if tod:
            scene_tod.setdefault(sid, tod)

        _, unknown_look = tech.resolve(b.get("look"))
        for u in unknown_look:
            errors.append(f"{bid}: unknown look technique '{u}' (see scripts/list_techniques.py)")
        dur = float(b.get("duration") or 0)
        if cuts and abs(float(cuts[-1].get("end", dur)) - dur) > 0.15:
            errors.append(f"{bid}: last cut ends at {cuts[-1].get('end')}s but beat is {dur}s")
        for c in cuts:
            tag = f"{bid} shot {c.get('panel')}"
            mode = c.get("audio_mode") or ""
            if mode and mode not in AUDIO_MODES:
                errors.append(f"{tag}: unknown audio_mode '{mode}'")
            line = (c.get("speech_text") or "").strip()
            if mode == "on_camera" and not line:
                warnings.append(f"{tag}: on_camera with no line — use silent_reaction")
            if line and mode in ("", "silent_reaction", "ambient"):
                errors.append(f"{tag}: has dialogue but audio_mode is '{mode or 'empty'}'")
            if mode == "on_camera" and c.get("speaker_id") and c["speaker_id"] not in chars:
                errors.append(f"{tag}: speaker '{c['speaker_id']}' is not in the cast")
            if mode in ("offscreen_vo", "offscreen_l_cut", "offscreen_j_cut"):
                act = (c.get("action") or "").lower()
                if any(w in act for w in FACE_WORDS) and not FACE_FREE.search(act):
                    errors.append(f"{tag}: off-screen voice over a visible face — the model will lip-sync it onto "
                                  "the wrong person. Use a face-free insert or make it on_camera.")
            found, unknown = tech.resolve(c.get("techniques"))
            for u in unknown:
                errors.append(f"{tag}: unknown technique '{u}' (see scripts/list_techniques.py)")
            moves = [t["name"] for t in found if t.get("camera_move")]
            if len(moves) > 1:
                warnings.append(f"{tag}: {len(moves)} camera movements ({', '.join(moves)}) — keep one per shot")
            timefx = [t["name"] for t in found if t.get("no_dialogue")]
            if timefx and mode in ("on_camera", "song") and line:
                warnings.append(f"{tag}: {', '.join(timefx)} on a lip-synced line will break the sync — "
                                "move the line to a real-time shot")
            seconds = float(c.get("end", 0)) - float(c.get("start", 0))
            words = len(line.split())
            if words and seconds > 0 and words / seconds > 3.2:
                warnings.append(f"{tag}: {words} words in {seconds:.1f}s is too fast to lip-sync cleanly")
            if not (c.get("action") or "").strip():
                warnings.append(f"{tag}: no action written yet")
            if c.get("action") and not c.get("eyeline") and not FACE_FREE.search(c.get("action", "")):
                warnings.append(f"{tag}: no eyeline target — characters may stare into the lens")
            if not spec.get("lip_sync") and mode in ("on_camera", "song"):
                warnings.append(f"{tag}: {spec['name']} has no reliable lip-sync — plan dialogue in post")

    if target_seconds:
        runtime = sum(float(b.get("duration") or 0) for b in beats)
        if abs(runtime - target_seconds) > max(5.0, target_seconds * 0.05):
            warnings.append(f"runtime {runtime:.0f}s differs from target {target_seconds:.0f}s")
    return {"errors": errors, "warnings": warnings}
