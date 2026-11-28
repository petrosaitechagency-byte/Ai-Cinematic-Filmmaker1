"""Prompt compilers: tool-specific VIDEO prompts and design-sheet IMAGE prompts.

Every video model "hears" prompts differently. Kling wants numbered shots, Veo wants a
cinematic paragraph with quoted dialogue, Runway wants one camera move, HeyGen avatars
want a presenter script. This module turns one bible + beats plan into the right dialect.

Copyright (c) 2026 Petros AI-Tech Agency. All rights reserved.
"""

from __future__ import annotations

from typing import Any

from . import techniques as tech

# ---------------------------------------------------------------- shared helpers

QUALITY_STILL = (
    "Ultra-high-resolution photographic detail, tack-sharp focus on the eyes, visible skin pores and "
    "fine hair strands, true fabric weave, clean accurate exposure, no noise, no blur, no artefacts."
)
QUALITY_VIDEO = "Crisp high-resolution cinematic footage, stable faces and hands, natural motion blur only."
SKIN_TRUTH = (
    "Render every skin tone exactly as described, with natural undertones and healthy sheen — "
    "never lightened, greyed, ashy or over-smoothed."
)
NO_TEXT = "No text, captions, logos, watermarks, panel numbers or speech bubbles in the image."
EYELINE = (
    "Candid narrative cinema: characters never look into the lens; every gaze lands on a scene partner, "
    "an object, or a point off-camera as specified."
)
LIPSYNC = (
    "Only the named speaker's lips move during their line; every other visible face keeps lips closed."
)
PROSODY = "Each line is performed with the exact vocal delivery given — pitch, pace, volume and social status."


def outfits_of(bible: dict[str, Any]) -> list[dict[str, Any]]:
    return list(bible.get("costumes") or bible.get("outfits") or [])


def chars_by_id(bible: dict[str, Any]) -> dict[str, dict[str, Any]]:
    return {c["id"]: c for c in bible.get("characters", [])}


def by_id(items: list[dict[str, Any]] | None) -> dict[str, dict[str, Any]]:
    return {i["id"]: i for i in (items or []) if "id" in i}


def style_line(bible: dict[str, Any], short: bool = False) -> str:
    vs = bible.get("visual_style") or {}
    if isinstance(vs, str):
        return vs
    keys = ("medium", "look", "grade") if short else ("medium", "look", "camera_and_lens", "film_stock", "grade")
    parts = [vs.get(k) for k in keys]
    pal = vs.get("color_palette")
    if pal and not short:
        parts.append("palette: " + ", ".join(pal))
    return "; ".join(p for p in parts if p) or (
        "Hyperrealistic live-action cinema, real human actors, 35mm film look, shallow depth of field, natural motivated light"
    )


def is_stylized(bible: dict[str, Any]) -> bool:
    txt = style_line(bible).lower()
    return any(k in txt for k in ("anime", "cartoon", "animation", "animated", "pixar", "3d render",
                                  "claymation", "illustration", "cel-shaded", "stylized", "comic"))


def describe_character(c: dict[str, Any]) -> str:
    """Full physical description built from structured fields (falls back to free-text `appearance`)."""
    fields = [
        ("", c.get("age")),
        ("", c.get("ethnicity")),
        ("", c.get("gender")),
        ("skin: ", c.get("skin_tone")),
        ("face: ", c.get("face")),
        ("eyes: ", c.get("eyes")),
        ("nose: ", c.get("nose")),
        ("lips: ", c.get("lips")),
        ("hair: ", c.get("hair")),
        ("facial hair: ", c.get("facial_hair")),
        ("build: ", c.get("build")),
        ("height: ", c.get("height")),
        ("signature details: ", c.get("distinguishing_marks")),
        ("makeup: ", c.get("makeup")),
    ]
    structured = ", ".join(f"{label}{val}" for label, val in fields if val)
    free = c.get("appearance", "")
    return "; ".join(x for x in (structured, free) if x) or c.get("name", c.get("id", "character"))


def voice_of(c: dict[str, Any] | None) -> str:
    if not c:
        return ""
    v = c.get("voice")
    if isinstance(v, dict):
        return ", ".join(str(x) for x in (v.get("timbre"), v.get("pitch"), v.get("accent"), v.get("pace"), v.get("signature")) if x)
    return str(v or "")


