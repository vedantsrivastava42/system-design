#!/usr/bin/env python3
"""Condense a lecture's detailed notes into a short revision PDF with a cover."""
import argparse
import hashlib
import html
import json
import re

import vnotes
from vnotes import S, arr, obj, md, ul, clock, stamp, diagram
from lectures import LECTURES, MODULES

SCHEMA = obj(
    tagline=S,
    big_picture=arr(S),
    mindmap=vnotes.DIAGRAM,
    sections=arr(obj(
        heading=S,
        start_seconds={"type": "number"},
        points=arr(S),
        diagrams=arr(vnotes.DIAGRAM),
        frames=arr(obj(id={"type": "integer"}, caption=S)),
        trap=S,
        added=S,
    )),
    numbers=arr(obj(what=S, value=S)),
    interview=arr(obj(question=S, answer=S)),
    recall=arr(obj(question=S, answer=S)),
    last_minute=arr(S),
)

PROMPT = """Below are detailed notes of a lecture. Condense them into a revision \
sheet. The reader has already watched the video and opens this 2-3 months later \
to recall everything in 10-15 minutes.

- Keep every concept; cut the explaining. No paragraphs. Bullets are short \
(about 15 words), cue memory, and keep the one example or analogy that makes \
the idea stick. Never say the same thing twice across sections.
- 4 to 7 sections, merging related ones. Each: 3-6 bullets, at most one diagram \
where it beats words (flow, cycle, tree or table; leave unused fields empty), \
`trap` = the one mistake or correction worth remembering, `added` = one \
essential point that was NOT in the video (taken from the "extra" material in \
the notes), else empty strings. Never mix added material into `points`.
- At most 3 frames in the whole sheet, reusing ids from the notes, only where \
the board drawing itself aids recall.
- tagline: one line saying what the lecture is about. big_picture: 3-5 lines. \
mindmap: a tree diagram of the whole lecture. numbers: figures and formulas to \
memorise. interview: 5 questions with 1-2 line answers. recall: 8 quick \
questions with very short answers. last_minute: at most 8 lines.
- Use Unicode for maths, **bold** for key terms, no other markup. Add no new facts.
- Aim for 5-6 A4 pages in total.

<notes>
{notes}
</notes>
"""


def render(num, module, title, r, frames, duration, meta):
    e = html.escape
    for sec in r["sections"]:  # headings are numbered by the template
        sec["heading"] = re.sub(r"^\d+[.)]\s+", "", sec["heading"])
    chips = "".join(f"<li>{md(s['heading'])}</li>" for s in r["sections"])
    parts = [
        '<div class="cover">'
        f'<div class="series">High Level Design · Revision Notes</div>'
        f'<div class="num">L{num:02}</div><h1>{e(title)}</h1>'
        f'<p class="tag">{md(r["tagline"])}</p>'
        f'<div class="module">Module {module} · {e(MODULES[module])}</div>'
        f'<ol>{chips}</ol>'
        f'<div class="foot"><a href="{e(meta["url"])}">▶ Watch the lecture ({clock(duration)})</a>'
        '<span>Revised: ☐ ☐ ☐</span></div></div>',
        f'<div class="takeaways"><h3>The big picture</h3>{ul(r["big_picture"])}</div>',
        diagram(r["mindmap"]),
    ]
    for n, s in enumerate(r["sections"], 1):
        parts.append(f'<section><div class="head"><h2><span>{n}</span>{md(s["heading"])}'
                     f'{stamp(s["start_seconds"], meta)}</h2>{ul(s["points"])}</div>')
        parts += [diagram(d) for d in s["diagrams"]]
        for f in s["frames"]:
            if 0 <= f["id"] < len(frames):
                t, path = frames[f["id"]]
                parts.append(f'<figure><img src="{path.resolve().as_uri()}"><figcaption>'
                             f'{md(f["caption"])} · {stamp(t, meta)}</figcaption></figure>')
        if s["trap"]:
            parts.append(f'<div class="callout warning"><b>⚠ Trap</b>{md(s["trap"])}</div>')
        if s["added"]:
            parts.append(f'<div class="callout extra"><b>＋ Not in the video</b>{md(s["added"])}</div>')
        parts.append("</section>")

    def table(head, rows):
        return (f'<section><h2>{head}</h2><table class="gloss">' + "".join(
            f"<tr><th>{md(a)}</th><td>{md(b)}</td></tr>" for a, b in rows)
            + "</table></section>")

    parts.append(table("Numbers and formulas", [(x["what"], x["value"]) for x in r["numbers"]]))
    parts.append(table("Interview questions", [(x["question"], x["answer"]) for x in r["interview"]]))
    parts.append('<section><h2>Quick recall</h2><p class="note">Cover the right column.</p>'
                 '<table class="recall">' + "".join(
                     f'<tr><td>{md(x["question"])}</td><td>{md(x["answer"])}</td></tr>'
                     for x in r["recall"]) + "</table></section>")
    parts.append(f'<section class="cheat"><h2>Last-minute sheet</h2>{ul(r["last_minute"])}</section>')
    css = (vnotes.ROOT / "style.css").read_text() + (vnotes.ROOT / "revise.css").read_text()
    return ('<!doctype html><html><head><meta charset="utf-8">'
            '<meta http-equiv="Content-Security-Policy" content="default-src \'none\'; '
            f'img-src file:; style-src \'unsafe-inline\'"><style>{css}</style></head>'
            f'<body>{"".join(parts)}</body></html>')


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("lecture", type=int)
    ap.add_argument("--out", required=True, help="PDF to write")
    ap.add_argument("--redo", action="store_true")
    args = ap.parse_args()
    num, module, title, _, _, link = next(l for l in LECTURES if l[0] == args.lecture)
    vid = link.rstrip("/").split("/")[-1]
    url = f"https://www.youtube.com/watch?v={vid}"
    work = vnotes.ROOT / "work" / hashlib.sha1(url.encode()).hexdigest()[:10]
    detailed = (work / "notes-v2-deep-english-90.json").read_text()
    saved = work / "revision.json"
    if saved.is_file() and not args.redo:
        r = json.loads(saved.read_text())
    else:
        opts = argparse.Namespace(model=None)
        r = vnotes.ask_claude(PROMPT.format(notes=detailed), work, opts, SCHEMA)
        saved.write_text(json.dumps(r, ensure_ascii=False, indent=1))
    if not vnotes.finished(work):  # removed by the clean-up after a build
        vnotes.subprocess.run([vnotes.sys.executable, str(vnotes.ROOT / "vnotes.py"), url,
                               "--fetch-only", "--caption-lang", "hi"], check=True)
    frames, duration = vnotes.extract_frames(vnotes.finished(work), work, 90)
    page = work / "revision.html"
    meta = {"youtube": True, "id": vid, "url": url}
    page.write_text(render(num, module, title, r, frames, duration, meta), encoding="utf-8")
    vnotes.to_pdf(page, vnotes.Path(args.out).resolve())
    print("• Done:", args.out)


if __name__ == "__main__":
    main()
