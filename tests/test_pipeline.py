"""Epic Cinema Pro test suite. Run: python -m pytest -q
Copyright (c) 2026 Petros AI-Tech Agency. All rights reserved."""

from __future__ import annotations

import copy
import importlib
import json
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

from ecp import registry  # noqa: E402
from ecp.beats import plan_beats, valid_durations  # noqa: E402
from ecp.prompts import asset_manifest, video_prompt  # noqa: E402
from ecp.screenplay import render  # noqa: E402
from ecp.util import parse_runtime  # noqa: E402
from ecp.validate import validate  # noqa: E402

EX = ROOT / "examples" / "nollywood"
BIBLE = json.loads((EX / "bible.json").read_text(encoding="utf-8"))
BEATS = json.loads((EX / "beats.json").read_text(encoding="utf-8"))["beats"]
HAS_FFMPEG = shutil.which("ffmpeg") is not None


# ---------------------------------------------------------------- registry
def test_registries_complete():
    need = {"id", "name", "durations", "sweet_spot_seconds", "max_shots", "max_ref_images", "storyboard_mode",
            "prompt_dialect", "verified", "confidence"}
    for m in registry.video_models():
        assert need <= set(m), m["id"]
        vals = valid_durations(m)
        assert vals and min(vals) >= 1 and m["sweet_spot_seconds"] <= max(vals) + 0.01
    assert {m["id"] for m in registry.image_models()} >= {"nano-banana-pro", "gpt-image-2.6", "midjourney-v8"}
    assert registry.brand()["owner"] == "Petros AI-Tech Agency"


def test_fuzzy_lookup_and_overrides():
    assert registry.video_tool("Kling 4.0")["id"] == "kling-4.0"
    spec = registry.video_tool("custom", {"min": 4, "max": 12, "max_shots": 2})
    assert valid_durations(spec)[0] == 4 and valid_durations(spec)[-1] == 12 and spec["max_shots"] == 2
    with pytest.raises(KeyError):
        registry.video_tool("does-not-exist-9000")


# ---------------------------------------------------------------- beats
@pytest.mark.parametrize("text,seconds", [("90", 90), ("90s", 90), ("1:30", 90), ("5m", 300), ("1h30m", 5400),
                                          ("2 hours", 7200), ("1:00:00", 3600)])
def test_parse_runtime(text, seconds):
    assert parse_runtime(text) == seconds


@pytest.mark.parametrize("tool", [m["id"] for m in registry.video_models()])
@pytest.mark.parametrize("industry", ["nollywood", "hollywood", "bollywood", "advert"])
def test_every_tool_plans_valid_beats(tool, industry):
    spec = registry.video_tool(tool)
    beats = plan_beats(300, spec, industry)
    valid = set(valid_durations(spec))
    for b in beats:
        assert b["duration"] in valid
        assert 1 <= len(b["cuts"]) <= spec["max_shots"]
        assert abs(b["cuts"][-1]["end"] - b["duration"]) < 1e-6
    runtime = sum(b["duration"] for b in beats)
    assert abs(runtime - 300) <= max(valid)  # never more than one beat of drift


def test_veo_locks_8s_with_references():
    beats = plan_beats(60, registry.video_tool("veo-3.1"), "hollywood")
    assert {b["duration"] for b in beats} == {8}


def test_beats_respect_scene_boundaries():
    scenes = [{"scene_id": "a", "seconds": 22}, {"scene_id": "b", "seconds": 9}]
    beats = plan_beats(0, registry.video_tool("seedance-2.0"), "nollywood", scenes=scenes)
    assert [b["scene_id"] for b in beats] == ["a", "a", "a", "b"]  # 22s -> 3 beats at/under the 10s sweet spot
    assert sum(b["duration"] for b in beats if b["scene_id"] == "a") == 22


def test_long_film_scales():
    beats = plan_beats(7200, registry.video_tool("kling-4.0"), "nollywood")
    assert len(beats) == 480 and beats[-1]["beat_id"] == "beat_480"


# ---------------------------------------------------------------- prompts
@pytest.mark.parametrize("tool", [m["id"] for m in registry.video_models()])
def test_video_prompt_every_dialect(tool):
    spec = registry.video_tool(tool)
    out = video_prompt(BEATS[1], BIBLE, spec, "16:9")
    assert out["prompt"]
    assert len(out["references"]) <= spec["max_ref_images"]
    if spec["prompt_dialect"] == "runway":
        assert any("nobody suppose enter" in n for n in out["post_notes"])
    elif spec["prompt_dialect"] != "avatar":
        assert "nobody suppose enter here" in out["prompt"]
        assert "look into the lens" in out["prompt"]


def test_grid_tool_gets_single_storyboard_ref():
    out = video_prompt(BEATS[0], BIBLE, registry.video_tool("grok-imagine-1.5"), "9:16")
    assert len(out["references"]) == 1 and "storyboard" in out["references"][0]["path"]
    assert out["prompt"].startswith("References: @image1")