def ref_token(spec: dict[str, Any], n: int, label: str) -> str:
    return spec.get("ref_syntax", "[REF {n}: {label}]").format(n=n, label=label)


def beat_references(beat: dict[str, Any], bible: dict[str, Any], spec: dict[str, Any]) -> list[dict[str, str]]:
    """Ordered reference list for a beat, trimmed to the model's reference limit."""
    limit = int(spec.get("max_ref_images") or 1)
    mode = spec.get("storyboard_mode", "grid")
    refs: list[dict[str, str]] = []
    grid_path = beat.get("storyboard_grid_url") or f"assets/storyboards/{beat['beat_id']}__grid.png"
    if mode == "grid" or limit == 1:
        return [{"label": f"storyboard {beat['beat_id']}", "path": grid_path,
                 "token": ref_token(spec, 1, f"storyboard {beat['beat_id']}")}]
    if mode == "first_frame":
        first_cut = (beat.get("cuts") or [{}])[0]
        path = (beat.get("first_frame_url") or first_cut.get("keyframe_url")
                or f"assets/keyframes/{beat['beat_id']}__k1.png")
        return [{"label": f"opening frame {beat['beat_id']}", "path": path,
                 "token": ref_token(spec, 1, f"opening frame {beat['beat_id']}")}]
    costumes = by_id(outfits_of(bible))
    chars = chars_by_id(bible)
    for cid, oid in (beat.get("character_outfits") or {}).items():
        o = costumes.get(oid, {})
        refs.append({"label": f"{chars.get(cid, {}).get('name', cid)} in {o.get('name', oid)}",
                     "path": o.get("sheet_url") or f"assets/costumes/{cid}__{oid}.png"})
    env = by_id(bible.get("environments")).get(beat.get("environment_id", ""))
    if env:
        refs.append({"label": f"set: {env.get('name', env['id'])}",
                     "path": env.get("sheet_url") or f"assets/environments/{env['id']}.png"})
    for pid in beat.get("active_prop_ids", []):
        p = by_id(bible.get("props")).get(pid)
        if p and p.get("hero"):
            refs.append({"label": f"prop: {p.get('name', pid)}", "path": p.get("sheet_url") or f"assets/props/{pid}.png"})
    for cut in beat.get("cuts", []):
        refs.append({"label": f"keyframe shot {cut['panel']}",
                     "path": cut.get("keyframe_url") or f"assets/keyframes/{beat['beat_id']}__k{cut['panel']}.png"})
    # keep identity sheets first; drop trailing keyframes when over the limit
    refs = refs[:limit]
    for n, r in enumerate(refs, start=1):
        r["token"] = ref_token(spec, n, r["label"])
    return refs


def camera_of(cut: dict[str, Any]) -> str:
    size = cut.get("shot_size") or cut.get("shot_type") or "Medium shot"
    bits = [size]
    if cut.get("angle"):
        bits.append(cut["angle"])
    if cut.get("lens_mm"):
        bits.append(f"{cut['lens_mm']}mm lens")
    if cut.get("movement"):
        bits.append(cut["movement"])
    extra = tech.phrases(cut.get("techniques"))
    if extra:
        bits.append(extra)
    return ", ".join(bits)


def audio_of(cut: dict[str, Any], chars: dict[str, dict[str, Any]], *, music_allowed: bool) -> str:
    mode = cut.get("audio_mode") or ("on_camera" if cut.get("speech_text") else "silent_reaction")
    spk = chars.get(cut.get("speaker_id") or "")
    name = spk.get("name") if spk else (cut.get("speaker_id") or "Narrator")
    line = (cut.get("speech_text") or "").strip()
    lang = f" in {cut['language']}" if cut.get("language") else ""
    delivery = cut.get("delivery") or "natural grounded delivery matching the scene"
    voice = voice_of(spk)
    voice_txt = f" (voice: {voice})" if voice else ""
    if mode == "on_camera" and line:
        return (f'{name}{voice_txt} speaks{lang}, {delivery}: "{line}" '
                f"Only {name}'s lips move; any other visible face stays silent, lips closed.")
    if mode == "offscreen_vo" and line:
        return (f'Off-screen voice of {name}{voice_txt}{lang}, {delivery}: "{line}" '
                "No face is visible in this shot, so no lips move.")
    if mode == "narration" and line:
        return f'Narration voice-over{voice_txt}{lang}, {delivery}: "{line}"'
    if mode == "song":
        lyric = f' lip-syncing the lyric "{line}"' if line else ""
        return f"Song playback: {name}{lyric}, performing in rhythm with the music."
    if mode == "ambient":
        return "No dialogue. Ambient sound only."
    return "No dialogue: a silent reaction, every visible mouth closed; quiet room tone."


