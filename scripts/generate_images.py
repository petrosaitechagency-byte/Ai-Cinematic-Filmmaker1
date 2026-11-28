"""Generate every design sheet (characters, expressions, costumes, props, locations, environments,
storyboards / keyframes) with the image tool of the user's choice.

  # API: Kie.ai or fal.ai (keys from env KIE_API_KEY / FAL_KEY)
  python scripts/generate_images.py --bible bible.json --beats beats.json \
      --image-tool nano-banana-pro --video-tool kling-4.0 --provider kie --resolution 4K

  # Any app without an API (Midjourney, Flow, Higgsfield, ChatGPT, Gemini, Grok, Krea, Dreamina...)
  python scripts/generate_images.py ... --provider manual
  -> prints the queue in order; drop each finished image at the listed path, then rerun: it resumes.

Resumable: an asset is skipped when its file already exists (use --force to redo). After each
image the local path and the remote URL are written back into bible.json / beats.json, so later
sheets reference earlier ones (a costume sheet always inherits the face from the character sheet).

Copyright (c) 2026 Petros AI-Tech Agency. All rights reserved.
"""

from __future__ import annotations

import argparse
import json
import os
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

import _bootstrap  # noqa: F401
from ecp import registry
from ecp.prompts import asset_manifest
from ecp.util import beats_list, load_json, save_json


def _http(url: str, headers: dict[str, str], payload: dict[str, Any] | None = None, timeout: int = 90) -> dict[str, Any]:
    data = json.dumps(payload).encode() if payload is not None else None
    req = urllib.request.Request(url, data=data, method="POST" if payload is not None else "GET",
                                 headers={"Content-Type": "application/json", "Accept": "application/json", **headers})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return json.loads(r.read().decode() or "{}")
    except urllib.error.HTTPError as exc:
        raise RuntimeError(f"HTTP {exc.code} from {url}: {exc.read().decode(errors='replace')[:500]}") from exc


def _download(url: str, dest: Path) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "epic-cinema-pro/2.0"}), timeout=180) as r:
        dest.write_bytes(r.read())


# ------------------------------------------------------------------ providers

class Kie:
    create = "https://api.kie.ai/api/v1/jobs/createTask"
    info = "https://api.kie.ai/api/v1/jobs/recordInfo"

    def __init__(self, spec: dict[str, Any], resolution: str):
        self.key = os.environ.get("KIE_API_KEY", "").strip()
        self.models = spec.get("kie_model") or {}
        self.resolution = resolution
        if not self.models:
            raise SystemExit(f"{spec['name']} has no Kie.ai model id in tools/image_tools.json — use --provider fal/manual "
                             "or add one with --model.")

    def run(self, prompt: str, refs: list[str], ar: str, model_override: str | None) -> str:
        if not self.key:
            raise SystemExit("Set KIE_API_KEY first.")
        model = model_override or (self.models["i2i"] if refs else self.models["t2i"])
        inp: dict[str, Any] = {"prompt": prompt, "aspect_ratio": ar, "resolution": self.resolution}
        if refs:
            inp[self.models.get("ref_field", "input_urls")] = refs
        body = _http(self.create, {"Authorization": f"Bearer {self.key}"}, {"model": model, "input": inp})
        if body.get("code") not in (None, 200):
            raise RuntimeError(f"Kie error: {body}")
        task = (body.get("data") or {}).get("taskId")
        deadline = time.monotonic() + 420
        while time.monotonic() < deadline:
            data = (_http(f"{self.info}?taskId={task}", {"Authorization": f"Bearer {self.key}"}).get("data") or {})
            state = str(data.get("state") or data.get("status") or "").lower()
            if state in ("success", "completed", "succeeded"):
                res = data.get("resultJson") or data.get("result") or {}
                if isinstance(res, str):
                    res = json.loads(res or "{}")
                urls = (res.get("resultUrls") if isinstance(res, dict) else None) or data.get("resultUrls") or []
                if urls:
                    return str(urls[0])
                raise RuntimeError(f"Kie task {task} finished without an image: {data}")
            if state in ("fail", "failed", "error", "cancelled", "canceled"):
                raise RuntimeError(f"Kie task {task} failed: {data.get('failMsg') or data}")
            time.sleep(4)
        raise RuntimeError(f"Kie task {task} timed out")


