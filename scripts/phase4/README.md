# Phase 4 from Terminal (macOS, no Claude Desktop needed)

Runs audio, stock, slides, render and QC for one video on your own Mac.
Free tools only. Nothing is uploaded.

```bash
cd ~/youtube-ai-studio
git pull
bash scripts/phase4/setup_mac.sh     # once: Python venv, ffmpeg, font + key checks
bash scripts/phase4/run_all.sh       # resumable: re-run after any failure
```

Steps (each can be run alone with `.venv/bin/python scripts/phase4/<name>.py`):

1. `tts.py` – edge-tts narration (hi-IN-MadhurNeural). `--force` regenerates.
2. `fetch_stock.py` – Pixabay clips + licence records (key read from `.env`, never printed).
3. `build_slides.py` – on-screen text overlays and the thumbnail.
4. `render.py` – `final_long.mp4`, `final_short_{1,2,3}.mp4`, `captions.srt`; re-times chapters and fills stock credits in `metadata.json`.
5. `qc.py` – writes `qc_report.md`, ending in `QC_RESULT: PASS` or `FAIL`.

QC stays FAIL until you watch the video and Shorts, listen to the audio, and fill
in `owner_review.json` in the video folder. Then run `qc.py` again.

Use a different video with `VIDEO_ID=<id> bash scripts/phase4/run_all.sh`.
