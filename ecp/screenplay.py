"""Render a structured script.json into industry-correct script formats.

  hollywood  -> .fountain (opens in Final Draft, Highland, WriterSolo, Fade In) + printable .html
  nollywood  -> .md + .html (scene-numbered, cast-in-scene, multilingual lines with English translations)
  bollywood  -> .md + .html (scene numbers, Hinglish/Devanagari dialogue + English, song picturisation, INTERVAL)
  advert     -> .md + .html (two-column AV script with timings, VO, SFX, supers, CTA, mandatories)

Copyright (c) 2026 Petros AI-Tech Agency. All rights reserved.
"""

from __future__ import annotations

import html
from typing import Any

FORMATS = ("hollywood", "nollywood", "bollywood", "advert")


def _heading(scene: dict[str, Any]) -> str:
    ie = (scene.get("int_ext") or "INT").upper().rstrip(".")
    loc = (scene.get("location") or "LOCATION").upper()
    tod = (scene.get("time") or "DAY").upper()
    return f"{ie}. {loc} - {tod}"


def _footer(script: dict[str, Any]) -> str:
    return script.get("copyright") or "© 2026 Petros AI-Tech Agency. All rights reserved."


# ------------------------------------------------------------------ Hollywood / Fountain

def to_fountain(script: dict[str, Any]) -> str:
    out = [f"Title: {script.get('title', 'UNTITLED')}",
           "Credit: Written by",
           f"Author: {script.get('writer', 'Petros AI-Tech Agency')}"]
    if script.get("based_on"):
        out.append(f"Source: {script['based_on']}")
    out += [f"Draft date: {script.get('draft_date', '')}", f"Contact: {_footer(script)}", ""]
    out.append("FADE IN:")
    out.append("")
    for n, sc in enumerate(script.get("scenes", []), start=1):
        num = sc.get("number", n)
        out.append(f"{_heading(sc)} #{num}#")
        out.append("")
        for el in sc.get("elements", []):
            t = el.get("type")
            if t == "action":
                out += [el.get("text", ""), ""]
            elif t == "shot":
                out += [el.get("text", "").upper(), ""]
            elif t == "dialogue":
                name = el.get("character", "").upper()
                if el.get("extension"):
                    name += f" ({el['extension']})"
                out.append(name)
                if el.get("parenthetical"):
                    out.append(f"({el['parenthetical'].strip('()')})")
                text = el.get("text", "")
                if el.get("translation") and el.get("language", "English").lower() != "english":
                    text += f"\n(SUBTITLE: {el['translation']})"
                out += [text, ""]
            elif t == "transition":
                tr = el.get("text", "CUT TO:").upper()
                out += [tr if tr.endswith("TO:") else f"> {tr}", ""]
            elif t == "song":
                out += [f"[[MUSIC: {el.get('title', 'Song')} — {el.get('situation', '')}]]",
                        el.get("picturisation", ""), ""]
            elif t == "interval":
                out += ["> INTERVAL <", ""]
            elif t == "note":
                out += [f"[[{el.get('text', '')}]]", ""]
    scenes = script.get("scenes") or [{}]
    last = (scenes[-1].get("elements") or [{}])[-1]
    if last.get("type") != "transition":
        out += ["> FADE OUT.", ""]
    out += ["> THE END <", ""]
    return "\n".join(out)


# ------------------------------------------------------------------ Nollywood / Bollywood markdown

def _cast_block(script: dict[str, Any]) -> list[str]:
    rows = []
    for c in script.get("cast", []):
        rows.append(f"- **{c.get('name', '').upper()}** — {c.get('description', '')}")
    return rows


def _dialogue_md(el: dict[str, Any], fmt: str) -> list[str]:
    name = el.get("character", "").upper()
    paren = f" *({el['parenthetical'].strip('()')})*" if el.get("parenthetical") else ""
    lang = el.get("language", "")
    lang_tag = f" *[{lang}]*" if lang and lang.lower() != "english" else ""
    lines = [f"**{name}:**{paren}{lang_tag} {el.get('text', '')}"]
    if el.get("script_native"):  # e.g. Devanagari for Bollywood
        lines.append(f"> {el['script_native']}")
    if el.get("translation"):
        lines.append(f"> *English: {el['translation']}*")
    return lines + [""]


