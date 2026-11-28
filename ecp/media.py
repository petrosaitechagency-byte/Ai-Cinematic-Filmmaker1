"""Finishing: brand watermark, title/cast/credit cards, scalable FFmpeg stitching and mastering.

Scales to feature length: each clip is normalised once to an intermediate file, joined with the
concat demuxer (no giant filter graph), then mastered in a single pass (loudness + watermark).

Copyright (c) 2026 Petros AI-Tech Agency. All rights reserved.
"""

from __future__ import annotations

import json
import re
import shutil
import subprocess
from pathlib import Path
from typing import Any, Iterable

from PIL import Image, ImageDraw, ImageFont

SIZES = {
    "480p": (854, 480), "720p": (1280, 720), "1080p": (1920, 1080),
    "1440p": (2560, 1440), "2160p": (3840, 2160), "4k": (3840, 2160),
}
FPS = 24


def target_size(aspect_ratio: str, resolution: str) -> tuple[int, int]:
    w, h = SIZES.get(resolution.lower(), SIZES["1080p"])
    if aspect_ratio == "9:16":
        return (h, w)
    if aspect_ratio == "1:1":
        return (h, h)
    if aspect_ratio == "4:5":
        return (h * 4 // 5 // 2 * 2, h)
    return (w, h)


def ffmpeg_bin() -> str:
    found = shutil.which("ffmpeg")
    if found:
        return found
    try:
        import imageio_ffmpeg  # type: ignore
        return imageio_ffmpeg.get_ffmpeg_exe()
    except Exception as exc:  # pragma: no cover
        raise FileNotFoundError("ffmpeg not found. Install FFmpeg or `pip install imageio-ffmpeg`.") from exc


def _run(cmd: list[str]) -> None:
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        tail = "\n".join((proc.stderr or "").strip().splitlines()[-15:])
        raise RuntimeError(f"ffmpeg failed ({proc.returncode}):\n{tail}")


def probe(path: Path) -> tuple[float, bool]:
    """(duration_seconds, has_audio) via ffprobe when present, else by parsing `ffmpeg -i`."""
    fp = shutil.which("ffprobe")
    if fp:
        out = subprocess.run([fp, "-v", "error", "-show_entries", "format=duration:stream=codec_type",
                              "-of", "json", str(path)], capture_output=True, text=True)
        if out.returncode == 0:
            data = json.loads(out.stdout or "{}")
            dur = float(data.get("format", {}).get("duration") or 0)
            has_a = any(s.get("codec_type") == "audio" for s in data.get("streams", []))
            return dur, has_a
    info = subprocess.run([ffmpeg_bin(), "-hide_banner", "-i", str(path)], capture_output=True, text=True).stderr
    m = re.search(r"Duration:\s*(\d+):(\d+):(\d+(?:\.\d+)?)", info or "")
    dur = int(m.group(1)) * 3600 + int(m.group(2)) * 60 + float(m.group(3)) if m else 0.0
    return dur, bool(re.search(r"Stream #\d+:\d+.*Audio:", info or ""))


# ------------------------------------------------------------------ fonts, watermark, cards

def _font(size: int, bold: bool = False) -> ImageFont.ImageFont:
    names = (["DejaVuSans-Bold.ttf", "LiberationSans-Bold.ttf", "Arial Bold.ttf", "arialbd.ttf", "segoeuib.ttf"] if bold
             else ["DejaVuSans.ttf", "LiberationSans-Regular.ttf", "Arial.ttf", "arial.ttf", "segoeui.ttf"])
    dirs = ["/usr/share/fonts/truetype/dejavu", "/usr/share/fonts/truetype/liberation", "/Library/Fonts",
            "/System/Library/Fonts/Supplemental", "C:/Windows/Fonts"]
    for d in dirs:
        for n in names:
            p = Path(d) / n
            if p.exists():
                try:
                    return ImageFont.truetype(str(p), size=size)
                except OSError:
                    continue
    for n in names:
        try:
            return ImageFont.truetype(n, size=size)
        except OSError:
            continue
    return ImageFont.load_default()


def watermark_png(brand: dict[str, Any], frame_width: int, dest: Path) -> Path:
    """Render the brand watermark (logo image if provided, else text) as a translucent PNG."""
    target_w = max(120, int(frame_width * float(brand.get("watermark_width_ratio", 0.2))))
    opacity = float(brand.get("watermark_opacity", 0.55))
    logo = brand.get("watermark_image")
    if logo and Path(logo).exists():
        img = Image.open(logo).convert("RGBA")
        img = img.resize((target_w, max(1, int(img.height * target_w / img.width))), Image.LANCZOS)
    else:
        text = brand.get("watermark_text") or brand.get("owner", "")
        size = 10
        font = _font(size, bold=True)
        while True:
            bbox = font.getbbox(text)
            if bbox[2] - bbox[0] >= target_w or size > 400:
                break
            size += 2
            font = _font(size, bold=True)
        bbox = font.getbbox(text)
        w, h = bbox[2] - bbox[0] + 8, bbox[3] - bbox[1] + 8
        img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        d = ImageDraw.Draw(img)
        d.text((5 - bbox[0], 5 - bbox[1]), text, font=font, fill=(0, 0, 0, 160))      # soft shadow
        d.text((4 - bbox[0], 4 - bbox[1]), text, font=font, fill=(255, 255, 255, 255))
    alpha = img.getchannel("A").point(lambda a: int(a * opacity))
    img.putalpha(alpha)
    dest.parent.mkdir(parents=True, exist_ok=True)
    img.save(dest)
    return dest


def _position(pos: str, fw: int, fh: int, ww: int, wh: int) -> tuple[int, int]:
    m = int(min(fw, fh) * 0.035)
    x = {"left": m, "center": (fw - ww) // 2}.get(pos.split("-")[-1], fw - ww - m)
    y = m if pos.startswith("top") else fh - wh - m
    return x, y


def stamp_image(src: Path, dst: Path, brand: dict[str, Any]) -> Path:
    base = Image.open(src).convert("RGBA")
    wm = Image.open(watermark_png(brand, base.width, dst.with_suffix(".wm.png"))).convert("RGBA")
    base.alpha_composite(wm, _position(brand.get("watermark_position", "bottom-right"), base.width, base.height, wm.width, wm.height))
    dst.parent.mkdir(parents=True, exist_ok=True)
    out = base.convert("RGB") if dst.suffix.lower() in (".jpg", ".jpeg") else base
    out.save(dst)
    dst.with_suffix(".wm.png").unlink(missing_ok=True)
    return dst


def _wrap(draw: ImageDraw.ImageDraw, text: str, font: Any, max_w: int) -> list[str]:
    words, lines, cur = str(text or "").split(), [], ""
    for w in words:
        test = f"{cur} {w}".strip()
        if draw.textbbox((0, 0), test, font=font)[2] <= max_w or not cur:
            cur = test
        else:
            lines.append(cur)
            cur = w
    return lines + ([cur] if cur else [])


def render_card(dest: Path, w: int, h: int, *, eyebrow: str = "", headline: str = "",
                body: Iterable[str] = (), brand: dict[str, Any] | None = None) -> Path:
    """Dark cinema card with a gold rule (title, cast, produced-by, copyright)."""
    brand = brand or {}
    accent = tuple(brand.get("accent_rgb", (212, 175, 55)))
    img = Image.new("RGB", (w, h), (8, 9, 14))
    d = ImageDraw.Draw(img)
    unit = min(w, h)
    f_eb, f_hd, f_bd = _font(max(14, int(unit * .035)), True), _font(max(24, int(unit * .08)), True), _font(max(14, int(unit * .042)))
    max_w = int(w * .8)
    blocks: list[tuple[str, Any, tuple]] = []
    if eyebrow:
        blocks.append((eyebrow.upper(), f_eb, accent))
    blocks += [(ln, f_hd, (246, 246, 250)) for ln in _wrap(d, headline, f_hd, max_w)]
    blocks.append(("__RULE__", None, accent))
    for raw in body:
        blocks += [(ln, f_bd, (172, 178, 194)) for ln in _wrap(d, raw, f_bd, max_w)]
    gap = int(unit * .02)
    heights = [8 + gap * 2 if t == "__RULE__" else d.textbbox((0, 0), t, font=f)[3] for t, f, _ in blocks]
    y = max(int(h * .08), (h - sum(heights) - gap * len(blocks)) // 2)
    for (t, f, col), bh in zip(blocks, heights):
        if t == "__RULE__":
            rw = int(w * .2)
            d.rectangle([(w - rw) // 2, y + gap + 2, (w + rw) // 2, y + gap + 5], fill=col)
        else:
            tw = d.textbbox((0, 0), t, font=f)[2]
            d.text(((w - tw) // 2, y), t, font=f, fill=col)
        y += bh + gap
    dest.parent.mkdir(parents=True, exist_ok=True)
    img.save(dest)
    return dest


def card_clip(png: Path, out: Path, seconds: float, w: int, h: int) -> Path:
    fo = max(0.2, seconds - 0.6)
    _run([ffmpeg_bin(), "-y", "-loop", "1", "-t", f"{seconds:.2f}", "-i", str(png),
          "-f", "lavfi", "-t", f"{seconds:.2f}", "-i", "anullsrc=r=48000:cl=stereo",
          "-vf", f"scale={w}:{h},setsar=1,fps={FPS},format=yuv420p,fade=t=in:st=0:d=0.6,fade=t=out:st={fo:.2f}:d=0.6",
          "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-c:a", "aac", "-ar", "48000", "-ac", "2",
          "-shortest", str(out)])
    return out


# ------------------------------------------------------------------ clip pipeline

def _vf(w: int, h: int, fit: str) -> str:
    if fit == "pad":
        geo = f"scale={w}:{h}:force_original_aspect_ratio=decrease:flags=lanczos,pad={w}:{h}:(ow-iw)/2:(oh-ih)/2:black"
    else:
        geo = f"scale={w}:{h}:force_original_aspect_ratio=increase:flags=lanczos,crop={w}:{h}"
    return f"{geo},setsar=1,fps={FPS},format=yuv420p"


def normalize(src: Path, out: Path, w: int, h: int, fit: str = "crop", start: float | None = None,
              length: float | None = None) -> Path:
    """Re-encode one clip to the house format (H.264, 24fps, yuv420p, AAC 48k stereo), adding silence if needed."""
    dur, has_audio = probe(src)
    cmd = [ffmpeg_bin(), "-y"]
    if start is not None:
        cmd += ["-ss", f"{start:.2f}"]
    if length is not None:
        cmd += ["-t", f"{length:.2f}"]
    cmd += ["-i", str(src)]
    seg = length or dur or 1.0
    if not has_audio:
        cmd += ["-f", "lavfi", "-t", f"{seg:.3f}", "-i", "anullsrc=r=48000:cl=stereo"]
    cmd += ["-vf", _vf(w, h, fit), "-map", "0:v:0", "-map", "0:a:0" if has_audio else "1:a:0",
            "-af", "aresample=48000,aformat=channel_layouts=stereo",
            "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-c:a", "aac", "-ar", "48000", "-ac", "2",
            "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(out)]
    _run(cmd)
    return out


def concat(files: list[Path], out: Path) -> Path:
    lst = out.with_suffix(".txt")
    lst.write_text("".join(f"file '{p.resolve().as_posix()}'\n" for p in files), encoding="utf-8")
    _run([ffmpeg_bin(), "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(out)])
    return out


def master(src: Path, out: Path, w: int, h: int, brand: dict[str, Any] | None, loudnorm: bool = True) -> Path:
    """Final pass: brand watermark overlay + -14 LUFS streaming loudness."""
    cmd = [ffmpeg_bin(), "-y", "-i", str(src)]
    afilter = "loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000" if loudnorm else "aresample=48000"
    if brand:
        wm = watermark_png(brand, w, out.with_name(out.stem + "__wm.png"))
        wmi = Image.open(wm)
        x, y = _position(brand.get("watermark_position", "bottom-right"), w, h, wmi.width, wmi.height)
        cmd += ["-i", str(wm), "-filter_complex", f"[0:v][1:v]overlay={x}:{y}:format=auto,format=yuv420p[v]",
                "-map", "[v]", "-map", "0:a"]
    else:
        cmd += ["-map", "0:v", "-map", "0:a"]
    cmd += ["-af", afilter, "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-c:a", "aac", "-ar", "48000",
            "-b:a", "192k", "-movflags", "+faststart", str(out)]
    try:
        _run(cmd)
    except RuntimeError:
        if not loudnorm:
            raise
        return master(src, out, w, h, brand, loudnorm=False)  # all-silent audio can trip loudnorm
    finally:
        if brand:
            out.with_name(out.stem + "__wm.png").unlink(missing_ok=True)
    return out


HOOK_FUNCTIONS = {"turn", "reveal", "climax", "confrontation", "escalation", "twist", "chase", "fight", "hook"}


def pick_hook_beats(beats: list[dict[str, Any]], available: list[str]) -> list[str]:
    """Most intense beats, never the final one (no spoiling the ending)."""
    order = [b["beat_id"] for b in beats if b["beat_id"] in available]
    if len(order) <= 1:
        return order
    pool = order[:-1]
    flagged = [b["beat_id"] for b in beats if b["beat_id"] in pool and
               (b.get("hook_candidate") or str(b.get("dramatic_function", "")).lower() in HOOK_FUNCTIONS)]
    if flagged:
        return flagged
    step = max(1, len(pool) // 8)
    return pool[::step]


def stitch(clips_dir: Path, output: Path, *, aspect_ratio: str = "16:9", resolution: str = "1080p", fit: str = "crop",
           bible: dict[str, Any] | None = None, beats: list[dict[str, Any]] | None = None,
           packaging: dict[str, Any] | None = None, brand: dict[str, Any] | None = None,
           work_dir: Path | None = None, keep_work: bool = False) -> dict[str, Any]:
    clips = sorted(clips_dir.glob("beat_*.mp4"))
    if not clips:
        raise FileNotFoundError(f"No beat_*.mp4 clips in {clips_dir}")
    w, h = target_size(aspect_ratio, resolution)
    work = work_dir or output.parent / f".{output.stem}_work"
    work.mkdir(parents=True, exist_ok=True)
    pkg = packaging or {}
    bible = bible or {}
    title = str(bible.get("title") or "UNTITLED").strip()
    segments: list[Path] = []
    report: dict[str, Any] = {"size": f"{w}x{h}", "clips": len(clips), "segments": []}

    norm = []
    for c in clips:
        n = work / f"n_{c.stem}.mp4"
        if not n.exists() or n.stat().st_mtime < c.stat().st_mtime:
            normalize(c, n, w, h, fit)
        norm.append(n)

    if pkg.get("hook_seconds"):
        by_stem = {c.stem: n for c, n in zip(clips, norm)}
        chosen = pick_hook_beats(beats or [{"beat_id": c.stem} for c in clips], list(by_stem))
        seg_len, total = 2.5, float(pkg["hook_seconds"])
        durs = {bid: probe(by_stem[bid])[0] for bid in chosen}
        parts: list[tuple[str, float, float]] = []  # (beat, start, length); max two excerpts per beat
        for frac in (0.35, 0.65):
            for bid in chosen:
                if sum(p[2] for p in parts) + 0.01 >= total:
                    break
                dur = durs[bid]
                ln = min(seg_len, max(0.8, dur - 0.2))
                parts.append((bid, min(max(0.0, dur - ln - 0.1), dur * frac), ln))
        hook_files = [normalize(by_stem[bid], work / f"hook_{i:02d}.mp4", w, h, fit, start=st, length=ln)
                      for i, (bid, st, ln) in enumerate(parts)]
        if hook_files:
            segments.append(concat(hook_files, work / "hook.mp4"))
            report["segments"].append(f"hook ({len(hook_files)} cuts)")

    if pkg.get("title_card"):
        png = render_card(work / "title.png", w, h, eyebrow=pkg.get("title_eyebrow", "PRESENTS"),
                          headline=title.upper(), body=[pkg.get("tagline", "")] if pkg.get("tagline") else [], brand=brand)
        segments.append(card_clip(png, work / "title.mp4", 4.5, w, h))
        report["segments"].append("title card")

    segments.extend(norm)
    report["segments"].append(f"{len(norm)} beats")

    if pkg.get("cast_card"):
        names = [f"{c.get('name', c.get('id'))}" + (f" — {c['role']}" if c.get("role") else "")
                 for c in bible.get("characters", [])]
        for i in range(0, len(names), 6):
            chunk = names[i:i + 6]
            png = render_card(work / f"cast_{i}.png", w, h, eyebrow="STARRING" if i == 0 else "WITH",
                              headline="CAST", body=chunk, brand=brand)
            segments.append(card_clip(png, work / f"cast_{i}.mp4", max(4.0, 1.2 * len(chunk) + 1.5), w, h))
        report["segments"].append("cast cards")

    producer = pkg.get("produced_by") or (brand or {}).get("produced_by")
    if pkg.get("produced_by_card") and producer:
        png = render_card(work / "produced.png", w, h, eyebrow="PRODUCED BY", headline=producer, body=[title], brand=brand)
        segments.append(card_clip(png, work / "produced.mp4", 4.0, w, h))
        report["segments"].append("produced-by card")

    if brand and pkg.get("copyright_card", True):
        png = render_card(work / "copyright.png", w, h, eyebrow=title.upper(), headline=brand.get("owner", ""),
                          body=[brand.get("copyright_line", "")], brand=brand)
        segments.append(card_clip(png, work / "copyright.mp4", 3.0, w, h))
        report["segments"].append("copyright card")

    joined = concat(segments, work / "joined.mp4")
    output.parent.mkdir(parents=True, exist_ok=True)
    master(joined, output, w, h, brand if pkg.get("watermark", True) else None)
    report["output"] = str(output)
    report["duration_seconds"] = round(probe(output)[0], 2)
    if not keep_work:
        shutil.rmtree(work, ignore_errors=True)
    return report
