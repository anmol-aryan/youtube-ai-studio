"""Render final_long.mp4, captions.srt and final_short_1..3.mp4 with ffmpeg.

Timing follows the real narration: each long-form audio segment (seg_XX.mp3)
is shared across its storyboard scenes in proportion to their narration
length; cut points sit on the 30 fps frame grid so audio and video stay in
sync. Scenes without narration get a short silent hold.
Intermediate files are .mkv with PCM audio; AAC is encoded once at the end.
"""
import argparse
import re
from pathlib import Path

from build_slides import chapter_map
from common import (FPS, VDIR, fmt_ts, load_json, media_duration, parse_range, parse_ts,
                    run, save_json, tool)

WORK = VDIR / "visuals" / "render_work"
SILENT_HOLD = 3.0


def frames(t):
    return int(round(t * FPS))


def stock_for(scene, manifest):
    for a in scene.get("assets", []):
        m = manifest.get(a)
        if m and m.get("type") == "stock_video" and m.get("local_path") and (VDIR / m["local_path"]).exists():
            return VDIR / m["local_path"]
    return None


def render_scene(out, w, h, dur_frames, bg, overlay, audio, a_start, a_end):
    ff = tool("ffmpeg")
    dur = dur_frames / FPS
    cmd = [ff, "-y", "-v", "error"]
    if bg.suffix.lower() == ".png":
        cmd += ["-loop", "1", "-framerate", str(FPS), "-i", str(bg)]
        darken = ""
    else:
        cmd += ["-stream_loop", "-1", "-i", str(bg)]
        darken = ",eq=brightness=-0.10:saturation=0.85"
    cmd += ["-loop", "1", "-framerate", str(FPS), "-i", str(overlay)]
    if audio:
        cmd += ["-i", str(audio)]
        afilter = (f"[2:a]atrim=start={a_start:.4f}:end={a_end:.4f},asetpts=PTS-STARTPTS,"
                   f"aresample=48000,aformat=sample_fmts=s16:channel_layouts=stereo,apad,atrim=0:{dur:.4f}[a]")
    else:
        cmd += ["-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo"]
        afilter = f"[2:a]atrim=0:{dur:.4f},aformat=sample_fmts=s16:channel_layouts=stereo[a]"
    vfilter = (f"[0:v]scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},setsar=1,"
               f"fps={FPS}{darken},format=yuva420p[bg];[bg][1:v]overlay=0:0:format=auto,format=yuv420p[v]")
    cmd += ["-filter_complex", vfilter + ";" + afilter, "-map", "[v]", "-map", "[a]",
            "-frames:v", str(dur_frames), "-c:v", "libx264", "-preset", "veryfast", "-crf", "21",
            "-pix_fmt", "yuv420p", "-r", str(FPS), "-c:a", "pcm_s16le", "-t", f"{dur:.4f}", str(out)]
    run(cmd)