def audio_boundary(beat: dict[str, Any], music_allowed: bool) -> str:
    if music_allowed or any(c.get("audio_mode") == "song" for c in beat.get("cuts", [])):
        return "AUDIO: dialogue and song vocals clear and forward, music mixed under dialogue, natural foley."
    return "AUDIO: realistic dialogue and subtle ambient foley only; no background music."


def continuity_line(beat: dict[str, Any], bible: dict[str, Any]) -> str:
    chars = chars_by_id(bible)
    costumes = by_id(outfits_of(bible))
    env = by_id(bible.get("environments")).get(beat.get("environment_id", ""), {})
    wear = [f"{chars.get(cid, {}).get('name', cid)} wears {costumes.get(oid, {}).get('description', oid)}"
            for cid, oid in (beat.get("character_outfits") or {}).items()]
    bits = []
    if env:
        bits.append(f"Set: {env.get('name', env.get('id'))} — {env.get('description', '')}".strip(" —"))
    tod = beat.get("time_of_day") or env.get("time_of_day")
    light = beat.get("lighting_recipe") or env.get("lighting_lock")
    if tod or light:
        bits.append(f"Light: {tod or ''}{', ' if tod and light else ''}{light or ''}")
    if wear:
        bits.append("Wardrobe: " + "; ".join(wear))
    look = tech.phrases(beat.get("look"))
    if look:
        bits.append("Scene look: " + look)
    return ". ".join(bits) + ("." if bits else "")


# ---------------------------------------------------------------- video dialects

def _cut_body(cut: dict[str, Any], chars: dict[str, dict[str, Any]], music: bool) -> str:
    parts = [f"{camera_of(cut)}: {cut.get('action', '').rstrip('.')}."]
    if cut.get("eyeline"):
        parts.append(f"Eyeline: {cut['eyeline'].rstrip('.')}.")
    if cut.get("micro_expression"):
        parts.append(f"Expression: {cut['micro_expression'].rstrip('.')}.")
    parts.append(audio_of(cut, chars, music_allowed=music))
    if cut.get("sfx"):
        parts.append(f"SFX: {cut['sfx'].rstrip('.')}.")
    return " ".join(parts)