class Fal:
    def __init__(self, spec: dict[str, Any], resolution: str):
        self.key = os.environ.get("FAL_KEY", "").strip()
        self.models = spec.get("fal_model") or {}
        self.resolution = resolution
        if not self.models:
            raise SystemExit(f"{spec['name']} has no fal.ai model id in tools/image_tools.json — use --model or another provider.")

    def run(self, prompt: str, refs: list[str], ar: str, model_override: str | None) -> str:
        if not self.key:
            raise SystemExit("Set FAL_KEY first.")
        model = model_override or (self.models["i2i"] if refs else self.models["t2i"])
        inp: dict[str, Any] = {"prompt": prompt, "aspect_ratio": ar, "resolution": self.resolution, "num_images": 1}
        if refs:
            inp[self.models.get("ref_field", "image_urls")] = refs
        hdr = {"Authorization": f"Key {self.key}"}
        sub = _http(f"https://queue.fal.run/{model}", hdr, inp)
        status_url, response_url = sub.get("status_url"), sub.get("response_url")
        deadline = time.monotonic() + 420
        while time.monotonic() < deadline:
            st = _http(status_url, hdr)
            if st.get("status") == "COMPLETED":
                res = _http(response_url, hdr)
                imgs = res.get("images") or ([res["image"]] if res.get("image") else [])
                if imgs:
                    return str(imgs[0]["url"])
                raise RuntimeError(f"fal finished without an image: {res}")
            if st.get("status") in ("FAILED", "ERROR"):
                raise RuntimeError(f"fal failed: {st}")
            time.sleep(3)
        raise RuntimeError("fal request timed out")


# ------------------------------------------------------------------ pipeline

def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--bible", required=True)
    ap.add_argument("--beats", required=True)
    ap.add_argument("--image-tool", default="nano-banana-pro")
    ap.add_argument("--video-tool", help="decides grid vs keyframes; defaults to beats.json video_tool")
    ap.add_argument("--provider", default="manual", choices=["kie", "fal", "manual"])
    ap.add_argument("--model", help="override the provider model id")
    ap.add_argument("--resolution", default="4K", help="1K / 2K / 4K (clamped by the model; upscale the rest)")
    ap.add_argument("--aspect-ratio", default="16:9")
    ap.add_argument("--only", nargs="*", help="kinds to run: character expressions costume prop location environment storyboard keyframe")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()

    bible_path, beats_path = Path(a.bible), Path(a.beats)
    bible, doc = load_json(bible_path), load_json(beats_path)
    beats = beats_list(doc)
    ispec = registry.image_tool(a.image_tool)
    vspec = registry.video_tool(a.video_tool or (doc.get("video_tool") if isinstance(doc, dict) else "custom") or "custom")
    jobs = asset_manifest(bible, beats, ispec, vspec, a.aspect_ratio)
    if a.only:
        jobs = [j for j in jobs if j["kind"] in a.only]

    def save() -> None:
        save_json(bible_path, bible)
        if isinstance(doc, dict):
            doc["beats"] = beats
            save_json(beats_path, doc)
        else:
            save_json(beats_path, beats)

    remote: dict[str, str] = {}
    for j in jobs:  # recover URLs from earlier runs
        t, f = j["_target"], j["_field"]
        if t.get(f + "_remote"):
            remote[j["path"]] = t[f + "_remote"]

    provider = None if a.provider == "manual" or a.dry_run else (Kie if a.provider == "kie" else Fal)(ispec, a.resolution)
    done = skipped = 0
    for n, j in enumerate(jobs, 1):
        dest = Path(j["path"])
        if dest.exists() and not a.force:
            j["_target"][j["_field"]] = j["path"]
            skipped += 1
            continue
        refs = []
        for r in j["refs"]:
            url = r if str(r).startswith("http") else remote.get(r)
            if url:
                refs.append(url)
            elif provider:
                print(f"  ! {j['id']}: reference {r} has no URL yet (generate it first or upload it and paste its URL)")
        if a.dry_run or provider is None:
            print(f"\n[{n}/{len(jobs)}] {j['kind'].upper()} -> {dest}  (aspect {j['aspect_ratio']})")
            if j["refs"]:
                print("  attach:", ", ".join(j["refs"]))
            print("  " + j["prompt"][:4000])
            continue
        print(f"[{n}/{len(jobs)}] generating {j['kind']} {j['id']} ...", flush=True)
        url = provider.run(j["prompt"], refs, j["aspect_ratio"], a.model)
        _download(url, dest)
        remote[j["path"]] = url
        j["_target"][j["_field"]] = j["path"]
        j["_target"][j["_field"] + "_remote"] = url
        save()
        done += 1
    if not a.dry_run:
        save()
    print(f"\nDone: {done} generated, {skipped} already on disk, {len(jobs) - done - skipped} waiting."
          + (" Image hosts' URLs expire — keep the files in assets/ as the master copies." if done else ""))


if __name__ == "__main__":
    main()
