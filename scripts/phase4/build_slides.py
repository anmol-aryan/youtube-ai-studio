"""Build branded backgrounds, per-scene text overlays and the thumbnail.

This is the simple "slides" version of the storyboard: on-screen text,
source lines and disclosure labels exactly as written in storyboard.json,
over Pixabay footage or a branded background. The bespoke motion graphics
described in asset_manifest.json are NOT built here; scenes that needed them
show their on-screen text (or narration text) instead. QC lists this.
"""
import re

from PIL import Image, ImageDraw, ImageFilter

import textrender as tr
from common import (AMBER, BLUE, CYAN, MISSING_FONTS, NAVY, NAVY_2, SLATE, VDIR, WHITE,
                    load_json, save_json)

OUT = VDIR / "visuals" / "slides"


def gradient(w, h):
    img = Image.new("RGB", (w, h), NAVY)
    px = img.load()
    for y in range(h):
        for x in range(0, w, 4):
            t = (x / w + y / h) / 2
            c = tuple(int(NAVY[i] + (NAVY_2[i] - NAVY[i]) * t) for i in range(3))
            for dx in range(4):
                if x + dx < w:
                    px[x + dx, y] = c
    grid = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(grid)
    for x in range(0, w, 64):
        d.line([(x, 0), (x, h)], fill=BLUE + (18,), width=1)
    for y in range(0, h, 64):
        d.line([(0, y), (w, y)], fill=BLUE + (18,), width=1)
    img = Image.alpha_composite(img.convert("RGBA"), grid)
    glow = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(glow).ellipse([w * 0.45, h * 0.2, w * 1.05, h * 0.9], fill=BLUE + (60,))
    img = Image.alpha_composite(img, glow.filter(ImageFilter.GaussianBlur(min(w, h) // 8)))
    return img.convert("RGB")


def scene_texts(scene):
    texts = [c["text"] if isinstance(c, dict) else str(c) for c in scene.get("on_screen_text") or []]
    # Drop editor notes that are not meant for viewers.
    texts = [re.sub(r"\s*—\s*replace.*$", "", t).strip() for t in texts if t and t.strip()]
    return texts


def overlay_long(scene, chapter, has_stock):
    img = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0))
    box_bg = (6, 14, 36, 200) if has_stock else (6, 14, 36, 140)
    texts = scene_texts(scene)
    used_fallback = False
    if not texts and scene.get("narration"):
        texts = [" ".join(scene["narration"])]
        used_fallback = True
    y = 300 if len(texts) > 1 else 380
    for t in texts:
        size = 54 if used_fallback else 64
        b = tr.draw_block(img, t, size, (160, y, 1760, min(y + 420, 900)), fill=WHITE, bg=box_bg)
        y = b[3] + 24
        if y > 860:
            break
    if chapter:
        tr.draw_block(img, chapter, 30, (60, 50, 1100, 130), fill=CYAN, align="left", bg=(6, 14, 36, 170), pad=14)
    if scene.get("disclosure_label"):
        tr.draw_block(img, scene["disclosure_label"], 28, (1000, 50, 1870, 140), fill=AMBER, align="right",
                      bg=(6, 14, 36, 190), pad=14)
    if scene.get("source_line"):
        tr.draw_block(img, scene["source_line"], 28, (60, 960, 1500, 1050), fill=SLATE, align="left",
                      bg=(6, 14, 36, 190), pad=12)
    return img, used_fallback


def overlay_short(scene, has_stock):
    img = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
    box_bg = (6, 14, 36, 200) if has_stock else (6, 14, 36, 140)
    y = 420
    for t in scene_texts(scene):
        b = tr.draw_block(img, t, 72, (70, y, 1010, min(y + 520, 1100)), fill=WHITE, bg=box_bg)
        y = b[3] + 24
    if scene.get("disclosure_label"):
        tr.draw_block(img, scene["disclosure_label"], 30, (70, 200, 1010, 300), fill=AMBER, bg=(6, 14, 36, 190), pad=12)
    if scene.get("source_line"):
        tr.draw_block(img, scene["source_line"], 30, (70, 1640, 1010, 1760), fill=SLATE, bg=(6, 14, 36, 190), pad=12)
    # Burned-in caption (Shorts only)
    cap = " ".join(scene.get("narration") or [])
    if cap:
        tr.draw_block(img, cap, 52, (60, 1160, 1020, 1620), fill=WHITE, bg=(0, 0, 0, 170), max_lines=5)
    return img


def thumbnail():
    """Concept A ("Token split") from thumbnail_prompt.md, simplified."""
    img = gradient(1280, 720).convert("RGBA")
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    blocks = [("भा", BLUE, WHITE, (600, 230, 790, 500), -4), ("षा", CYAN, NAVY, (812, 250, 1002, 520), 3),
              ("ओं", AMBER, NAVY, (1024, 220, 1214, 490), -2)]
    for txt, fill, tcol, (x0, y0, x1, y1), ang in blocks:
        tile = Image.new("RGBA", (x1 - x0 + 80, y1 - y0 + 80), (0, 0, 0, 0))
        shadow = Image.new("RGBA", tile.size, (0, 0, 0, 0))
        ImageDraw.Draw(shadow).rounded_rectangle([50, 54, 40 + x1 - x0 + 10, 40 + y1 - y0 + 14], 28, fill=NAVY + (140,))
        tile = Image.alpha_composite(tile, shadow.filter(ImageFilter.GaussianBlur(12)))
        ImageDraw.Draw(tile).rounded_rectangle([40, 40, 40 + x1 - x0, 40 + y1 - y0], 28, fill=fill + (255,))
        w = tr.text_width(txt, 150)
        tr.draw_text(tile, 40 + (x1 - x0 - w) / 2, 40 + (y1 - y0) / 2 + 55, txt, 150, tcol)
        tile = tile.rotate(-ang, resample=Image.BICUBIC, expand=False)
        layer.alpha_composite(tile, (x0 - 40, y0 - 40))
    img = Image.alpha_composite(img, layer)
    tr.draw_text(img, 604, 552, "illustration", 18, SLATE)
    tr.draw_text(img, 56, 170, "हिंदी में", 112, WHITE)
    # Line 2 must end before x=570 so it never runs into the blocks.
    k = 1.0
    while True:
        a, b, c = int(100 * k), int(92 * k), int(104 * k)
        width = tr.text_width("ज़्यादा", a) + 14 + tr.text_width("Tokens", b) + tr.text_width("?", c)
        if 56 + width <= 570 or k < 0.5:
            break
        k *= 0.95
    x = 56
    x += tr.draw_text(img, x, 320, "ज़्यादा", a, WHITE) + 14
    x += tr.draw_text(img, x, 320, "Tokens", b, BLUE)
    tr.draw_text(img, x, 320, "?", c, AMBER)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([56, 560, 330, 628], 34, fill=NAVY + (220,), outline=BLUE, width=4)
    w = tr.text_width("Chariot-1", 44)
    tr.draw_text(img, 56 + (274 - w) / 2, 610, "Chariot-1", 44, WHITE)
    out = VDIR / "thumbnail.png"
    img.convert("RGB").save(out, optimize=True)
    img.convert("RGB").resize((320, 180), Image.LANCZOS).save(VDIR / "visuals" / "thumbnail_mobile_check_320x180.png")
    return out


def chapter_map():
    """Script time ranges of the 10 long-form audio segments (tts_plan.md),
    titled with the viewer-facing chapter names from metadata.json."""
    plan = (VDIR / "narration" / "tts_plan.md").read_text(encoding="utf-8")
    rows = re.findall(r"^\|\s*(seg_\d+)\s*\|\s*([\d:]+)\s*[–-]\s*([\d:]+)\s*\|\s*([^|]+?)\s*\|", plan, re.M)
    titles = [c["title"] for c in load_json(VDIR / "metadata.json")["long_form"]["chapters"]]
    if len(titles) == len(rows):
        rows = [(n, a, b, t) for (n, a, b, _), t in zip(rows, titles)]
    return rows


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    gradient(1920, 1080).save(OUT / "bg_16x9.png")
    gradient(1080, 1920).save(OUT / "bg_9x16.png")
    sb = load_json(VDIR / "storyboard.json")
    manifest = {a["id"]: a for a in load_json(VDIR / "asset_manifest.json")["assets"]}

    def has_stock(scene):
        return any(manifest.get(a, {}).get("type") == "stock_video" and manifest[a].get("local_path")
                   for a in scene.get("assets", []))

    from common import parse_range, parse_ts
    chapters = [(parse_ts(a), parse_ts(b), name) for _, a, b, name in chapter_map()]
    fallbacks = []
    for sc in sb["long_form"]["scenes"]:
        start = parse_range(sc["time_range"])[0]
        chap = next((n for a, b, n in chapters if a <= start < b), "")
        img, fb = overlay_long(sc, chap, has_stock(sc))
        img.save(OUT / f"{sc['scene_id']}.png")
        if fb:
            fallbacks.append(sc["scene_id"])
    for short in sb["shorts"]:
        for sc in short["scenes"]:
            overlay_short(sc, has_stock(sc)).save(OUT / f"{sc['scene_id']}.png")
    thumb = thumbnail()
    report = {"overlays": len(list(OUT.glob("*.png"))) - 2, "thumbnail": str(thumb.relative_to(VDIR)),
              "scenes_showing_narration_text": fallbacks, "shaping": "raqm" if tr.USE_RAQM else "uharfbuzz",
              "missing_fonts_for_scripts": sorted(MISSING_FONTS),
              "note": "Simple slides; bespoke motion graphics from asset_manifest.json are not built."}
    save_json(VDIR / "visuals" / "slides_report.json", report)
    print(f"Built {report['overlays']} overlays + thumbnail ({report['shaping']} shaping).")
    if MISSING_FONTS:
        print(f"WARNING: no font found for scripts {sorted(MISSING_FONTS)}; those letters will show as boxes.")


if __name__ == "__main__":
    main()
