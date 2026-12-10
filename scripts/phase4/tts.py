"""Generate narration audio with edge-tts (free) and measure it.

Long-form segments use --rate=+5% (decided 2026-12-10 to fit the 9-11 min
window). Shorts use +0%, or +8% if a Short would exceed 58 s.
Writes narration/audio_report.json. Re-run safely: existing files are kept
unless --force is given.
"""
import argparse
import re
import subprocess
import sys
from pathlib import Path

from common import VDIR, media_duration, probe, save_json

VOICE = "hi-IN-MadhurNeural"
LONG_RATE = "+5%"


def edge_tts_bin():
    venv = Path(sys.executable).parent / "edge-tts"
    return str(venv) if venv.exists() else "edge-tts"


def synth(txt, out, rate, force):
    if out.exists() and out.stat().st_size > 0 and not force:
        return
    cmd = [edge_tts_bin(), "--voice", VOICE, f"--rate={rate}", "--pitch=+0Hz",
           "-f", str(txt), "--write-media", str(out)]
    for attempt in range(4):
        res = subprocess.run(cmd, capture_output=True, text=True)
        if res.returncode == 0 and out.exists() and out.stat().st_size > 0:
            return
        print(f"  retry {attempt + 1} for {out.name}: {res.stderr.strip().splitlines()[-1:] }")
    raise SystemExit(f"edge-tts failed for {out.name}. Check your internet connection.")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--force", action="store_true")
    args = ap.parse_args()
    nd = VDIR / "narration"
    inputs = sorted((nd / "tts_input").glob("*.txt"))
    if not inputs:
        raise SystemExit("No narration/tts_input/*.txt found.")
    report = {"voice": VOICE, "provider": "edge-tts", "segments": {}}

    longs = [p for p in inputs if re.match(r"seg_\d+", p.stem)]
    for p in longs:
        out = nd / f"{p.stem}.mp3"
        print(f"TTS {p.stem} (rate {LONG_RATE})")
        synth(p, out, LONG_RATE, args.force)
        report["segments"][p.stem] = {"file": f"narration/{out.name}", "rate": LONG_RATE}

    for n in (1, 2, 3):
        segs = [p for p in inputs if p.stem.startswith(f"short{n}_seg_")]
        rate = "+0%"
        for attempt_rate in ("+0%", "+8%"):
            rate = attempt_rate
            for p in segs:
                synth(p, nd / f"{p.stem}.mp3", rate, args.force or attempt_rate != "+0%")
            total = sum(media_duration(nd / f"{p.stem}.mp3") for p in segs)
            if total <= 58:
                break
            print(f"Short {n} is {total:.1f}s; regenerating at +8%")
        for p in segs:
            report["segments"][p.stem] = {"file": f"narration/{p.stem}.mp3", "rate": rate}

    total_long = 0.0
    for name, info in report["segments"].items():
        f = VDIR / info["file"]
        pr = probe(f)
        a = [s for s in pr["streams"] if s["codec_type"] == "audio"][0]
        info.update(duration_s=round(float(pr["format"]["duration"]), 3),
                    sample_rate=int(a["sample_rate"]), channels=a["channels"],
                    codec=a["codec_name"])
        if name.startswith("seg_"):
            total_long += info["duration_s"]
    report["long_total_s"] = round(total_long, 2)
    for n in (1, 2, 3):
        report[f"short{n}_total_s"] = round(sum(v["duration_s"] for k, v in report["segments"].items()
                                                if k.startswith(f"short{n}_")), 2)
    report["listen_check_required"] = "Owner must listen: see narration/pronunciation.md listen-check list."
    save_json(nd / "audio_report.json", report)
    m, s = divmod(int(total_long), 60)
    print(f"Long-form voice: {m}:{s:02d}. Shorts: "
          + ", ".join(f"{report[f'short{n}_total_s']}s" for n in (1, 2, 3)))


if __name__ == "__main__":
    main()
