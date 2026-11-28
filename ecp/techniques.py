"""Cinematic technique library: 424 techniques in 13 categories (camera movement, framing, angles,
lighting, composition, lenses, colour, time and motion, effects, editing, atmosphere, genre looks,
viral looks), each with a plain-English definition and an AI-ready prompt phrase.

Use in beats.json:
  cut  "techniques": ["dolly-in", "rembrandt-lighting", "85mm-portrait"]   -> applied to that shot
  beat "look":       ["warm-amber", "atmospheric-haze", "neo-noir"]        -> applied to every shot

Category structure and names follow the public Méliès Cinematic Techniques library
(melies.co/cinematic-techniques); all descriptions and prompt phrases are original.
Copyright (c) 2026 Petros AI-Tech Agency. All rights reserved.
"""

from __future__ import annotations

import json
import re
from functools import lru_cache
from typing import Any

from .registry import TOOLS_DIR

# Curated starting points per industry (the DP still chooses per shot).
INDUSTRY_PICKS: dict[str, dict[str, list[str]]] = {
    "nollywood": {
        "confrontations": ["master-shot", "over-the-shoulder-coverage", "push-in", "reaction-shot", "low-angle", "rembrandt-lighting"],
        "revelations": ["slow-zoom-in", "rack-focus", "epiphany", "crash-zoom-in", "dolly-zoom"],
        "status and power": ["low-angle", "central-framing", "symmetry", "hero-cam", "high-angle"],
        "Lagos glamour": ["aerial-pullback", "golden-hour", "anamorphic", "warm-amber", "practical-lighting", "glam"],
        "village and epic": ["establishing-shot", "dust-and-sand", "smoke", "candlelight", "volumetric-light", "crane-down"],
        "spiritual and horror": ["underlighting", "low-key-lighting", "fog", "dutch-angle", "double-exposure", "low-shutter"],
    },
    "hollywood": {
        "suspense": ["dolly-in", "static-locked-off", "low-key-lighting", "negative-space", "telephoto-compression", "cross-cutting"],
        "action": ["tracking-shot", "handheld", "whip-pan", "speed-ramp", "match-on-action", "quick-cuts"],
        "drama": ["medium-close-up", "three-quarter-angle", "soft-light", "motivated-lighting", "shallow-focus", "natural-grade"],
        "spectacle": ["crane-up", "aerial", "blockbuster-gloss", "teal-and-orange", "anamorphic-flare", "volumetric-light"],
        "thriller night": ["neo-noir", "wet-down", "neon-practicals", "rain", "low-angle", "steadicam"],
    },
    "bollywood": {
        "hero and heroine entry": ["hero-cam", "slow-motion", "low-angle", "backlight", "dust-and-sand", "speed-ramp"],
        "songs": ["choreo", "crane-up", "360-degree-orbit", "whip-pan", "hyper-saturation", "dissolve", "montage"],
        "romance": ["85mm-portrait", "golden-hour", "bokeh", "glam", "arc-left", "slow-motion"],
        "family emotion": ["reaction-shot", "push-in", "soft-light", "warm-amber", "two-shot"],
        "festivals and weddings": ["hyper-saturation", "practical-lighting", "group-shot", "aerial", "steadicam", "particles"],
    },
    "advert": {
        "hooks (0-2 s)": ["crash-zoom-in", "eating-zoom", "whip-pan", "smash-cut", "light-flash", "through-object-in"],
        "product hero": ["product", "slider-shot", "lazy-susan", "macro", "rim-light", "clean-frame", "bolt-cam"],
        "UGC and social": ["handheld", "first-person", "selfie-twin", "jump-cut", "naturalistic-ambient", "fourth-wall"],
        "food": ["eating-zoom", "steam", "macro", "speed-ramp", "overhead-top-down", "warm-amber"],
        "luxury": ["glam", "anamorphic", "low-key-lighting", "slow-motion", "symmetry", "rim-light"],
    },
}


@lru_cache(maxsize=None)
def library() -> dict[str, Any]:
    return json.loads((TOOLS_DIR / "techniques.json").read_text(encoding="utf-8"))


def all_techniques() -> list[dict[str, Any]]:
    return list(library()["techniques"])


def categories() -> list[dict[str, Any]]:
    return list(library()["categories"])


@lru_cache(maxsize=None)
def _index() -> dict[str, dict[str, Any]]:
    idx: dict[str, dict[str, Any]] = {}
    for t in library()["techniques"]:
        idx[t["id"]] = t
    for t in library()["techniques"]:  # name aliases, without overriding real ids
        idx.setdefault(_norm(t["name"]), t)
    return idx


