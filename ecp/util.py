"""Small shared helpers. Copyright (c) 2026 Petros AI-Tech Agency. All rights reserved."""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any


def parse_runtime(text: str | float | int) -> float:
    """'90', '90s', '1:30', '5m', '5 min', '1h30m', '2 hours' -> seconds."""
    if isinstance(text, (int, float)):
        return float(text)
    s = str(text).strip().lower()
    if re.fullmatch(r"\d+(\.\d+)?", s):
        return float(s)
    if re.fullmatch(r"\d+:\d{1,2}(:\d{1,2})?", s):
        parts = [int(p) for p in s.split(":")]
        return float(parts[0] * 60 + parts[1] if len(parts) == 2 else parts[0] * 3600 + parts[1] * 60 + parts[2])
    total, found = 0.0, False
    for num, unit in re.findall(r"(\d+(?:\.\d+)?)\s*(h|hr|hrs|hour|hours|m|min|mins|minute|minutes|s|sec|secs|second|seconds)(?![a-z])", s):
        found = True
        mult = 3600 if unit.startswith("h") else 60 if unit.startswith("m") else 1
        total += float(num) * mult
    if not found:
        raise ValueError(f"Can't read runtime '{text}'. Try 90s, 5m, 1h30m or 1:30.")
    return total


def load_json(path: str | Path) -> Any:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def save_json(path: str | Path, data: Any) -> None:
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")


def beats_list(doc: Any) -> list[dict[str, Any]]:
    return list(doc.get("beats", [])) if isinstance(doc, dict) else list(doc or [])