def to_markdown(script: dict[str, Any], fmt: str) -> str:
    title = script.get("title", "UNTITLED")
    out = [f"# {title.upper()}", ""]
    meta = [("Format", {"nollywood": "Nollywood feature screenplay", "bollywood": "Hindi feature screenplay (Bollywood)",
                        "hollywood": "Feature screenplay"}.get(fmt, fmt)),
            ("Genre", script.get("genre")), ("Logline", script.get("logline")),
            ("Languages", ", ".join(script.get("languages", []))), ("Written by", script.get("writer")),
            ("Runtime", script.get("runtime")), ("Rating", script.get("rating"))]
    out += [f"**{k}:** {v}  " for k, v in meta if v]
    out.append("")
    if script.get("synopsis"):
        out += ["## Synopsis", "", script["synopsis"], ""]
    if script.get("cast"):
        out += ["## Cast of Characters", ""] + _cast_block(script) + [""]
    out += ["---", ""]
    song_no = 0
    for n, sc in enumerate(script.get("scenes", []), start=1):
        num = sc.get("number", n)
        if fmt == "bollywood":
            out.append(f"### SC. {num} | {_heading(sc).replace(' - ', ' — ')}")
        else:
            out.append(f"### SCENE {num}")
            out.append(f"**{_heading(sc).replace(' - ', ' — ')}**")
        out.append("")
        if sc.get("characters"):
            out += [f"*In scene: {', '.join(x.upper() for x in sc['characters'])}*", ""]
        if fmt == "nollywood":
            for label, key in (("Costume", "costume_notes"), ("Props", "props"), ("Mood", "mood")):
                if sc.get(key):
                    val = "; ".join(sc[key]) if isinstance(sc[key], list) else sc[key]
                    out += [f"*{label}: {val}*", ""]
        for el in sc.get("elements", []):
            t = el.get("type")
            if t == "action":
                out += [el.get("text", ""), ""]
            elif t == "shot":
                out += [f"**{el.get('text', '').upper()}**", ""]
            elif t == "dialogue":
                out += _dialogue_md(el, fmt)
            elif t == "transition":
                out += [f"<p align=\"right\"><b>{el.get('text', 'CUT TO:').upper()}</b></p>", ""]
            elif t == "song":
                song_no += 1
                out += [f"#### ♪ SONG {song_no}: \"{el.get('title', 'Untitled')}\"",
                        f"- **Situation:** {el.get('situation', '')}",
                        f"- **Mood / genre:** {el.get('mood', '')}",
                        f"- **Picturisation:** {el.get('picturisation', '')}",
                        f"- **Locations & costume changes:** {el.get('locations', '')}",
                        f"- **Choreography:** {el.get('choreography', '')}", ""]
                for i, line in enumerate(el.get("lyrics", [])):
                    tr = (el.get("lyrics_translation") or [None] * (i + 1))
                    tr_line = tr[i] if i < len(tr) else None
                    out.append(f"> {line}" + (f"  \n> *({tr_line})*" if tr_line else ""))
                out.append("")
            elif t == "interval":
                out += ["---", "## — INTERVAL —", "---", ""]
            elif t == "note":
                out += [f"> **Note:** {el.get('text', '')}", ""]
    out += ["---", "", "**THE END**", "", f"*{_footer(script)}*", ""]
    return "\n".join(out)


# ------------------------------------------------------------------ Advertisement AV script

def to_advert_md(script: dict[str, Any]) -> str:
    spot = script.get("spot", {})
    out = [f"# {script.get('title', 'UNTITLED SPOT').upper()}", ""]
    meta = [("Client / Brand", spot.get("brand")), ("Product", spot.get("product")),
            ("Length", f":{spot['duration']}" if spot.get("duration") else None), ("Version", spot.get("version")),
            ("Platforms", ", ".join(spot.get("platforms", []))), ("Objective", spot.get("objective")),
            ("Audience", spot.get("audience")), ("Key message", spot.get("key_message")),
            ("Framework", spot.get("framework")), ("Call to action", spot.get("cta")),
            ("Mandatories", "; ".join(spot.get("mandatories", []))), ("Agency", script.get("writer"))]
    out += [f"**{k}:** {v}  " for k, v in meta if v]
    out += ["", "| TIME | VIDEO | AUDIO | SUPER / TEXT |", "|---|---|---|---|"]
    for r in script.get("rows", []):
        cells = [r.get("time", ""), r.get("video", ""), r.get("audio", ""), r.get("super", "")]
        out.append("| " + " | ".join(str(c).replace("|", "/").replace("\n", "<br>") for c in cells) + " |")
    if script.get("cutdowns"):
        out += ["", "## Cut-downs"] + [f"- **:{c['duration']}** — {c.get('notes', '')}" for c in script["cutdowns"]]
    out += ["", f"*{_footer(script)}*", ""]
    return "\n".join(out)


# ------------------------------------------------------------------ HTML (print-ready)