def video_prompt(beat: dict[str, Any], bible: dict[str, Any], spec: dict[str, Any], aspect_ratio: str = "16:9",
                 music_allowed: bool = False) -> dict[str, Any]:
    chars = chars_by_id(bible)
    dialect = spec.get("prompt_dialect", "timestamped")
    refs = beat_references(beat, bible, spec)
    ref_intro = ""
    if refs:
        if "{label}" in spec.get("ref_syntax", ""):
            ref_intro = "References: " + " ".join(r["token"] for r in refs) + ". "
        else:
            ref_intro = "References: " + "; ".join(f"{r['token']} = {r['label']}" for r in refs) + ". "
    style = style_line(bible, short=True)
    kind = "animated" if is_stylized(bible) else "live-action"
    cont = continuity_line(beat, bible)
    cuts = beat.get("cuts", [])
    post_notes: list[str] = []
    frame = f"{aspect_ratio} full-frame, no letterboxing, no split screen, no grid borders."

    if dialect == "multishot":
        head = (f"{ref_intro}Candid {kind} film scene, multi-shot, {len(cuts)} shots, {beat['duration']}s, "
                f"characters never look into the lens. {cont}")
        lines = [f"Shot {c['panel']} ({c['start']:.1f}-{c['end']:.1f}s): {_cut_body(c, chars, music_allowed)}" for c in cuts]
        tail = f"Look: {style}. {frame} {EYELINE} {LIPSYNC} {PROSODY} {audio_boundary(beat, music_allowed)}"
        prompt = " ".join(x.strip() for x in [head] + lines + [tail] if x.strip())
    elif dialect == "veo":
        shots = []
        for i, c in enumerate(cuts):
            lead = "Opening shot" if i == 0 else "Cut to"
            body = _cut_body(c, chars, music_allowed)
            shots.append(f"{lead} — {body}")
        prompt = (f"{ref_intro}{cont} " + " ".join(shots) +
                  f" Look: {style}. {frame} {EYELINE} {audio_boundary(beat, music_allowed)}")
        if len(cuts) > int(spec.get("max_shots") or 1):
            post_notes.append("More cuts than this model holds reliably: split the beat or merge shots.")
    elif dialect == "runway":
        c = cuts[0] if cuts else {}
        prompt = (f"{camera_of(c)}. {c.get('action', '').rstrip('.')}. "
                  f"{('Eyeline: ' + c['eyeline'].rstrip('.') + '. ') if c.get('eyeline') else ''}"
                  f"{cont} {style}. {frame} Characters never look into the lens.")
        for c2 in cuts:
            if c2.get("speech_text"):
                post_notes.append(f"Dialogue for post (lip-sync/VO tool) at {c2['time_range']}: "
                                  f"{chars.get(c2.get('speaker_id', ''), {}).get('name', c2.get('speaker_id', ''))}: \"{c2['speech_text']}\"")
        if len(cuts) > 1:
            post_notes.append("Single-shot model: generate one clip per cut and cut them together in the edit.")
    elif dialect == "shotlist":
        blocks = []
        for c in cuts:
            blocks.append(
                f"SHOT {c['panel']} [{c['time_range']}] — Subject & action: {c.get('action', '').rstrip('.')}. "
                f"Camera: {camera_of(c)}. Eyeline: {c.get('eyeline') or 'on scene partner'}. "
                f"Dialogue: {audio_of(c, chars, music_allowed=music_allowed)} "
                f"Ambience & SFX: {c.get('sfx') or 'natural room tone'}."
            )
        prompt = (f"{ref_intro}Candid {kind} scene; characters never look into the lens. Setting & light: {cont} "
                  + " ".join(blocks) + f" Look: {style}. {frame} {LIPSYNC} {audio_boundary(beat, music_allowed)}")
    elif dialect == "avatar":
        spk_ids = [c.get("speaker_id") for c in cuts if c.get("speaker_id")]
        presenter = chars.get(spk_ids[0], {}) if spk_ids else {}
        script = " (pause) ".join(c["speech_text"].strip() for c in cuts if c.get("speech_text"))
        prompt = "\n".join([
            f"AVATAR: {presenter.get('name', 'Presenter')} — {describe_character(presenter) if presenter else ''}",
            f"VOICE: {voice_of(presenter) or 'warm, confident, conversational'}",
            f"LANGUAGE: {next((c['language'] for c in cuts if c.get('language')), 'English')}",
            f"BACKGROUND / SCENE: {cont or 'clean branded set'}",
            f"FRAMING: {camera_of(cuts[0]) if cuts else 'Medium close-up'}, eyes to lens is ALLOWED for presenters",
            f"DELIVERY: {next((c['delivery'] for c in cuts if c.get('delivery')), 'clear, upbeat, natural pauses')}",
            "SCRIPT:",
            script or "(write the presenter script here)",
        ])
    else:  # timestamped (Grok, Seedance, Wan, MiniMax, Omni, LTX, custom)
        grid_note = (f"Animate the storyboard panels in reading order as {len(cuts)} hard cuts. "
                     if spec.get("storyboard_mode") == "grid" else f"{len(cuts)} hard cuts in this order: ")
        head = (f"{ref_intro}Candid {kind} film footage, characters never look into the lens. {cont} {grid_note.strip()}")
        lines = [f"[{c['time_range']}] Shot {c['panel']}"
                 f"{' (' + c['position'] + ' panel)' if spec.get('storyboard_mode') == 'grid' else ''}: "
                 f"{_cut_body(c, chars, music_allowed)}" for c in cuts]
        tail = f"Look: {style}. {frame} {EYELINE} {LIPSYNC} {PROSODY} {audio_boundary(beat, music_allowed)}"
        prompt = " ".join(x.strip() for x in [head] + lines + [tail] if x.strip())

    for c in cuts:
        for note in tech.edit_notes(c.get("techniques")):
            post_notes.append(f"Edit, shot {c['panel']}: {note}")
    for note in tech.edit_notes(beat.get("look")):
        post_notes.append(f"Edit, whole beat: {note}")
    words = sum(len((c.get("speech_text") or "").split()) for c in cuts)
    budget = sum(int(c.get("word_budget") or 0) for c in cuts)
    if budget and words > budget * 1.2:
        post_notes.append(f"Dialogue ({words} words) is longer than this beat can speak naturally (~{budget}). Trim lines.")
    return {
        "beat_id": beat["beat_id"],
        "video_tool": spec["id"],
        "tool_name": spec["name"],
        "duration": beat["duration"],
        "aspect_ratio": aspect_ratio,
        "resolution": spec.get("max_resolution"),
        "references": refs,
        "prompt": prompt.strip(),
        "negative_prompt": ("looking into camera, extra fingers, warped faces, identity drift, subtitles, "
                            "watermark, text overlays, split screen, cartoon" if not is_stylized(bible) else
                            "photorealism drift, extra fingers, warped faces, subtitles, watermark, split screen"),
        "post_notes": post_notes,
        "target_clip": f"output/clips/{beat['beat_id']}.mp4",
    }