def _norm(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", s.lower().replace("'", "").replace("&", "and").replace("é", "e")).strip("-")


def get(ref: str) -> dict[str, Any] | None:
    """Find a technique by id or name ('dolly-in', 'Dolly In', 'Rembrandt Lighting')."""
    return _index().get(ref) or _index().get(_norm(ref))


def search(query: str = "", category: str | None = None) -> list[dict[str, Any]]:
    q = query.lower().strip()
    out = []
    for t in library()["techniques"]:
        if category and t["category"] != category:
            continue
        if q and q not in f"{t['name']} {t['what']} {t['prompt']}".lower():
            continue
        out.append(t)
    return out


def resolve(refs: list[str] | None) -> tuple[list[dict[str, Any]], list[str]]:
    """(found techniques, unknown refs)."""
    found, unknown = [], []
    for r in refs or []:
        t = get(str(r))
        (found.append(t) if t else unknown.append(str(r)))
    return found, unknown


def phrases(refs: list[str] | None, scopes: tuple[str, ...] = ("shot", "look")) -> str:
    """Prompt text for the given technique refs (editing techniques are left to the edit)."""
    found, _ = resolve(refs)
    return "; ".join(t["prompt"] for t in found if t["scope"] in scopes)


def edit_notes(refs: list[str] | None) -> list[str]:
    found, _ = resolve(refs)
    return [f"{t['name']}: {t['what']}" for t in found if t["scope"] == "edit"]


def to_markdown() -> str:
    lib = library()
    lines = [
        "# Cinematic Techniques Library — 424 Techniques",
        "",
        "*Epic Cinema Pro · © 2026 Petros AI-Tech Agency. All rights reserved.*",
        "",
        "The full working vocabulary of the crew's Director of Photography and Editor. Each technique has a "
        "plain-English definition and a **prompt phrase** that AI image and video models understand.",
        "",
        "Category structure and technique names follow the public "
        "[Méliès Cinematic Techniques](https://melies.co/cinematic-techniques) library. All definitions and "
        "prompt phrases here are written independently. Viral looks marked † were interpreted from their names; "
        "check the Méliès page for the exact preset.",
        "",
        "## How to use",
        "",
        "- Per shot, in `beats.json`: `\"techniques\": [\"dolly-in\", \"rembrandt-lighting\", \"85mm-portrait\"]`",
        "- Per beat (every shot): `\"look\": [\"warm-amber\", \"atmospheric-haze\"]`",
        "- `scripts/compile_prompts.py` turns them into prompt text; editing techniques become edit notes.",
        "- `scripts/validate_project.py` flags unknown techniques, more than one camera movement per shot, and "
        "time effects (slow motion, reverse, time-lapse…) on shots with lip-synced dialogue.",
        "- Browse: `python scripts/list_techniques.py --category lighting` · `--search rain` · `--industry nollywood`",
        "",
        "## AI Rules of Thumb",
        "",
        "1. **One camera movement per shot.** Stacked moves melt faces.",
        "2. **Never put slow motion, speed ramps, reverse or time-lapse on a dialogue shot.** Lip-sync breaks. "
        "Put speech on a real-time shot next to it.",
        "3. **Name the cause of a look.** \"Rain backlit by a street lamp\" works; \"cinematic vibe\" doesn't.",
        "4. **Movement plus lens plus light** is the minimum for a cinematic shot.",
        "5. **Editing techniques happen in the edit,** not inside one generation, unless the tool supports "
        "multi-shot (Kling, Seedance, Wan).",
        "",
        "## Industry Starting Points",
        "",
    ]
    for ind, groups in INDUSTRY_PICKS.items():
        lines.append(f"**{ind.title()}**")
        lines.append("")
        for g, ids in groups.items():
            lines.append(f"- *{g}:* " + ", ".join(f"`{i}`" for i in ids))
        lines.append("")
    for c in lib["categories"]:
        rows = [t for t in lib["techniques"] if t["category"] == c["id"]]
        lines += [f"## {c['name']} ({len(rows)})", "", "| Technique | id | What it is | Prompt phrase |", "|---|---|---|---|"]
        for t in rows:
            flag = " †" if t.get("interpreted") else ""
            warn = " ⚠️ no dialogue" if t.get("no_dialogue") else ""
            lines.append(f"| **{t['name']}**{flag} | `{t['id']}` | {t['what']}{warn} | {t['prompt']} |")
        lines.append("")
    return "\n".join(lines)
