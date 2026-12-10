"""Mixed-script text drawing (Devanagari + Latin + other Indic scripts).

Correct Devanagari needs complex shaping. Pillow does it when libraqm is
available; otherwise we shape with uharfbuzz and rasterise with freetype-py.
Set FORCE_HB=1 to test the fallback path.
"""
import os

from PIL import Image, ImageDraw, ImageFont, features

from common import find_font, split_runs

USE_RAQM = features.check("raqm") and not os.environ.get("FORCE_HB")

_pil_fonts = {}
_hb = {}


def _pil_font(path, size):
    key = (path, size)
    if key not in _pil_fonts:
        if path is None:
            _pil_fonts[key] = ImageFont.load_default()
        else:
            kw = {"layout_engine": ImageFont.Layout.RAQM} if USE_RAQM else {}
            _pil_fonts[key] = ImageFont.truetype(path, size, **kw)
    return _pil_fonts[key]


def _hb_objs(path):
    if path not in _hb:
        import freetype
        import uharfbuzz as hb
        blob = hb.Blob.from_file_path(path)
        face = hb.Face(blob, 0)
        font = hb.Font(face)
        upem = face.upem
        font.scale = (upem, upem)
        ft = freetype.Face(path, 0)
        _hb[path] = (hb, font, upem, ft)
    return _hb[path]


def _hb_shape(path, text, size):
    hb, font, upem, _ = _hb_objs(path)
    buf = hb.Buffer()
    buf.add_str(text)
    buf.guess_segment_properties()
    hb.shape(font, buf, {"kern": True, "liga": True})
    k = size / upem
    glyphs = []
    x = 0.0
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        glyphs.append((info.codepoint, x + pos.x_offset * k, pos.y_offset * k))
        x += pos.x_advance * k
    return glyphs, x


def run_width(script, text, size):
    path = find_font(script)
    if USE_RAQM or path is None:
        return _pil_font(path, size).getlength(text)
    return _hb_shape(path, text, size)[1]


def text_width(text, size):
    return sum(run_width(s, t, size) for s, t in split_runs(text))


def draw_text(img, x, baseline, text, size, fill):
    """Draw text with its left edge at x and baseline at y. Returns width."""
    draw = ImageDraw.Draw(img)
    pen = x
    for script, chunk in split_runs(text):
        path = find_font(script)
        if USE_RAQM or path is None:
            f = _pil_font(path, size)
            draw.text((pen, baseline), chunk, font=f, fill=fill, anchor="ls")
            pen += f.getlength(chunk)
        else:
            import freetype
            _, _, _, ft = _hb_objs(path)
            ft.set_char_size(int(size * 64))
            glyphs, adv = _hb_shape(path, chunk, size)
            for gid, gx, gy in glyphs:
                ft.load_glyph(gid, freetype.FT_LOAD_DEFAULT)
                ft.glyph.render(freetype.FT_RENDER_MODE_NORMAL)
                bm = ft.glyph.bitmap
                if bm.width == 0 or bm.rows == 0:
                    continue
                mask = Image.frombytes("L", (bm.width, bm.rows), bytes(bm.buffer), "raw", "L", bm.pitch)
                px = int(round(pen + gx + ft.glyph.bitmap_left))
                py = int(round(baseline - gy - ft.glyph.bitmap_top))
                solid = Image.new("RGBA", mask.size, fill if len(fill) == 4 else fill + (255,))
                img.paste(solid, (px, py), mask)
            pen += adv
    return pen - x


def wrap(text, size, max_w):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if cur and text_width(trial, size) > max_w:
            lines.append(cur)
            cur = word
        else:
            cur = trial
    if cur:
        lines.append(cur)
    return lines


def draw_block(img, text, size, box, fill=(255, 255, 255), align="center",
               bg=None, pad=24, line_gap=1.35, max_lines=None):
    """Wrap text inside box=(x0,y0,x1,y1); optional rounded background.
    Shrinks the font until it fits. Returns the used bounding box."""
    x0, y0, x1, y1 = box
    max_w = x1 - x0 - 2 * pad
    while True:
        lines = wrap(text, size, max_w)
        h = int(len(lines) * size * line_gap)
        if (h <= (y1 - y0 - 2 * pad) and (max_lines is None or len(lines) <= max_lines)) or size <= 22:
            break
        size = int(size * 0.92)
    widths = [text_width(l, size) for l in lines]
    block_w = int(max(widths or [0])) + 2 * pad
    block_h = h + 2 * pad
    if align == "center":
        bx0 = x0 + ((x1 - x0) - block_w) // 2
    elif align == "right":
        bx0 = x1 - block_w
    else:
        bx0 = x0
    by0 = y0
    if bg is not None:
        ImageDraw.Draw(img).rounded_rectangle([bx0, by0, bx0 + block_w, by0 + block_h], radius=18, fill=bg)
    y = by0 + pad + int(size * 1.05)
    for line, w in zip(lines, widths):
        lx = bx0 + pad + (block_w - 2 * pad - w) / 2 if align == "center" else bx0 + pad
        draw_text(img, lx, y, line, size, fill)
        y += int(size * line_gap)
    return (bx0, by0, bx0 + block_w, by0 + block_h)
