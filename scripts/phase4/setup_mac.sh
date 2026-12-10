#!/bin/bash
# Phase 4 setup for macOS (tested target: Big Sur 11, Intel). Free tools only.
# Safe to run more than once. Never prints .env contents.
set -euo pipefail
cd "$(dirname "$0")/../.."
ROOT="$(pwd)"
echo "Project: $ROOT"

# 1. Python 3.9+
PY=""
for c in python3.12 python3.11 python3.10 python3.9 python3; do
  if command -v "$c" >/dev/null 2>&1 && "$c" -c 'import sys; sys.exit(0 if sys.version_info >= (3,9) else 1)' 2>/dev/null; then
    PY="$c"; break
  fi
done
if [ -z "$PY" ]; then
  echo "Python 3.9 or newer is needed. Install the free macOS installer for Python 3.12 from"
  echo "  https://www.python.org/downloads/macos/"
  echo "then run this script again."
  exit 1
fi
echo "Python: $($PY --version)"

# 2. Virtual environment + packages
if [ ! -x .venv/bin/python ]; then "$PY" -m venv .venv; fi
.venv/bin/python -m pip install --quiet --upgrade pip
.venv/bin/python -m pip install --quiet edge-tts pillow requests python-dotenv uharfbuzz freetype-py
echo "Python packages installed."

# 3. ffmpeg + ffprobe (static Intel builds from evermeet.cx if not already installed)
mkdir -p bin
for t in ffmpeg ffprobe; do
  if [ -x "bin/$t" ] || command -v "$t" >/dev/null 2>&1; then
    echo "$t: found"
  else
    echo "Downloading $t (static build, evermeet.cx)..."
    curl -fL --retry 3 -o "/tmp/$t.zip" "https://evermeet.cx/ffmpeg/getrelease/$t/zip"
    unzip -o -q "/tmp/$t.zip" -d bin
    chmod +x "bin/$t"
    xattr -d com.apple.quarantine "bin/$t" 2>/dev/null || true
  fi
done
FF="$( [ -x bin/ffmpeg ] && echo bin/ffmpeg || command -v ffmpeg )"
"$FF" -hide_banner -version | head -1
"$FF" -hide_banner -encoders 2>/dev/null | grep -q libx264 || { echo "This ffmpeg has no libx264 encoder."; exit 1; }

# 4. Checks
.venv/bin/python - <<'PY'
from PIL import features
import sys
sys.path.insert(0, "scripts/phase4")
import common
print("Text shaping:", "Pillow raqm" if features.check("raqm") else "uharfbuzz fallback")
for s in ["deva", "gujr", "orya", "telu", "latn"]:
    print(f"  font for {s}: {common.find_font(s)}")
if common.MISSING_FONTS:
    print("WARNING: missing fonts for", sorted(common.MISSING_FONTS),
          "- download Noto Sans for those scripts from https://fonts.google.com/noto into assets/fonts/")
PY
grep -q '^PIXABAY_API_KEY=.\+' .env && echo "Pixabay key: present (not shown)" || echo "WARNING: PIXABAY_API_KEY missing in .env"
df -h . | tail -1 | awk '{print "Free disk: " $4}'
echo "Setup done."