def test_asset_manifest_orders_dependencies():
    jobs = asset_manifest(BIBLE, copy.deepcopy(BEATS), registry.image_tool("nano-banana-pro"),
                          registry.video_tool("kling-4.0"), "16:9")
    kinds = [j["kind"] for j in jobs]
    assert kinds.index("character") < kinds.index("costume") < kinds.index("keyframe")
    costume = next(j for j in jobs if j["kind"] == "costume")
    assert costume["refs"] == ["assets/characters/adaeze__turnaround.png"]
    grid_jobs = asset_manifest(BIBLE, copy.deepcopy(BEATS), registry.image_tool("gpt-image-2.6"),
                               registry.video_tool("grok-imagine-1.5"), "16:9")
    assert sum(j["kind"] == "storyboard" for j in grid_jobs) == len(BEATS)


def test_image_dialects():
    mj = asset_manifest(BIBLE, [], registry.image_tool("midjourney-v8"), registry.video_tool("kling-4.0"))
    assert mj[0]["prompt"].endswith("--ar 16:9 --raw --v 8")
    sd = asset_manifest(BIBLE, [], registry.image_tool("stable-diffusion-local"), registry.video_tool("kling-4.0"))
    assert sd[0]["prompt"].startswith("masterpiece") and "skin lightening" in sd[0]["negative_prompt"]


# ---------------------------------------------------------------- validator
def test_example_is_clean():
    res = validate(BIBLE, BEATS, registry.video_tool("kling-4.0"), 60)
    assert res["errors"] == [] and res["warnings"] == []


def test_validator_catches_mistakes():
    beats = copy.deepcopy(BEATS)
    beats[0]["duration"] = 31                                   # too long for Kling 4.0
    beats[1]["cuts"][2]["audio_mode"] = "offscreen_vo"          # VO over a visible face
    beats[1]["cuts"][2]["speech_text"] = "Who is there?"
    beats[2]["character_outfits"]["emeka"] = "bisi_house"       # wrong character's costume
    res = validate(BIBLE, beats, registry.video_tool("kling-4.0"))
    joined = " ".join(res["errors"])
    assert "not a valid length" in joined
    assert "wrong person" in joined
    assert "belongs to 'mama_bisi'" in joined
    assert len(validate(BIBLE, BEATS, registry.video_tool("veo-3.1"))["errors"]) >= 4  # 15s/4-cut beats break Veo


# ---------------------------------------------------------------- screenplay
@pytest.mark.parametrize("fmt", ["nollywood", "bollywood", "hollywood", "advert"])
def test_render_examples(fmt):
    script = json.loads((ROOT / "examples" / fmt / "script.json").read_text(encoding="utf-8"))
    out = render(script)
    assert "Petros AI-Tech Agency" in out["html"]
    if fmt == "advert":
        assert out["md"].count("\n| 0:") == len(script["rows"])
    else:
        assert "INT." in out["fountain"] or "EXT." in out["fountain"]
    if fmt == "bollywood":
        assert "INTERVAL" in out["md"] and "♪ SONG 1" in out["md"] and "मीरा" in out["md"]
    if fmt == "nollywood":
        assert "*English: My child" in out["md"] and "*Props:" in out["md"]


# ---------------------------------------------------------------- image generator (mocked API)
def test_generate_images_kie_resume(tmp_path, monkeypatch):
    gi = importlib.import_module("generate_images")
    bible_p, beats_p = tmp_path / "bible.json", tmp_path / "beats.json"
    small = copy.deepcopy(BIBLE)
    small["characters"] = small["characters"][:1]
    small["costumes"] = small["costumes"][:1]
    small["props"], small["locations"], small["environments"] = [], [], []
    bible_p.write_text(json.dumps(small))
    beats_p.write_text(json.dumps({"video_tool": "kling-4.0", "beats": []}))
    calls = []

    def fake_http(url, headers, payload=None, timeout=90):
        calls.append(payload)
        if payload is not None:
            return {"code": 200, "data": {"taskId": f"t{len(calls)}"}}
        return {"code": 200, "data": {"state": "success", "resultJson": json.dumps({"resultUrls": [f"https://cdn/x{len(calls)}.png"]})}}

    monkeypatch.setattr(gi, "_http", fake_http)
    monkeypatch.setattr(gi, "_download", lambda url, dest: (dest.parent.mkdir(parents=True, exist_ok=True), dest.write_bytes(b"png")))
    monkeypatch.setattr(gi.time, "sleep", lambda s: None)
    monkeypatch.setenv("KIE_API_KEY", "test")
    monkeypatch.chdir(tmp_path)
    argv = ["generate_images.py", "--bible", str(bible_p), "--beats", str(beats_p), "--image-tool", "nano-banana-pro",
            "--provider", "kie"]
    monkeypatch.setattr(sys, "argv", argv)
    gi.main()
    saved = json.loads(bible_p.read_text())
    assert saved["characters"][0]["base_sheet_url"] == "assets/characters/adaeze__turnaround.png"
    assert saved["characters"][0]["base_sheet_url_remote"].startswith("https://cdn/")
    posts = [c for c in calls if c is not None]
    costume_post = next(p for p in posts if "Costume continuity" in p["input"]["prompt"])
    assert costume_post["input"]["image_input"] == [saved["characters"][0]["base_sheet_url_remote"]]
    assert costume_post["input"]["resolution"] == "4K"
    n = len(posts)
    gi.main()  # second run resumes: nothing regenerated
    assert len([c for c in calls if c is not None]) == n


