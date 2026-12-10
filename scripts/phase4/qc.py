"""Automated QC for the rendered package, plus the owner's sign-off.

Writes qc_report.md ending with exactly one line:
  QC_RESULT: PASS   only if every automated gate passes AND owner_review.json
                    says the owner watched/listened and approved.
  QC_RESULT: FAIL   otherwise.
The upload hook refuses real uploads unless the line says PASS.
"""
import datetime as dt
import json
import re

from PIL import Image

from common import VDIR, load_json, probe, run, save_json, tool

REVIEW = VDIR / "owner_review.json"
REVIEW_TEMPLATE = {
    "watched_final_long": False,
    "watched_all_shorts": False,
    "listened_pronunciation_checklist": False,
    "checked_every_stock_clip_for_logos_faces_screens": False,
    "thumbnail_ok": False,
    "approved": False,
    "approved_by": "",
    "date": "",
    "notes": "",
}


def decode_errors(path):
    res = run([tool("ffmpeg"), "-v", "error", "-i", str(path), "-f", "null", "-"])
    return res.stderr.strip()


def detect(path, kind):
    if kind == "black":
        args = ["-vf", "blackdetect=d=1.0:pix_th=0.05", "-an"]
        pat = r"black_start:([\d.]+) black_end:([\d.]+)"
    else:
        args = ["-af", "silencedetect=n=-45dB:d=2.5", "-vn"]
        pat = r"silence_end: ([\d.]+) \| silence_duration: ([\d.]+)"
    res = run([tool("ffmpeg"), "-v", "info", "-i", str(path)] + args + ["-f", "null", "-"])
    return re.findall(pat, res.stderr)


def main():
    gates, notes = [], []

    def gate(name, ok, detail=""):
        gates.append((name, bool(ok), detail))

    fc = (VDIR / "fact_check.md").read_text(encoding="utf-8").strip().splitlines()
    gate("Fact check passed", fc and fc[-1].strip() == "FACT_CHECK_RESULT: PASS", fc[-1] if fc else "missing")

    expected = {"final_long.mp4": (1920, 1080, 9 * 60, 11.5 * 60)}
    for n in (1, 2, 3):
        expected[f"final_short_{n}.mp4"] = (1080, 1920, 15, 60)
    for name, (w, h, dmin, dmax) in expected.items():
        f = VDIR / name
        if not f.exists():
            gate(f"{name} exists", False, "missing")
            continue
        p = probe(f)
        v = [s for s in p["streams"] if s["codec_type"] == "video"]
        a = [s for s in p["streams"] if s["codec_type"] == "audio"]
        dur = float(p["format"]["duration"])
        gate(f"{name}: H.264 {w}x{h} video + AAC audio",
             v and a and v[0]["width"] == w and v[0]["height"] == h and v[0]["codec_name"] == "h264" and a[0]["codec_name"] == "aac",
             f"{v[0]['width']}x{v[0]['height']} {v[0]['codec_name']}/{a[0]['codec_name'] if a else 'no audio'}" if v else "no video")
        gate(f"{name}: duration {dmin:.0f}-{dmax:.0f}s", dmin <= dur <= dmax, f"{dur:.1f}s")
        err = decode_errors(f)
        gate(f"{name}: decodes without errors", not err, err[:200])
        blacks = detect(f, "black")
        gate(f"{name}: no black segments >1s", not blacks, str(blacks[:5]))
        sil = detect(f, "silence")
        long_sil = [s for s in sil if float(s[1]) > 3.5]
        gate(f"{name}: no silence >3.5s", not long_sil, str(long_sil[:5]))
        if sil and not long_sil:
            notes.append(f"{name}: short pauses detected (2.5-3.5s): {len(sil)}; expected for silent holds")

    manifest = load_json(VDIR / "asset_manifest.json")
    used = [a for a in manifest["assets"] if a.get("type") == "stock_video" and a.get("status") == "downloaded"]
    missing_rec = [a["id"] for a in used if not all(a.get(k) for k in ("provider_page_url", "author", "licence_name", "download_date"))]
    gate("Every downloaded stock clip has URL, author, licence, date", not missing_rec, str(missing_rec))
    unmatched = [a["id"] for a in manifest["assets"] if a.get("status") == "blocked_no_match"]
    if unmatched:
        notes.append(f"Stock clips without a Pixabay match (branded background used instead): {unmatched}")

    meta = load_json(VDIR / "metadata.json")["long_form"]
    title = meta["recommended_title"]
    desc = meta["description"]
    gate("Title <=100 chars", len(title) <= 100, f"{len(title)} chars")
    gate("Description <=5000 chars", len(desc) <= 5000, f"{len(desc)} chars")
    gate("Chapters re-timed from render", all(not c.get("provisional") for c in meta["chapters"]), "")
    gate("Description discloses synthetic voice", re.search(r"(AI|synthetic|TTS|Edge|text-to-speech)", desc, re.I) is not None, "")
    gate("Stock credits placeholder filled", "placeholder" not in desc.lower() and "[stock" not in desc.lower(),
         "fill credits from asset_manifest.json" if "placeholder" in desc.lower() else "")

    gate("captions.srt exists", (VDIR / "captions.srt").exists(), "")
    th = VDIR / "thumbnail.png"
    if th.exists():
        im = Image.open(th)
        gate("Thumbnail 1280x720, <2 MB", im.size == (1280, 720) and th.stat().st_size < 2e6,
             f"{im.size}, {th.stat().st_size / 1e6:.2f} MB")
    else:
        gate("Thumbnail exists", False, "missing")

    slides = VDIR / "visuals" / "slides_report.json"
    if slides.exists():
        sr = load_json(slides)
        gate("Fonts found for every script on screen", not sr.get("missing_fonts_for_scripts"), str(sr.get("missing_fonts_for_scripts")))
        notes.append(sr.get("note", ""))

    if not REVIEW.exists():
        save_json(REVIEW, REVIEW_TEMPLATE)
    review = load_json(REVIEW)
    owner_ok = all(review.get(k) is True for k in REVIEW_TEMPLATE if isinstance(REVIEW_TEMPLATE[k], bool)) and review.get("approved_by")
    gate("Owner watched, listened and approved (owner_review.json)", owner_ok,
         "edit owner_review.json after watching" if not owner_ok else f"{review.get('approved_by')} {review.get('date')}")

    passed = all(ok for _, ok, _ in gates)
    lines = [f"# QC report: {VDIR.name}", "", f"Generated: {dt.datetime.now().isoformat(timespec='seconds')} by scripts/phase4/qc.py", "",
             "| Gate | Result | Detail |", "|---|---|---|"]
    lines += [f"| {n} | {'PASS' if ok else 'FAIL'} | {d.replace('|', '/')} |" for n, ok, d in gates]
    lines += ["", "## Notes"] + [f"- {n}" for n in notes if n] + [""]
    lines.append(f"QC_RESULT: {'PASS' if passed else 'FAIL'}")
    (VDIR / "qc_report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    failed = [n for n, ok, _ in gates if not ok]
    print("QC_RESULT:", "PASS" if passed else "FAIL")
    for n in failed:
        print("  FAIL:", n)


if __name__ == "__main__":
    main()