# ---------------------------------------------------------------- image sheets

def _dialect_wrap(text: str, spec: dict[str, Any], aspect_ratio: str, ref_urls: list[str] | None = None) -> dict[str, str]:
    d = spec.get("prompt_dialect", "natural")
    if d == "midjourney":
        params = f" --ar {aspect_ratio} --raw --v 8"
        if ref_urls:
            params += f" --oref {ref_urls[0]} --ow 100"
        return {"prompt": text.replace(NO_TEXT, "").strip() + params,
                "negative_prompt": "--no text, watermark, logo, blur, extra fingers"}
    if d == "sd_tags":
        tags = ", ".join(t.strip() for t in text.replace(";", ",").split(".") if t.strip())
        return {"prompt": f"masterpiece, best quality, ultra detailed, 8k uhd, {tags}",
                "negative_prompt": "lowres, blurry, jpeg artifacts, text, watermark, logo, bad anatomy, extra fingers, "
                                   "deformed face, skin lightening, plastic skin, cartoon"}
    return {"prompt": text, "negative_prompt": ""}


def _medium(bible: dict[str, Any]) -> str:
    return ("Consistent stylized art direction" if is_stylized(bible)
            else "Real human actor photographed on a cinema camera — photorealistic, not illustration, not CGI")


def character_sheet_prompt(c: dict[str, Any], bible: dict[str, Any], kind: str = "turnaround") -> str:
    desc = describe_character(c)
    layouts = {
        "turnaround": "Character reference sheet: four full-body views side by side (front, 3/4, profile, back) plus one "
                      "head-and-shoulders close-up, neutral A-pose, plain fitted neutral-grey base clothing",
        "expressions": "Expression sheet: six head-and-shoulders portraits in a 3x2 grid — neutral, joy, anger, grief, fear, "
                       "quiet contempt — same lighting, same framing, identical face in every cell",
        "headshot": "Casting headshot: chest-up, 3/4 angle, soft key light, eyes sharp",
    }
    return (f"{layouts.get(kind, layouts['turnaround'])}. Subject: {c.get('name', c['id'])} — {desc}. "
            f"{_medium(bible)}. Style: {style_line(bible)}. Seamless mid-grey studio backdrop, soft even 3-point light "
            f"at 5600K so true colours read. {SKIN_TRUTH} Identical facial structure across all views. "
            f"{QUALITY_STILL} {NO_TEXT}")


