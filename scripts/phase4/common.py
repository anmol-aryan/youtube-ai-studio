"""Shared helpers for Phase 4 (audio, stock, slides, render, QC).

Runs on macOS Big Sur (Intel) or Linux. Free tools only. Never prints secrets.
"""
import glob
import json
import os
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
VIDEO_ID = os.environ.get("VIDEO_ID", "20261210-chariot-1-explainer")
VDIR = ROOT / "output" / "videos" / VIDEO_ID

# Brand palette (style_guide.md)
NAVY = (10, 26, 63)
NAVY_2 = (18, 40, 92)
BLUE = (30, 123, 255)
CYAN = (92, 200, 255)
WHITE = (255, 255, 255)
AMBER = (255, 184, 0)
RED = (230, 57, 70)
SLATE = (148, 163, 184)

FPS = 30


def load_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def save_json(path, data):
    tmp = Path(str(path) + ".tmp")
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
        f.write("\n")
    os.replace(tmp, path)


def tool(name):
    """Find ffmpeg/ffprobe: ./bin first (downloaded by setup), then PATH."""
    local = ROOT / "bin" / name
    if local.exists():
        return str(local)
    found = shutil.which(name)
    if not found:
        raise SystemExit(f"{name} not found. Run scripts/phase4/setup_mac.sh first.")
    return found


def run(cmd, quiet=True):
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        tail = "\n".join(res.stderr.strip().splitlines()[-15:])
        raise RuntimeError(f"Command failed ({cmd[0]}):\n{tail}")
    return res


def media_duration(path):
    res = run([tool("ffprobe"), "-v", "error", "-show_entries", "format=duration",
               "-of", "csv=p=0", str(path)])
    return float(res.stdout.strip())


def probe(path):
    res = run([tool("ffprobe"), "-v", "error", "-show_entries",
               "stream=codec_type,codec_name,width,height,r_frame_rate,sample_rate,channels:format=duration,size",
               "-of", "json", str(path)])
    return json.loads(res.stdout)


def parse_ts(ts):
    """'1:05' or '0:05.5' -> seconds."""
    ts = ts.strip()
    parts = ts.split(":")
    sec = 0.0
    for p in parts:
        sec = sec * 60 + float(p)
    return sec


def parse_range(r):
    a, b = r.replace("—", "–").replace("-", "–").split("–")[:2]
    return parse_ts(a), parse_ts(b)


def fmt_ts(sec, srt=False):
    if srt:
        ms = int(round(sec * 1000))
        h, ms = divmod(ms, 3600000)
        m, ms = divmod(ms, 60000)
        s, ms = divmod(ms, 1000)
        return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"
    s = int(sec)
    return f"{s // 60}:{s % 60:02d}"


# ---------------------------------------------------------------- fonts

SCRIPT_RANGES = [
    ("deva", 0x0900, 0x097F), ("beng", 0x0980, 0x09FF), ("guru", 0x0A00, 0x0A7F),
    ("gujr", 0x0A80, 0x0AFF), ("orya", 0x0B00, 0x0B7F), ("taml", 0x0B80, 0x0BFF),
    ("telu", 0x0C00, 0x0C7F), ("knda", 0x0C80, 0x0CFF), ("mlym", 0x0D00, 0x0D7F),
    ("arab", 0x0600, 0x06FF), ("deva", 0xA8E0, 0xA8FF), ("deva", 0x1CD0, 0x1CFF),
]

FONT_DIRS = [ROOT / "assets" / "fonts", Path("/System/Library/Fonts"),
             Path("/System/Library/Fonts/Supplemental"), Path("/Library/Fonts"),
             Path.home() / "Library" / "Fonts", Path("/usr/share/fonts")]

