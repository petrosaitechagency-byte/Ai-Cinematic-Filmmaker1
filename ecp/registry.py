"""Load the tool registries and the brand file.

Copyright (c) 2026 Petros AI-Tech Agency. All rights reserved.
"""

from __future__ import annotations

import json
from functools import lru_cache
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
TOOLS_DIR = ROOT / "tools"


@lru_cache(maxsize=None)
def _load(name: str) -> dict[str, Any]:
    return json.loads((TOOLS_DIR / name).read_text(encoding="utf-8"))


def video_models() -> list[dict[str, Any]]:
    return list(_load("video_tools.json")["models"])


def image_models() -> list[dict[str, Any]]:
    return list(_load("image_tools.json")["models"])


def platforms() -> list[dict[str, Any]]:
    return list(_load("platforms.json")["platforms"])


def _find(models: list[dict[str, Any]], tool_id: str, kind: str) -> dict[str, Any]:
    key = (tool_id or "").strip().lower()
    for m in models:
        if m["id"] == key:
            return dict(m)
    # forgiving match on name fragments ("kling 4", "nano banana pro")
    norm = key.replace(" ", "-").replace("_", "-")
    for m in models:
        if norm and (norm in m["id"] or norm in m["name"].lower().replace(" ", "-")):
            return dict(m)
    ids = ", ".join(m["id"] for m in models)
    raise KeyError(f"Unknown {kind} tool '{tool_id}'. Known: {ids}")


def video_tool(tool_id: str, overrides: dict[str, Any] | None = None) -> dict[str, Any]:
    """Return a video model spec, optionally overriding limits (for 'custom' or newly released tools)."""
    spec = _find(video_models(), tool_id, "video")
    for k, v in (overrides or {}).items():
        if v is None:
            continue
        if k in ("min", "max", "step"):
            durations = {**spec["durations"], k: v}
            if k in ("min", "max"):
                durations.pop("allowed", None)  # explicit range replaces fixed lengths
            spec["durations"] = durations
        else:
            spec[k] = v
    return spec


def image_tool(tool_id: str) -> dict[str, Any]:
    return _find(image_models(), tool_id, "image")


def brand(path: str | Path | None = None) -> dict[str, Any]:
    p = Path(path) if path else ROOT / "brand.json"
    return json.loads(p.read_text(encoding="utf-8"))
