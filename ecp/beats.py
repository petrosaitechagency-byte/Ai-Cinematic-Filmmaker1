"""Beat planning: split a story's runtime into generation-sized beats for ANY video model.

A *beat* = one video generation. Its length comes from the chosen model's limits
(min/max/allowed durations) and the cut count from the model's multi-shot ability
plus the pacing of the film industry (Nollywood, Hollywood, Bollywood, advert).

Copyright (c) 2026 Petros AI-Tech Agency. All rights reserved.
"""

from __future__ import annotations

import math
from typing import Any

# Average seconds per camera cut. Editors' rules of thumb, tuned for AI generation
# (AI clips hold identity better with slightly longer shots than live-action trailers).
PACING: dict[str, float] = {
    "hollywood": 3.0,
    "nollywood": 3.8,   # dialogue-led, performance-forward, longer takes
    "bollywood": 2.8,   # faster coverage; songs cut faster still
    "advert": 1.8,      # punchy; the hook lands in the first 2 seconds
    "song": 2.0,
    "action": 1.8,
    "dialogue": 4.0,
    "documentary": 4.5,
}

WORDS_PER_SECOND = 2.5  # natural screen dialogue; 2.0 for grief / weight, 3.0 for arguments

_GRID_NAMES = {
    (1, 1): ["full"],
    (2, 1): ["left", "right"],
    (3, 1): ["left", "center", "right"],
    (2, 2): ["top-left", "top-right", "bottom-left", "bottom-right"],
    (3, 2): ["top-left", "top-center", "top-right", "bottom-left", "bottom-center", "bottom-right"],
    (3, 3): ["top-left", "top-center", "top-right", "middle-left", "center", "middle-right",
             "bottom-left", "bottom-center", "bottom-right"],
}


def uses_refs(spec: dict[str, Any]) -> bool:
    return spec.get("storyboard_mode") in ("keyframes", "grid", "first_frame") and int(spec.get("max_ref_images") or 0) > 0


def valid_durations(spec: dict[str, Any], with_refs: bool | None = None) -> list[int]:
    """Valid single-generation lengths. Some models (Veo) lock the length when reference images are attached."""
    if (uses_refs(spec) if with_refs is None else with_refs) and spec.get("durations_with_refs"):
        return sorted(int(x) for x in spec["durations_with_refs"])
    d = spec["durations"]
    if d.get("allowed"):
        return sorted(int(x) for x in d["allowed"])
    step = int(d.get("step") or 1)
    return list(range(int(d["min"]), int(d["max"]) + 1, step))


def nearest_valid(seconds: float, spec: dict[str, Any]) -> int:
    vals = valid_durations(spec)
    return min(vals, key=lambda v: (abs(v - seconds), -v))


def grid_layout(cuts: int) -> tuple[int, int]:
    """Columns x rows for a storyboard sheet holding `cuts` panels."""
    if cuts <= 1:
        return (1, 1)
    if cuts <= 3:
        return (cuts, 1)
    if cuts == 4:
        return (2, 2)
    if cuts <= 6:
        return (3, 2)
    return (3, 3)


def panel_names(cuts: int) -> list[str]:
    cols, rows = grid_layout(cuts)
    names = _GRID_NAMES.get((cols, rows))
    if names is None:
        names = [f"row {r + 1} col {c + 1}" for r in range(rows) for c in range(cols)]
    return names[:cuts]


def cuts_for(duration: float, spec: dict[str, Any], cut_seconds: float) -> int:
    return max(1, min(int(spec.get("max_shots") or 1), round(duration / max(0.5, cut_seconds))))


def split_cuts(duration: float, cuts: int) -> list[tuple[float, float]]:
    edges = [round(duration * i / cuts, 1) for i in range(cuts + 1)]
    edges[-1] = float(duration)
    return [(edges[i], edges[i + 1]) for i in range(cuts)]


def segment_durations(seconds: float, spec: dict[str, Any], beat_seconds: float | None = None) -> list[int]:
    """Split one continuous segment (usually a scene) into valid beat lengths, correcting drift as it goes."""
    if seconds <= 0:
        return []
    target_len = nearest_valid(beat_seconds or spec.get("sweet_spot_seconds") or spec["durations"]["max"], spec)
    n = max(1, math.ceil(seconds / target_len - 1e-9))
    out: list[int] = []
    for i in range(n):
        remaining = seconds - sum(out)
        out.append(nearest_valid(remaining / (n - i), spec))
    return out


def plan_beats(
    total_seconds: float,
    spec: dict[str, Any],
    industry: str = "hollywood",
    *,
    beat_seconds: float | None = None,
    cut_seconds: float | None = None,
    scenes: list[dict[str, Any]] | None = None,
    start_index: int = 1,
) -> list[dict[str, Any]]:
    """Return beat skeletons. `scenes` = [{"scene_id", "seconds", "pacing"?}] keeps beats inside scene boundaries."""
    segments = scenes or [{"scene_id": "scene_01", "seconds": total_seconds}]
    beats: list[dict[str, Any]] = []
    idx = start_index
    for seg in segments:
        pace = float(cut_seconds or PACING.get(str(seg.get("pacing") or industry).lower(), 3.0))
        for dur in segment_durations(float(seg["seconds"]), spec, beat_seconds):
            k = cuts_for(dur, spec, pace)
            names = panel_names(k)
            cols, rows = grid_layout(k)
            cuts = []
            for n, (t0, t1) in enumerate(split_cuts(dur, k), start=1):
                cuts.append({
                    "panel": n,
                    "position": names[n - 1],
                    "start": t0,
                    "end": t1,
                    "time_range": f"{t0:.1f}s-{t1:.1f}s",
                    "word_budget": int((t1 - t0) * WORDS_PER_SECOND),
                    "shot_size": "",
                    "angle": "",
                    "lens_mm": None,
                    "movement": "",
                    "techniques": [],
                    "action": "",
                    "eyeline": "",
                    "micro_expression": "",
                    "audio_mode": "silent_reaction",
                    "speaker_id": "",
                    "speech_text": "",
                    "language": "",
                    "delivery": "",
                    "sfx": "",
                })
            beats.append({
                "beat_id": f"beat_{idx:03d}",
                "scene_id": seg.get("scene_id", "scene_01"),
                "duration": dur,
                "video_tool": spec["id"],
                "storyboard": {"mode": spec.get("storyboard_mode", "grid"), "grid": f"{cols}x{rows}"},
                "environment_id": seg.get("environment_id", ""),
                "time_of_day": seg.get("time_of_day", ""),
                "active_character_ids": [],
                "character_outfits": {},
                "active_prop_ids": [],
                "mood": seg.get("mood", ""),
                "lighting_recipe": seg.get("lighting_recipe", ""),
                "look": list(seg.get("look", [])),
                "dramatic_function": "",
                "hook_candidate": False,
                "cuts": cuts,
            })
            idx += 1
    return beats


def summarize(beats: list[dict[str, Any]], target_seconds: float | None = None) -> dict[str, Any]:
    runtime = sum(b["duration"] for b in beats)
    summary = {
        "beats": len(beats),
        "runtime_seconds": runtime,
        "cuts": sum(len(b["cuts"]) for b in beats),
        "storyboard_sheets": len(beats),
    }
    if target_seconds is not None:
        summary["target_seconds"] = target_seconds
        summary["drift_seconds"] = round(runtime - target_seconds, 2)
    return summary
