# thumbnail_prompt.md — 20261210-chariot-1-explainer (long-form)

- Stage: PRE_PRODUCTION | Author: thumbnail-designer | Date: 2026-12-09
- Inputs: script_long.md v3 (FACT_CHECK PASS), script_shorts.md v3, config/channel.json
- Output target: 1280x720 PNG (16:9), sRGB, under 2 MB. Nothing generated or downloaded yet. This file is a build spec only.
- Brand: deep navy, electric blue and white (config/channel.json). One warm accent (amber) is used only to signal a question or uncertainty. Text is capped at 5 words (config `thumbnail_text_max_words`).
- Hard rules applied to all concepts: no company logos (Chariot, OpenAI, Google, Meta, PIB or MeitY emblem), no real faces, no screenshots (real or fake), no quotes, no token counts or benchmark numbers (the DEMO is not run yet), no "ChatGPT rival" or "beats X" framing, no national flag or emblem that implies government endorsement, and no AI image generation (`ai_generation: false`).

---

## Shared palette and fonts

| Token | Hex | Use |
|---|---|---|
| NAVY | #0A1633 | Background base |
| NAVY_2 | #132A5C | Gradient end, panels |
| BLUE | #1E9BFF | Primary accent, glow, outlines |
| CYAN | #4FD1FF | Secondary token block |
| WHITE | #FFFFFF | Headline text |
| AMBER | #FFB020 | "?" and uncertainty accent only |
| SLATE | #8AA0C8 | Small labels |

Token-block fill cycle (concept A): BLUE #1E9BFF, CYAN #4FD1FF, WHITE #FFFFFF (with navy text), AMBER #FFB020.

