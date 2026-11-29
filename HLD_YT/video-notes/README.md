# vnotes: video link → visual PDF notes

    ~/Downloads/NOTES/HLD/video-notes/vnotes "VIDEO_LINK"

PDFs are saved in `~/Downloads/NOTES/HLD/` (change with `--out FOLDER`).

| Option | Use |
|---|---|
| `--depth short\|normal\|deep` | length of the notes (default `normal`) |
| `--lang Hinglish` | language of the notes (default English) |
| `--model opus` | pick the Claude model |
| `--redo` | rewrite the notes instead of reusing saved ones |

- Works with sites yt-dlp supports, and with local video files. Quote links.
- Needs Claude Code logged in (uses your plan) and Google Chrome.
- Videos without captions are transcribed locally with Whisper (`--whisper small`).
- `./hld` deletes downloaded videos and screenshots after a successful run (`--keep-videos` to keep).
- To remove the tool, delete this folder. The PDFs are outside it.
- If YouTube downloads stop working: `.venv/bin/pip install -U "yt-dlp[default]"`

## HLD course

Add the new video link (and status) to `lectures.py`, then run `./hld`.
It builds only missing PDFs (3 in parallel): short revision notes in `NOTES/HLD/`,
full notes in `NOTES/HLD/Detailed/`, and refreshes the syllabus.
`./hld --only 4 --redo` rebuilds one; `./hld --syllabus` refreshes just the syllabus.
