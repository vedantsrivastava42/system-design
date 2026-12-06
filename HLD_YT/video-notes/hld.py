#!/usr/bin/env python3
"""Build the HLD course: one PDF per lecture with a link, plus the syllabus."""
import argparse
import html
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

import vnotes
from lectures import LECTURES, MODULES

OUT = vnotes.ROOT.parent  # NOTES/HLD: short revision notes
DETAILED = OUT / "Detailed"


def pdf_name(num, title):
    clean = "".join(c for c in title.replace("+", "and") if c.isalnum() or c in " -")
    return f"L{num:02} - {clean}"


def syllabus():
    e = html.escape
    parts = [
        '<header><h1>High Level Design: Course Syllabus</h1><div class="by">'
        f'{len(LECTURES)} lectures · {len(MODULES)} modules · '
        f'{sum(bool(l[5]) for l in LECTURES)} videos available</div></header>',
        '<p class="note">Tick R1, R2, R3 each time you revise a lecture.</p>']
    for number, module in MODULES.items():
        parts.append(f'<div class="module"><h2><span>{number}</span>{e(module)}</h2><table class="syl">'
                     '<tr><th>#</th><th>Lecture and topics</th><th>Status</th>'
                     '<th>Links</th><th>R1</th><th>R2</th><th>R3</th></tr>')
        for num, mod, title, topics, status, link in LECTURES:
            if mod != number:
                continue
            links = [f'<a href="{e(link)}">▶ Video</a>'] if link else ["Later"]
            if num is not None:
                pdf = OUT / f"{pdf_name(num, title)}.pdf"
                full = DETAILED / pdf.name
                if pdf.is_file():
                    links.append(f'<a href="{pdf.as_uri()}">Revision</a>')
                if full.is_file():
                    links.append(f'<a href="{full.as_uri()}">Detailed</a>')
            done = "done" if status == "Done" else "todo"
            parts.append(
                f'<tr><td>{"–" if num is None else f"L{num}"}</td><td><b>{e(title)}</b><div class="topics">{e(topics)}</div></td>'
                f'<td><span class="badge {done}">{e(status)}</span></td>'
                f'<td>{"<br>".join(links)}</td><td>☐</td><td>☐</td><td>☐</td></tr>')
        parts.append("</table></div>")
    css = (vnotes.ROOT / "style.css").read_text() + """
.module { break-inside: avoid; } .syl { font-size: 9pt; } .syl td:first-child { width: 8%; }
.topics { color: #5a6275; } .badge { white-space: nowrap; border-radius: 8px; padding: 1px 7px; }
.done { background: #dff3e6; color: #1d7a44; } .todo { background: #eef0f4; color: #666; }"""
    page = vnotes.ROOT / "work" / "syllabus.html"
    page.write_text(f'<!doctype html><meta charset="utf-8"><style>{css}</style>{"".join(parts)}',
                    encoding="utf-8")
    vnotes.to_pdf(page, OUT / "00 - HLD Syllabus.pdf")
    print("• Syllabus PDF written")


def run(lecture, extra):
    num, _, title, topics, _, link = lecture
    video_id = link.rstrip("/").split("/")[-1]
    cmd = [sys.executable, str(vnotes.ROOT / "vnotes.py"),
           f"https://www.youtube.com/watch?v={video_id}",
           "--depth", "deep", "--max-frames", "90", "--caption-lang", "hi",
           "--name", pdf_name(num, title), "--topics", topics, "--out", str(DETAILED), *extra]
    logfile = vnotes.ROOT / "work" / f"L{num:02}.log"
    with logfile.open("w") as f:
        ok = subprocess.run(cmd, stdout=f, stderr=subprocess.STDOUT).returncode == 0
    print(f"• L{num:02} {'ok' if ok else 'FAILED, see ' + str(logfile)}", flush=True)
    return ok


def revise(lecture, redo):
    num, title = lecture[0], lecture[2]
    cmd = [sys.executable, str(vnotes.ROOT / "revise.py"), str(num),
           "--out", str(OUT / f"{pdf_name(num, title)}.pdf")] + (["--redo"] if redo else [])
    logfile = vnotes.ROOT / "work" / f"L{num:02}-revision.log"
    with logfile.open("w") as f:
        ok = subprocess.run(cmd, stdout=f, stderr=subprocess.STDOUT).returncode == 0
    print(f"• L{num:02} revision {'ok' if ok else 'FAILED, see ' + str(logfile)}", flush=True)
    return ok


def missing(folder, lecture):
    return not (folder / f"{pdf_name(lecture[0], lecture[2])}.pdf").is_file()


def clean():
    """Delete downloaded videos and screenshots; keep the small text caches."""
    for work in (vnotes.ROOT / "work").glob("*/"):
        shutil.rmtree(work / "raw", ignore_errors=True)
        for pattern in ("video.*", "sheet*.jpg", "*.html"):
            for f in work.glob(pattern):
                f.unlink()
    print("• Removed downloaded videos and screenshots")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--jobs", type=int, default=3, help="videos processed at once")
    ap.add_argument("--only", type=int, nargs="+", help="lecture numbers to (re)build")
    ap.add_argument("--redo", action="store_true", help="rewrite from scratch")
    ap.add_argument("--syllabus", action="store_true", help="only rebuild the syllabus")
    ap.add_argument("--keep-videos", action="store_true",
                    help="do not delete downloads afterwards")
    args = ap.parse_args()
    DETAILED.mkdir(parents=True, exist_ok=True)
    (vnotes.ROOT / "work").mkdir(exist_ok=True)

    for l in LECTURES:
        if l[5] and l[0] is None:
            print(f"• Skipping '{l[2]}': give it a lecture number in lectures.py")
    todo = [] if args.syllabus else [
        l for l in LECTURES if l[5] and l[0] is not None and (
            l[0] in args.only if args.only
            else args.redo or missing(DETAILED, l) or missing(OUT, l))]
    print(f"• {len(todo)} lecture(s) to build")
    full = [l for l in todo if args.redo or missing(DETAILED, l)]
    # Download one at a time so YouTube does not throttle us.
    ready = [l for l in full if run(l, ["--fetch-only"])]
    extra = ["--redo"] if args.redo else []

    def build(lecture):
        if lecture in full:
            # New detailed notes make any saved revision stale.
            return lecture in ready and run(lecture, extra) and revise(lecture, True)
        return revise(lecture, False)

    with ThreadPoolExecutor(args.jobs) as pool:
        results = list(pool.map(build, todo))
    syllabus()
    if not all(results):
        # Downloads are kept so that the retry does not fetch them again.
        sys.exit("Some lectures failed. Run ./hld again to retry only those.")
    if not args.keep_videos:
        clean()


if __name__ == "__main__":
    main()