def concat(parts, out, title):
    lst = out.with_suffix(".txt")
    lst.write_text("".join(f"file '{p.resolve()}'\n" for p in parts))
    tmp = out.with_suffix(".concat.mkv")
    run([tool("ffmpeg"), "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(tmp)])
    run([tool("ffmpeg"), "-y", "-v", "error", "-i", str(tmp), "-c:v", "copy",
         "-af", "loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000", "-c:a", "aac", "-b:a", "192k",
         "-metadata", f"title={title}", "-movflags", "+faststart", str(out)])
    tmp.unlink()


def srt_chunks(text, max_chars=84):
    words, chunks, cur = text.split(), [], ""
    for wd in words:
        if cur and len(cur) + 1 + len(wd) > max_chars:
            chunks.append(cur)
            cur = wd
        else:
            cur = (cur + " " + wd).strip()
    if cur:
        chunks.append(cur)
    return chunks


def long_form(manifest, sb, only=None):
    nd = VDIR / "narration"
    seg_ranges = [(name, parse_ts(a), parse_ts(b), title) for name, a, b, title in chapter_map()]
    scenes = sb["long_form"]["scenes"]
    by_seg = {name: [] for name, *_ in seg_ranges}
    for sc in scenes:
        start = parse_range(sc["time_range"])[0]
        seg = next((n for n, a, b, _ in seg_ranges if a <= start < b), seg_ranges[-1][0])
        by_seg[seg].append(sc)

    plan, t_video, srt, chapters = [], 0.0, [], []
    for name, _, _, title in seg_ranges:
        audio = nd / f"{name}.mp3"
        if not audio.exists():
            raise SystemExit(f"Missing {audio.name}. Run tts.py first.")
        seg_dur = media_duration(audio)
        chapters.append({"start": fmt_ts(t_video), "title": title, "provisional": False})  # title from metadata.json
        group = by_seg[name]
        weights = [len(" ".join(s.get("narration") or [])) for s in group]
        total_w = sum(weights) or 1
        cum = 0.0
        cut_prev = 0
        voiced = [i for i, w in enumerate(weights) if w > 0]
        for i, (sc, wgt) in enumerate(zip(group, weights)):
            if wgt == 0:
                n = frames(SILENT_HOLD)
                plan.append((sc, n, None, 0, 0))
                t_video += n / FPS
                continue
            cum += wgt
            cut = frames(seg_dur * cum / total_w) if i != voiced[-1] else frames(seg_dur) + 6
            n = max(cut - cut_prev, 1)
            a0, a1 = cut_prev / FPS, cut / FPS
            plan.append((sc, n, audio, a0, a1))
            text = " ".join(sc.get("narration") or [])
            chunks = srt_chunks(text)
            clen = sum(len(c) for c in chunks) or 1
            t = t_video
            for c in chunks:
                d = (n / FPS) * len(c) / clen
                srt.append((t, t + d, c))
                t += d
            t_video += n / FPS
            cut_prev = cut

    WORK.mkdir(parents=True, exist_ok=True)
    parts = []
    for idx, (sc, n, audio, a0, a1) in enumerate(plan):
        out = WORK / f"long_{idx:02d}_{sc['scene_id']}.mkv"
        parts.append(out)
        if only and sc["scene_id"] not in only:
            continue
        bg = stock_for(sc, manifest) or VDIR / "visuals" / "slides" / "bg_16x9.png"
        print(f"  long {sc['scene_id']} {n / FPS:5.1f}s {'stock' if bg.suffix != '.png' else 'slide'}")
        render_scene(out, 1920, 1080, n, bg, VDIR / "visuals" / "slides" / f"{sc['scene_id']}.png", audio, a0, a1)
    concat(parts, VDIR / "final_long.mp4", "Chariot-1 explainer")
    with open(VDIR / "captions.srt", "w", encoding="utf-8") as f:
        for i, (a, b, c) in enumerate(srt, 1):
            f.write(f"{i}\n{fmt_ts(a, True)} --> {fmt_ts(b, True)}\n{c}\n\n")
    return chapters, t_video


def short(manifest, sb, n):
    nd = VDIR / "narration"
    sh = next(s for s in sb["shorts"] if s["short"] == n)
    parts = []
    for i, sc in enumerate(sh["scenes"], 1):
        audio = nd / f"short{n}_seg_{i:02d}.mp3"
        if audio.exists():
            d = media_duration(audio)
            nfr = frames(d) + 4
            a0, a1 = 0.0, nfr / FPS
        elif (nd / "tts_input" / f"short{n}_seg_{i:02d}.txt").exists():
            raise SystemExit(f"Missing {audio.name}. Run tts.py first.")
        else:
            audio, nfr, a0, a1 = None, frames(SILENT_HOLD), 0, 0
        out = WORK / f"short{n}_{i:02d}.mkv"
        bg = stock_for(sc, manifest) or VDIR / "visuals" / "slides" / "bg_9x16.png"
        print(f"  short{n} {sc['scene_id']} {nfr / FPS:4.1f}s")
        render_scene(out, 1080, 1920, nfr, bg, VDIR / "visuals" / "slides" / f"{sc['scene_id']}.png", audio, a0, a1)
        parts.append(out)
    concat(parts, VDIR / f"final_short_{n}.mp4", sh.get("title", f"Short {n}"))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", choices=["long", "shorts", "all"], default="all")
    args = ap.parse_args()
    manifest = {a["id"]: a for a in load_json(VDIR / "asset_manifest.json")["assets"]}
    sb = load_json(VDIR / "storyboard.json")
    WORK.mkdir(parents=True, exist_ok=True)
    if args.only in ("long", "all"):
        print("Rendering long-form (this can take 20-60 minutes on an older Mac)...")
        chapters, total = long_form(manifest, sb)
        meta = load_json(VDIR / "metadata.json")
        lf = meta["long_form"]
        lf["chapters"] = chapters
        lf["chapters_note"] = "Re-timed from the rendered final_long.mp4 by scripts/phase4/render.py."
        desc = lf["description"]
        block = "Chapters:\n" + "\n".join(f"{c['start']} {c['title']}" for c in chapters) + "\n"
        desc = re.sub(r"Chapters:\n(?:\d+:\d{2} [^\n]*\n)+", block, desc)
        used = [a for a in manifest.values() if a.get("type") == "stock_video" and a.get("status") == "downloaded"]
        authors = sorted({a["author"] for a in used if a.get("author")})
        credit = ("Pixabay (Pixabay Content License): " + ", ".join(authors) + ". Clip links: pinned comment."
                  if authors else "None (original graphics only).")
        desc = re.sub(r"\[STOCK_CREDITS_PLACEHOLDER[^\]]*\]", credit, desc)
        lf["description"] = desc
        links = "\n".join(f"{a['id']}: {a['provider_page_url']}" for a in used if a.get("provider_page_url"))
        if links and "Stock clips (Pixabay):" not in lf.get("pinned_comment_draft", ""):
            lf["pinned_comment_draft"] = lf.get("pinned_comment_draft", "") + "\n\nStock clips (Pixabay):\n" + links
        save_json(VDIR / "metadata.json", meta)
        print(f"final_long.mp4: {fmt_ts(total)}")
    if args.only in ("shorts", "all"):
        for n in (1, 2, 3):
            print(f"Rendering Short {n}...")
            short(manifest, sb, n)
    save_json(VDIR / "visuals" / "render_report.json", {
        f.name: {"duration_s": round(media_duration(f), 2), "size_mb": round(f.stat().st_size / 1e6, 1)}
        for f in sorted(VDIR.glob("final_*.mp4"))})
    print("Done. See visuals/render_report.json")


if __name__ == "__main__":
    main()