def costume_sheet_prompt(c: dict[str, Any], costume: dict[str, Any], bible: dict[str, Any]) -> str:
    extras = "; ".join(x for x in (costume.get("fabric"), costume.get("colors"), costume.get("accessories"),
                                   costume.get("footwear"), costume.get("hair_and_makeup"),
                                   f"condition: {costume['condition']}" if costume.get("condition") else "") if x)
    return (f"Costume continuity sheet using the attached character reference — keep the exact same face, skin tone, "
            f"hair, age and body. {c.get('name', c['id'])} wears: {costume.get('description', '')}"
            f"{'; ' + extras if extras else ''}. Layout: full-body front, full-body back, 3/4 view, plus three "
            f"detail close-ups (fabric texture, accessories, footwear). {_medium(bible)}. Style: {style_line(bible)}. "
            f"Neutral studio backdrop, even light. {SKIN_TRUTH} {QUALITY_STILL} {NO_TEXT}")


def prop_sheet_prompt(p: dict[str, Any], bible: dict[str, Any]) -> str:
    return (f"Prop design sheet of {p.get('name', p['id'])}: {p.get('description', '')}"
            f"{'; materials: ' + p['materials'] if p.get('materials') else ''}"
            f"{'; condition: ' + p['condition'] if p.get('condition') else ''}. Layout: hero 3/4 view, front, side, "
            f"top, and one in-hand scale shot. {_medium(bible)}. Product-photography lighting on neutral grey, "
            f"accurate materials and wear. {QUALITY_STILL} {NO_TEXT}")


def location_sheet_prompt(loc: dict[str, Any], bible: dict[str, Any]) -> str:
    return (f"Location scout sheet of {loc.get('name', loc['id'])}: {loc.get('description', '')}"
            f"{'; geography: ' + loc['geography'] if loc.get('geography') else ''}"
            f"{'; architecture: ' + loc['architecture'] if loc.get('architecture') else ''}"
            f"{'; set dressing: ' + loc['set_dressing'] if loc.get('set_dressing') else ''}. Layout 2x2: wide "
            f"establishing exterior, wide interior/master angle, reverse angle, detail texture. No people. "
            f"{_medium(bible).replace('Real human actor photographed', 'Real location photographed')}. "
            f"Style: {style_line(bible)}. {QUALITY_STILL} {NO_TEXT}")


def environment_sheet_prompt(env: dict[str, Any], bible: dict[str, Any]) -> str:
    return (f"Environment lighting plate of {env.get('name', env['id'])}: {env.get('description', '')}. "
            f"Time of day: {env.get('time_of_day', '')}. Weather: {env.get('weather', 'clear')}. "
            f"Lighting: {env.get('lighting_lock', '')}. Empty set ready for actors, master wide angle, eye-level, "
            f"{bible.get('visual_style', {}).get('aspect_ratio', '16:9') if isinstance(bible.get('visual_style'), dict) else '16:9'} frame. "
            f"Style: {style_line(bible)}. {QUALITY_STILL} {NO_TEXT}")


def storyboard_prompt(beat: dict[str, Any], bible: dict[str, Any], aspect_ratio: str) -> str:
    chars = chars_by_id(bible)
    cuts = beat.get("cuts", [])
    grid = beat.get("storyboard", {}).get("grid", "2x2")
    panels = " ".join(
        f"Panel {c['panel']} ({c.get('position', '')}, {camera_of(c)}): {c.get('action', '').rstrip('.')}. "
        f"{('Eyeline: ' + c['eyeline'].rstrip('.') + '. ') if c.get('eyeline') else ''}"
        f"{('Expression: ' + c['micro_expression'].rstrip('.') + '.') if c.get('micro_expression') else ''}"
        for c in cuts)
    names = ", ".join(chars.get(cid, {}).get("name", cid) for cid in beat.get("active_character_ids", []))
    return (f"Single unsliced {grid} cinematic storyboard sheet of {len(cuts)} film stills, equal cells separated by "
            f"thin hairline dividers, every cell composed for {aspect_ratio}. Match the attached character, costume and "
            f"set references exactly{(' — cast: ' + names) if names else ''}. {continuity_line(beat, bible)} "
            f"Style: {style_line(bible)}. {_medium(bible)}. {EYELINE} {panels} {SKIN_TRUTH} {QUALITY_STILL} {NO_TEXT}")


