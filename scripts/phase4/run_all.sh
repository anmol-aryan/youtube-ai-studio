#!/bin/bash
# Run Phase 4 end to end: audio -> stock -> slides -> render -> QC.
# Each step skips work that is already done, so you can re-run after a failure.
# It never uploads anything.
set -euo pipefail
cd "$(dirname "$0")/../.."
export PATH="$(pwd)/bin:$PATH"
PY=.venv/bin/python
[ -x "$PY" ] || { echo "Run scripts/phase4/setup_mac.sh first."; exit 1; }
step() { echo; echo "=== $1 ==="; }
step "1/5 Narration audio (edge-tts)";      $PY scripts/phase4/tts.py
step "2/5 Pixabay stock footage";           $PY scripts/phase4/fetch_stock.py
step "3/5 Slides and thumbnail";            $PY scripts/phase4/build_slides.py
step "4/5 Render long video and Shorts";    $PY scripts/phase4/render.py
step "5/5 QC";                              $PY scripts/phase4/qc.py
echo
echo "Next: watch final_long.mp4 and the 3 Shorts, then fill in owner_review.json and run:"
echo "  .venv/bin/python scripts/phase4/qc.py"
