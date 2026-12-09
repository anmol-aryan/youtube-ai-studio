"""PreToolUse hook: block real YouTube uploads unless QC passed.

Claude Code passes the pending tool call as JSON on stdin. If the Bash command
runs scripts/youtube_upload.py without --dry-run, this hook requires that the
video's folder contains qc_report.md with a line exactly `QC_RESULT: PASS`.
Exit code 2 blocks the call and shows stderr to Claude.
"""
import json
import shlex
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def block(reason: str) -> None:
    print(f"Upload blocked by upload_gate: {reason}", file=sys.stderr)
    sys.exit(2)


def main() -> None:
    try:
        event = json.load(sys.stdin)
    except json.JSONDecodeError:
        return
    command = (event.get("tool_input") or {}).get("command", "")
    if "youtube_upload.py" not in command:
        return

    try:
        args = shlex.split(command)
    except ValueError:
        block("could not parse the upload command.")

    if "--dry-run" in args:
        return

    if "--file" not in args or args.index("--file") + 1 >= len(args):
        block("no --file argument given.")
    video = Path(args[args.index("--file") + 1])
    if not video.is_absolute():
        video = ROOT / video

    qc = video.parent / "qc_report.md"
    if not qc.is_file():
        block(f"missing {qc.relative_to(ROOT) if qc.is_relative_to(ROOT) else qc}.")
    lines = [l.strip() for l in qc.read_text(encoding="utf-8").splitlines()]
    if "QC_RESULT: PASS" not in lines:
        block("qc_report.md does not contain `QC_RESULT: PASS`.")


if __name__ == "__main__":
    main()