def keyframe_prompt(beat: dict[str, Any], cut: dict[str, Any], bible: dict[str, Any], aspect_ratio: str) -> str:
    return (f"Single cinematic film still, {aspect_ratio} frame, {camera_of(cut)}. {cut.get('action', '').rstrip('.')}. "
            f"{('Eyeline: ' + cut['eyeline'].rstrip('.') + '. ') if cut.get('eyeline') else ''}"
            f"{('Expression: ' + cut['micro_expression'].rstrip('.') + '. ') if cut.get('micro_expression') else ''}"
            f"Match the attached character, costume and set references exactly. {continuity_line(beat, bible)} "
            f"Style: {style_line(bible)}. {_medium(bible)}. {EYELINE} {SKIN_TRUTH} {QUALITY_STILL} {NO_TEXT}")


def asset_manifest(bible: dict[str, Any], beats: list[dict[str, Any]], image_spec: dict[str, Any],
                   video_spec: dict[str, Any], aspect_ratio: str = "16:9") -> list[dict[str, Any]]:
    """Every image the production needs, in dependency order, with prompts in the image tool's dialect."""
    jobs: list[dict[str, Any]] = []
    chars = chars_by_id(bible)

    def add(kind: str, key: str, path: str, text: str, refs: list[str], ar: str, target: dict[str, Any], field: str):
        wrapped = _dialect_wrap(text, image_spec, ar, refs)
        jobs.append({"kind": kind, "id": key, "path": path, "aspect_ratio": ar, "refs": refs,
                     "prompt": wrapped["prompt"], "negative_prompt": wrapped["negative_prompt"],
                     "_target": target, "_field": field})

    for c in bible.get("characters", []):
        add("character", f"{c['id']}__turnaround", f"assets/characters/{c['id']}__turnaround.png",
            character_sheet_prompt(c, bible, "turnaround"), [], "16:9", c, "base_sheet_url")
        add("expressions", f"{c['id']}__expressions", f"assets/characters/{c['id']}__expressions.png",
            character_sheet_prompt(c, bible, "expressions"), [c.get("base_sheet_url") or f"assets/characters/{c['id']}__turnaround.png"],
            "3:2", c, "expression_sheet_url")
    for o in outfits_of(bible):
        c = chars.get(o["character_id"], {"id": o["character_id"]})
        add("costume", f"{o['character_id']}__{o['id']}", f"assets/costumes/{o['character_id']}__{o['id']}.png",
            costume_sheet_prompt(c, o, bible), [c.get("base_sheet_url") or f"assets/characters/{c['id']}__turnaround.png"],
            "16:9", o, "sheet_url")
    for p in bible.get("props", []):
        add("prop", p["id"], f"assets/props/{p['id']}.png", prop_sheet_prompt(p, bible), [], "16:9", p, "sheet_url")
    for loc in bible.get("locations", []):
        add("location", loc["id"], f"assets/locations/{loc['id']}.png", location_sheet_prompt(loc, bible), [], "16:9", loc, "sheet_url")
    for env in bible.get("environments", []):
        add("environment", env["id"], f"assets/environments/{env['id']}.png", environment_sheet_prompt(env, bible),
            [], aspect_ratio, env, "sheet_url")

    costumes = by_id(outfits_of(bible))
    for b in beats:
        refs = [costumes.get(oid, {}).get("sheet_url") or f"assets/costumes/{cid}__{oid}.png"
                for cid, oid in (b.get("character_outfits") or {}).items()]
        env = by_id(bible.get("environments")).get(b.get("environment_id", ""))
        if env:
            refs.append(env.get("sheet_url") or f"assets/environments/{env['id']}.png")
        refs = refs[: int(image_spec.get("max_ref_images") or 1)]
        mode = video_spec.get("storyboard_mode", "grid")
        if mode == "grid" or int(video_spec.get("max_ref_images") or 1) == 1:
            add("storyboard", b["beat_id"], f"assets/storyboards/{b['beat_id']}__grid.png",
                storyboard_prompt(b, bible, aspect_ratio), refs, aspect_ratio, b, "storyboard_grid_url")
        else:
            cuts = b.get("cuts", [])[:1] if mode == "first_frame" else b.get("cuts", [])
            for cut in cuts:
                add("keyframe", f"{b['beat_id']}__k{cut['panel']}", f"assets/keyframes/{b['beat_id']}__k{cut['panel']}.png",
                    keyframe_prompt(b, cut, bible, aspect_ratio), refs, aspect_ratio, cut, "keyframe_url")
    return jobs