Fonts (free, SIL OFL 1.1, from the Noto project: https://github.com/notofonts and https://fonts.google.com/noto). **None are installed on this machine yet** (`fc-list` showed no Noto fonts). Pillow 13.0.0 with libraqm is available, which is needed to shape Devanagari conjuncts and matras correctly.
- `NotoSansDevanagari-Bold.ttf` / `-ExtraBold.ttf` for Hindi
- `NotoSans-Bold.ttf` / `-Black.ttf` for Latin ("Tokens", "Chariot-1")
- Concept B also needs: `NotoSansGujarati-Bold.ttf`, `NotoSansOriya-Bold.ttf`, `NotoSansTelugu-Bold.ttf`
- Suggested local path: `output/videos/20261210-chariot-1-explainer/assets/fonts/` (keep the OFL licence file beside them)

Pillow rules for every concept:
- `ImageFont.truetype(path, size, layout_engine=ImageFont.Layout.RAQM)`; for mixed Hindi + Latin lines, draw each run with its own font and measure with `font.getbbox(text)`. Do not rely on font fallback.
- Pass `features=["-liga"]` only if a Latin ligature looks wrong. Leave Devanagari shaping at defaults.
- Text stroke: `stroke_width` 6–8 px, `stroke_fill` NAVY for white text. This keeps legibility at mobile size.
- Safe zones: keep all text and the focal subject out of x 1080–1280, y 620–720, where YouTube overlays the duration stamp. Keep a 48 px outer margin.
- Mobile check: downscale the final PNG to 320x180 (LANCZOS) and to 168x94. The headline must stay readable at 320x180 and the focal shape must stay recognisable at 168x94.
- Keep editable sources: save the layer spec as `thumbnails/src/<concept>.json` (text, coords, colours, font paths) plus the render script, and keep any stock original untouched in `thumbnails/src/stock/` with its licence page URL and download date.

---

## Concept A — "Token split" (RECOMMENDED)

**Rationale.** The video's hook (0:00–0:35) and its core segment (3:15–5:00) are about Hindi text breaking into more tokens in many AI models, and why that costs money, speed and memory. A Hindi word visibly broken into coloured blocks is the same image viewers see in the first 6 seconds, so the thumbnail promises exactly what the video opens with. The headline is a question, which matches the script's careful framing: "बहुत से models के लिए", and the gap has "कम हुआ, ख़त्म नहीं" in some newer tokenizers. It works without naming any company or showing any number, so it needs no change if the pre-recording Hugging Face re-check changes the scorecard.

**Exact text (5 words total).**
- Headline: `हिंदी में ज़्यादा Tokens?` (4 words)
- Chip: `Chariot-1` (1 word)
- Micro-label (not counted as text, legibility not required): `illustration` at 18 px in SLATE, under the blocks. This matches the script's fallback label "Illustration — not a measurement", because no token count has been measured yet.

**Composition.** One focal subject: the Devanagari word `भाषाओं` split into 3 glowing blocks `भा | षा | ओं`. The split is at grapheme-cluster boundaries for clarity and is not a real tokenizer output, hence the label. The blocks are slightly separated and tilted, sitting right of centre and filling about 55% of the frame height. The headline sits top-left over two lines. The `Chariot-1` chip sits bottom-left. Strong contrast comes from a navy background, white text and bright block fills. No people and no stock photo.

**Background source.** Pure original graphic. No stock needed.

**Image prompt (for a designer or for the Pillow script; no AI generation).** "Dark navy gradient background with a faint electric-blue grid. The Hindi word भाषाओं breaks into three rounded rectangular blocks (blue, cyan, amber), each holding one syllable in bold white or navy Noto Sans Devanagari, with a soft blue glow and small gaps between the blocks as if just snapped apart. Bold white Hindi/English headline top-left, small pill label bottom-left. Flat, cinematic, high contrast, no people, no logos, no numbers."

**Colour use.** NAVY to NAVY_2 diagonal gradient. Blocks use BLUE / CYAN / AMBER, and the AMBER last block pairs with the amber "?". The headline is WHITE with "Tokens?" in BLUE and the "?" in AMBER. The chip has a BLUE outline and WHITE text.

**Pillow build spec (1280x720).**

| # | Layer | Spec |
|---|---|---|
| 1 | Background | Linear gradient NAVY (0,0) → NAVY_2 (1280,720) |
| 2 | Grid | Lines every 64 px, BLUE at alpha 18, 1 px; apply a radial mask so the grid fades towards the edges |
| 3 | Glow | Ellipse centred at (880,380), 620x460, BLUE alpha 90, `GaussianBlur(90)` |
| 4 | Block 1 `भा` | Rounded rect (radius 28) at x 600–790, y 230–500, fill BLUE, rotated −4° about its centre; text `भा` NotoSansDevanagari-ExtraBold 150 px, WHITE, centred |
| 5 | Block 2 `षा` | Rounded rect at x 812–1002, y 250–520, fill CYAN, rotated +3°; text `षा` 150 px, NAVY, centred |
| 6 | Block 3 `ओं` | Rounded rect at x 1024–1214, y 220–490, fill AMBER, rotated −2°; text `ओं` 150 px, NAVY, centred. Keep the bottom edge above y 600 (duration-stamp zone) |
| 7 | Block shadows | For each block, a NAVY copy offset (+10,+14), alpha 140, `GaussianBlur(12)`, drawn under the block |
| 8 | Split marks | Three short WHITE diagonal "snap" strokes (4 px) in the gaps between blocks, y about 360 |
| 9 | Micro-label | `illustration` NotoSans-Bold 18 px, SLATE, left-aligned at (604, 532) |
| 10 | Headline line 1 | `हिंदी में` NotoSansDevanagari-ExtraBold 112 px, WHITE, stroke 8 NAVY, top-left anchor at (56, 70) |
| 11 | Headline line 2 | `ज़्यादा` NotoSansDevanagari-ExtraBold 104 px WHITE at (56, 210), then `Tokens` NotoSans-Black 96 px BLUE immediately right (x from bbox + 18 px gap, baseline aligned), then `?` NotoSans-Black 110 px AMBER. If line 2 exceeds x 580, reduce both to 92 px |
| 12 | Chip | Rounded pill at x 56–330, y 560–628, fill NAVY alpha 220, outline BLUE 4 px; text `Chariot-1` NotoSans-Bold 44 px WHITE, centred |

Check that `ज़्यादा` shapes correctly (nukta + virama + य conjunct) after rendering. If raqm is not used it will break.

---

## Concept B — "4 scripts, एक आवाज़"

**Rationale.** This shows the video's most distinctive idea (5:00–6:35): IndicShift maps letters such as हिंदी "भ", ગુજરાતી "ભ", ଓଡ଼ିଆ "ଭ" and తెలుగు "భ" (different shapes, same sound) to shared "atoms" before tokenising. The script uses exactly these four letters, and the scene beat animates them merging into one atom. It is visually unique among AI thumbnails and makes no performance claim. The weakness is that viewers unfamiliar with tokenizers may not see why it matters, so it has less curiosity pull than A.

**Exact text (4 words).**
- Headline: `4 Scripts, एक आवाज़`

**Composition.** One focal subject: a glowing central circle (the "atom") containing a large `भ`, with the four script letters arranged around it (top-left, top-right, bottom-left, bottom-right), each joined to the centre by a thin electric-blue line with an arrow. The focal group is centred-right. The headline sits on the left in two lines (`4 Scripts,` / `एक आवाज़`). There is no "fewer tokens" or "2.5x" text, because those are company claims that need on-screen attribution and do not fit a thumbnail honestly.

**Background source.** Pure original graphic. Optional subtle texture: Pexels search `dark blue abstract particles` (use only an image with a Pexels licence, kept at ≤15% opacity). Recommended: no stock.

**Image prompt (no AI generation).** "Navy background. Four large glowing letters, भ ભ ଭ భ, in Hindi, Gujarati, Odia and Telugu scripts, placed in a diamond around a bright central circle with a white Devanagari भ inside. Thin electric-blue lines with arrows run from each letter to the centre, suggesting they map to one shared sound. Bold white headline on the left. Clean, cinematic, high contrast, no people, no logos, no numbers."

**Colour use.** NAVY background with a radial glow of BLUE behind the atom. The four outer letters are WHITE inside BLUE-outlined circles. The centre atom has a CYAN fill with the `भ` in NAVY. In the headline, `4 Scripts,` is WHITE and `एक आवाज़` is BLUE. No amber (no question in this concept).

**Pillow build spec (1280x720).**

| # | Layer | Spec |
|---|---|---|
| 1 | Background | Radial gradient: NAVY_2 at centre (860,360) → NAVY at the edges |
| 2 | Glow | Circle at (860,360), r 230, BLUE alpha 110, `GaussianBlur(70)` |
| 3 | Connectors | 4 lines, BLUE 6 px, from each outer circle edge to the atom edge, with 18 px triangle arrowheads at the atom end |
| 4 | Outer circles | r 92, fill NAVY, outline BLUE 5 px, centres at (660,170), (1060,170), (660,550), (1060,550). Keep the bottom-right circle's lowest point (y 642) clear of the timestamp zone: move it to (1040,520) if needed |
| 5 | Outer letters | `भ` NotoSansDevanagari-Bold 120 px; `ભ` NotoSansGujarati-Bold 120 px; `ଭ` NotoSansOriya-Bold 120 px; `భ` NotoSansTelugu-Bold 120 px; WHITE, each centred in its circle (TL, TR, BL, BR in that order) |
| 6 | Script labels | Under each circle: `हिंदी`, `ગુજરાતી`, `ଓଡ଼ିଆ`, `తెలుగు` in their own Noto fonts, 26 px, SLATE. These are decorative and not counted as headline words; drop them if cluttered at 320x180 |
| 7 | Atom | Circle at (860,360), r 120, fill CYAN, outline WHITE 6 px; `भ` NotoSansDevanagari-ExtraBold 170 px, NAVY, centred |
| 8 | Headline line 1 | `4 Scripts,` NotoSans-Black 104 px, WHITE, stroke 6 NAVY, at (56, 200) |
| 9 | Headline line 2 | `एक आवाज़` NotoSansDevanagari-ExtraBold 120 px, BLUE, stroke 6 NAVY, at (56, 330) |
| 10 | Underline | BLUE bar, 8 px tall, x 56–440, y 490 |

Check that the Odia `ଭ` and Telugu `భ` glyphs render (not as tofu boxes) after fonts are installed.

---

## Concept C — "पता है / पता नहीं"

**Rationale.** This matches the scorecard segment (7:15–8:20) and the channel's "credible" tone: the video explicitly separates what is known (launch, sizes, open tokenizer) from what is not (LLM weights, public API, licence, data and compute). It sells honesty rather than hype, which fits the brief. The risks are that it is the least visual of the three, and its "पता नहीं" side depends on the pre-recording live re-check of huggingface.co/chariot-ai and chariot.in/news. If LLM weights or a licence appear before publishing, this concept must be revised or dropped.

**Exact text (5 words).**
- Top: `Chariot-1`
- Left panel: `पता है`
- Right panel: `पता नहीं?`

**Composition.** One focal subject: a two-panel split board. The left panel (BLUE) has a large white check-mark icon and `पता है`. The right panel (NAVY with an AMBER outline) has a large amber `?` icon and `पता नहीं?`. `Chariot-1` sits across the top as a white title bar. Behind the board is an abstract, darkened circuit or server stock photo, heavily blurred, so the board stays the only focal subject. There are no item lists (illegible on mobile, and the items might change after the re-check).

**Background source.** Pexels search `server room blue light` or `circuit board macro dark` (fallback Pixabay: `data center blue`). Rules: no visible brand names or logos, no people, and record the photo URL, photographer, licence page and download date in `thumbnails/src/stock/SOURCE.md`. A pure-graphic fallback (NAVY gradient + grid from concept A) is acceptable and avoids the download.

**Image prompt (no AI generation).** "Blurred dark-blue server-room photo, darkened to 35% brightness. In front, a clean two-panel board: the left panel is electric blue with a big white check mark and the Hindi words पता है; the right panel is deep navy with an amber outline, a big amber question mark and the words पता नहीं?. Bold white 'Chariot-1' title bar above. High contrast, flat UI style, no people, no logos, no numbers."

**Colour use.** Stock photo darkened and tinted (multiply with NAVY at alpha 160, then `GaussianBlur(14)`). Left panel BLUE with WHITE text and icon. Right panel NAVY_2 with an AMBER 6 px outline, an AMBER `?` and WHITE text. The title is WHITE on a NAVY bar.

**Pillow build spec (1280x720).**

| # | Layer | Spec |
|---|---|---|
| 1 | Background | Stock image `ImageOps.fit` to 1280x720 (centre crop), then `GaussianBlur(14)`, then a NAVY overlay at alpha 160. Fallback: concept A layers 1–2 |
| 2 | Title bar | Rounded rect x 300–980, y 40–150, fill NAVY alpha 235, outline BLUE 4 px; `Chariot-1` NotoSans-Black 88 px WHITE, centred |
| 3 | Left panel | Rounded rect (r 32) x 80–620, y 190–590, fill BLUE |
| 4 | Check icon | Polyline (150,330)→(250,430)→(420,250), WHITE 34 px wide, joint curve; recentre within the panel if needed |
| 5 | Left text | `पता है` NotoSansDevanagari-ExtraBold 120 px WHITE, centred at x 350, y 500 |
| 6 | Right panel | Rounded rect x 660–1200, y 190–590, fill NAVY_2, outline AMBER 6 px. The bottom edge at y 590 stays above the duration zone (y 620) |
| 7 | Question icon | `?` NotoSans-Black 230 px AMBER, centred at (930, 330) |
| 8 | Right text | `पता नहीं?` NotoSansDevanagari-ExtraBold 112 px WHITE (with `?` from NotoSans-Black in AMBER), centred at x 930, y 500 |
| 9 | Panel shadows | NAVY offset (+12,+16), alpha 150, `GaussianBlur(16)` under both panels |

---

## Recommendation

**Use Concept A ("Token split").** It has a single, instantly readable focal subject. It mirrors the first frames of the video, so the click promise is kept within 6 seconds. Its question framing matches the script's hedged claim ("बहुत से models", the gap "कम हुआ, ख़त्म नहीं"). It shows no number, no company claim and no availability status, so it stays accurate whatever the pre-recording re-check finds. It is also a pure original graphic, so there is no licence or download dependency. B is the best A/B-test alternative (most distinctive visual). C is the most "credible", but it must be re-validated against the live re-check before use.

## Title pairing note (for seo-specialist; not a requirement)
The thumbnail should not repeat the title. If the title leads with "Chariot-1 ... क्या है", concept A's token question complements it. Avoid any title or thumbnail pairing that says "launched 26 Nov", "ChatGPT rival" or that Chariot beats a named model.

## Build checklist (for whoever renders later)
1. Download the Noto fonts listed above (OFL) into `assets/fonts/` with their licence files.
2. Render at 1280x720, save as `thumbnails/thumb_A.png` (and B/C if A/B testing), and keep `thumbnails/src/` (layer JSON + script).
3. Inspect the Devanagari shaping (ज़्यादा, ओं, नहीं, आवाज़) at 100% zoom.
4. Mobile check at 320x180 and 168x94.
5. Confirm there are no logos, faces, numbers or claims beyond the text listed above.