# ---------------------------------------------------------------- media
@pytest.mark.skipif(not HAS_FFMPEG, reason="ffmpeg not installed")
def test_stitch_end_to_end(tmp_path):
    from ecp.media import probe, stamp_image, stitch
    clips = tmp_path / "clips"
    clips.mkdir()
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "lavfi", "-i", "testsrc2=s=640x360:r=30:d=2",
                    "-f", "lavfi", "-i", "sine=d=2", "-shortest", str(clips / "beat_001.mp4")], check=True)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "lavfi", "-i", "smptebars=s=360x640:r=25:d=2",
                    str(clips / "beat_002.mp4")], check=True)  # vertical, no audio
    out = tmp_path / "film.mp4"
    rep = stitch(clips, out, aspect_ratio="16:9", resolution="480p", bible=BIBLE,
                 packaging={"hook_seconds": 2, "title_card": True, "cast_card": True, "produced_by_card": True},
                 brand=registry.brand())
    dur, has_audio = probe(out)
    assert has_audio and 4 + 4.5 + 2 + 3 < dur < 30
    assert rep["size"] == "854x480"
    img = tmp_path / "still.png"
    from PIL import Image
    Image.new("RGB", (800, 450), (40, 40, 40)).save(img)
    stamped = stamp_image(img, tmp_path / "branded.png", registry.brand())
    assert Image.open(stamped).getpixel((760, 430)) != (40, 40, 40, 255)  # watermark bottom-right


# ---------------------------------------------------------------- cinematic techniques (v2.1)
from ecp import techniques as T  # noqa: E402


def test_technique_library_complete():
    cats = {c["id"]: c["count"] for c in T.categories()}
    assert sum(cats.values()) == 424 == len(T.all_techniques())
    assert cats["camera-movement"] == 86 and cats["effects"] == 57 and cats["viral-looks"] == 44
    ids = [t["id"] for t in T.all_techniques()]
    assert len(ids) == len(set(ids))
    for t in T.all_techniques():
        assert t["what"] and t["prompt"] and t["scope"] in ("shot", "look", "edit")
    for groups in T.INDUSTRY_PICKS.values():
        for picks in groups.values():
            assert all(T.get(i) for i in picks)


def test_technique_lookup_and_reference_doc():
    assert T.get("Rembrandt Lighting")["id"] == "rembrandt-lighting"
    assert T.get("dolly zoom")["category"] == "camera-movement"
    assert any(t["id"] == "rain" for t in T.search("rain", "atmosphere"))
    doc = (ROOT / "references" / "cinematic_techniques.md").read_text(encoding="utf-8")
    assert doc == T.to_markdown()  # regenerate with: python scripts/list_techniques.py --markdown


def test_techniques_reach_prompts():
    out = video_prompt(BEATS[3], BIBLE, registry.video_tool("kling-4.0"), "16:9")
    assert "handheld camera with natural organic shake" in out["prompt"]
    assert "warm golden-hour sunlight" in out["prompt"]          # beat look
    assert any("Smash Cut" in n for n in out["post_notes"])      # editing -> edit notes
    jobs = asset_manifest(BIBLE, copy.deepcopy(BEATS), registry.image_tool("nano-banana-pro"),
                          registry.video_tool("kling-4.0"), "16:9")
    assert any("Rembrandt lighting" in j["prompt"] for j in jobs if j["kind"] == "keyframe")


def test_validator_technique_rules():
    beats = copy.deepcopy(BEATS)
    beats[0]["cuts"][0]["techniques"] = ["dolly-in", "whip-pan", "not-a-real-technique"]
    beats[1]["cuts"][0]["techniques"] = ["slow-motion"]          # shot has a lip-synced line
    beats[2]["look"] = ["neo-noir", "bogus-look"]
    res = validate(BIBLE, beats, registry.video_tool("kling-4.0"))
    errs, warns = " ".join(res["errors"]), " ".join(res["warnings"])
    assert "not-a-real-technique" in errs and "bogus-look" in errs
    assert "2 camera movements" in warns and "break the sync" in warns