FONT_PATTERNS = {
    "deva": ["NotoSansDevanagari*", "Kohinoor.ttc", "KohinoorDevanagari*", "Devanagari Sangam MN*", "DevanagariMT*", "Lohit-Devanagari*", "FreeSansBold.ttf", "FreeSans.ttf"],
    "beng": ["NotoSansBengali*", "KohinoorBangla*", "Bangla Sangam MN*", "Bangla MN*", "FreeSansBold.ttf", "FreeSans.ttf"],
    "guru": ["NotoSansGurmukhi*", "Gurmukhi Sangam MN*", "Gurmukhi MN*", "FreeSansBold.ttf", "FreeSans.ttf"],
    "gujr": ["NotoSansGujarati*", "KohinoorGujarati*", "Gujarati Sangam MN*", "GujaratiMT*", "FreeSansBold.ttf", "FreeSans.ttf"],
    "orya": ["NotoSansOriya*", "Oriya Sangam MN*", "Oriya MN*", "FreeSansBold.ttf", "FreeSans.ttf"],
    "taml": ["NotoSansTamil*", "Tamil Sangam MN*", "Tamil MN*", "FreeSansBold.ttf", "FreeSans.ttf"],
    "telu": ["NotoSansTelugu*", "KohinoorTelugu*", "Telugu Sangam MN*", "Telugu MN*", "FreeSansBold.ttf", "FreeSans.ttf"],
    "knda": ["NotoSansKannada*", "Kannada Sangam MN*", "Kannada MN*", "FreeSansBold.ttf", "FreeSans.ttf"],
    "mlym": ["NotoSansMalayalam*", "Malayalam Sangam MN*", "Malayalam MN*", "FreeSansBold.ttf", "FreeSans.ttf"],
    "arab": ["NotoNastaliqUrdu*", "NotoSansArabic*", "GeezaPro*", "Geeza Pro*"],
    "latn": ["NotoSans-Bold*", "NotoSans-Regular*", "NotoSans[*", "Helvetica.ttc", "HelveticaNeue.ttc", "Arial Bold.ttf", "Arial.ttf", "DejaVuSans-Bold.ttf", "DejaVuSans.ttf"],
}

SAMPLE_CHAR = {"deva": "क", "beng": "ক", "guru": "ਕ", "gujr": "ક", "orya": "କ", "taml": "க",
               "telu": "క", "knda": "ಕ", "mlym": "ക", "arab": "ک", "latn": "A"}


def covers(path, script):
    """True if the font has a glyph for a sample letter of the script."""
    try:
        import freetype
        face = freetype.Face(path, 0)
        return face.get_char_index(ord(SAMPLE_CHAR.get(script, "A"))) != 0
    except Exception:
        return True  # cannot check; assume OK


_font_cache = {}
MISSING_FONTS = set()


def find_font(script):
    if script in _font_cache:
        return _font_cache[script]
    for pat in FONT_PATTERNS.get(script, []):
        for d in FONT_DIRS:
            if not d.exists():
                continue
            hits = sorted(glob.glob(str(d / "**" / pat), recursive=True))
            hits = [h for h in hits if h.lower().endswith((".ttf", ".otf", ".ttc"))]
            # Prefer bold weights when several match.
            hits.sort(key=lambda h: (0 if "bold" in h.lower() else 1, len(h)))
            hits = [h for h in hits if covers(h, script)]
            if hits:
                _font_cache[script] = hits[0]
                return hits[0]
    if script != "latn":
        MISSING_FONTS.add(script)
        _font_cache[script] = find_font("latn")
    else:
        _font_cache[script] = None
    return _font_cache[script]


def char_script(ch):
    cp = ord(ch)
    for name, a, b in SCRIPT_RANGES:
        if a <= cp <= b:
            return name
    if ch.isspace() or not ch.isalnum():
        return None  # neutral: joins the current run
    return "latn"


def split_runs(text):
    runs, cur, cur_s = [], "", None
    for ch in text:
        s = char_script(ch)
        if s is None or s == cur_s or cur_s is None:
            if cur_s is None and s is not None:
                cur_s = s
            cur += ch
        else:
            runs.append((cur_s or "latn", cur))
            cur, cur_s = ch, s
    if cur:
        runs.append((cur_s or "latn", cur))
    return runs