_CSS = """
body{background:#f4f1ea;margin:0;font-family:'Courier Prime','Courier New',Courier,monospace;color:#111}
.page{background:#fff;max-width:8.5in;margin:24px auto;padding:1in 1in 1in 1.5in;box-shadow:0 2px 12px rgba(0,0,0,.12);font-size:12pt;line-height:1.15}
.title{text-align:center;margin:2.5in 0 3in;page-break-after:always}.title h1{font-size:14pt;text-transform:uppercase;letter-spacing:.06em}
.sh{font-weight:bold;text-transform:uppercase;margin:1.4em 0 .6em}.action{margin:1em 0}
.char{margin:1em 0 0 2.2in;text-transform:uppercase}.paren{margin:0 0 0 1.6in}.dlg{margin:0 1.5in 0 1in}
.tr{margin:0 1.5in .4em 1in;font-style:italic;color:#444}.trans{text-align:right;text-transform:uppercase;margin:1em 0}
.song{border-left:3px solid #b8860b;padding:.4em 1em;margin:1em 0;background:#fbf7ec}.interval{text-align:center;font-weight:bold;margin:2em 0}
.meta{font-size:10.5pt;margin-bottom:1em}.foot{text-align:center;font-size:9pt;color:#666;margin-top:3em}
table{border-collapse:collapse;width:100%;font-family:Helvetica,Arial,sans-serif;font-size:10pt}th,td{border:1px solid #999;padding:6px;vertical-align:top}th{background:#222;color:#fff}
.advert{font-family:Helvetica,Arial,sans-serif;padding:.75in;max-width:11in}.advert h1{font-size:18pt}
@media print{body{background:#fff}.page{box-shadow:none;margin:0}}
"""


def to_html(script: dict[str, Any], fmt: str) -> str:
    e = html.escape
    parts = [f"<!DOCTYPE html><html><head><meta charset='utf-8'><title>{e(script.get('title', 'Script'))}</title>"
             f"<style>{_CSS}</style></head><body><div class='page'>"]
    if fmt == "advert":
        spot = script.get("spot", {})
        parts[-1] = parts[-1].replace("<div class='page'>", "<div class='page advert'>")
        parts.append(f"<h1>{e(script.get('title', ''))}</h1><div class='meta'>")
        labels = {"brand": "Client / Brand", "product": "Product", "duration": "Length", "version": "Version",
                  "platforms": "Platforms", "objective": "Objective", "audience": "Audience",
                  "key_message": "Key message", "framework": "Framework", "cta": "CTA", "mandatories": "Mandatories"}
        for k, label in labels.items():
            v = spot.get(k)
            if v:
                v = f":{v}" if k == "duration" else ("; ".join(v) if isinstance(v, list) else str(v))
                parts.append(f"<b>{label}:</b> {e(v)}<br>")
        parts.append("</div><table><tr><th>TIME</th><th>VIDEO</th><th>AUDIO</th><th>SUPER</th></tr>")
        for r in script.get("rows", []):
            parts.append("<tr>" + "".join(f"<td>{e(str(r.get(k, '')))}</td>" for k in ("time", "video", "audio", "super")) + "</tr>")
        parts.append("</table>")
    else:
        parts.append(f"<div class='title'><h1>{e(script.get('title', 'UNTITLED'))}</h1><p>Written by</p>"
                     f"<p>{e(script.get('writer', 'Petros AI-Tech Agency'))}</p></div>")
        song_no = 0
        for n, sc in enumerate(script.get("scenes", []), start=1):
            num = sc.get("number", n)
            prefix = f"SC. {num} | " if fmt == "bollywood" else f"{num}. "
            parts.append(f"<div class='sh'>{e(prefix + _heading(sc))}</div>")
            for el in sc.get("elements", []):
                t = el.get("type")
                if t in ("action", "shot"):
                    parts.append(f"<p class='action'>{e(el.get('text', ''))}</p>")
                elif t == "dialogue":
                    parts.append(f"<div class='char'>{e(el.get('character', ''))}</div>")
                    if el.get("parenthetical"):
                        parts.append(f"<div class='paren'>({e(el['parenthetical'].strip('()'))})</div>")
                    parts.append(f"<div class='dlg'>{e(el.get('text', ''))}</div>")
                    if el.get("script_native"):
                        parts.append(f"<div class='tr'>{e(el['script_native'])}</div>")
                    if el.get("translation"):
                        parts.append(f"<div class='tr'>({e(el['translation'])})</div>")
                elif t == "transition":
                    parts.append(f"<div class='trans'>{e(el.get('text', 'CUT TO:'))}</div>")
                elif t == "song":
                    song_no += 1
                    parts.append(f"<div class='song'><b>♪ SONG {song_no}: {e(el.get('title', ''))}</b><br>"
                                 f"Situation: {e(el.get('situation', ''))}<br>Picturisation: {e(el.get('picturisation', ''))}</div>")
                elif t == "interval":
                    parts.append("<div class='interval'>— INTERVAL —</div>")
    parts.append(f"<div class='foot'>{e(_footer(script))}</div></div></body></html>")
    return "".join(parts)


def render(script: dict[str, Any], fmt: str | None = None) -> dict[str, str]:
    fmt = (fmt or script.get("format") or "hollywood").lower()
    if fmt not in FORMATS:
        raise ValueError(f"format must be one of {FORMATS}")
    if fmt == "advert":
        return {"md": to_advert_md(script), "html": to_html(script, fmt)}
    # every narrative format also exports Fountain so it opens in professional screenwriting apps
    return {"md": to_markdown(script, fmt), "html": to_html(script, fmt), "fountain": to_fountain(script)}
