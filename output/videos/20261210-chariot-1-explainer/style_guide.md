# Visual style guide: 20261210-chariot-1-explainer

Owner: visual-director | Stage: PRE_PRODUCTION | 2026-12-09
Applies to: long-form 16:9 (1920x1080, 30 fps) and Shorts 9:16 (1080x1920, 30 fps). Companion files: `storyboard.json`, `asset_manifest.json`.

## 1. Look in one line
Calm, credible "explainer lab" look. Deep-navy backgrounds, electric-blue diagrams, white type and generous negative space. Stock footage is used only as mood or context, never as evidence. Every number shows where it comes from.

## 2. Colour palette

| Token | Hex | Use |
|---|---|---|
| NAVY-900 (Deep Navy) | `#0A1A3F` | Main background, end cards |
| NAVY-700 | `#12285C` | Panels, cards, gradient end |
| BLUE-500 (Electric Blue) | `#1E7BFF` | Primary accent, active diagram parts, "पता है" ticks, buttons |
| BLUE-300 (Glow) | `#5CC8FF` | Highlights, glows, underline sweeps (max 1 glow element per frame) |
| WHITE | `#FFFFFF` | Headlines, body text |
| MIST | `#C9D6EA` | Secondary text, source lines, script names |
| CLAIM-RED | `#E5484D` | "COMPANY CLAIM" stamp only |
| AMBER | `#FFB020` | Unknowns, caveats, "worst case", "Plan, fact नहीं" |
| Token palette TOK-1..6 | `#1E7BFF` `#5CC8FF` `#8B7CFF` `#2EC4B6` `#FFB020` `#FF6B9A` | Token blocks only, cycled in order |

Rules:
- The brand colours (navy, electric blue, white) cover at least 80% of every graphic frame.
- Red is reserved for company claims, and amber for caveats and unknowns. Neither is used for decoration.
- Keep contrast at 4.5:1 or better for all text. White and MIST on NAVY-900 both pass.
- Grade stock clips cooler toward navy: lift shadows toward `#0A1A3F` and keep saturation at or below 85%. Do not grade them so heavily that they look like a different place or time.

## 3. Typography (all free, SIL Open Font License 1.1)

| Role | Font | Weight | Size 16:9 | Size 9:16 |
|---|---|---|---|---|
| Headline / title card | Noto Sans Devanagari (Hindi) + Noto Sans (Latin) | Bold 700 | 64–72 px | 80–88 px |
| On-screen text card | Noto Sans Devanagari + Noto Sans | SemiBold 600 | 44–52 px | 56–64 px |
| Numbers in charts | Noto Sans | Bold 700, tabular figures | 56–96 px | 72–110 px |
| Source line | Noto Sans / Noto Sans Devanagari | Regular 400 | 24 px, MIST | 30 px, MIST |
| Disclosure label | Noto Sans | Medium 500, all as written | 22 px, MIST, 70% opacity | 28 px |
| Token / demo strings | Noto Sans Mono (Latin), Noto Sans Devanagari | Regular | 48 px | 56 px |
| Other Indic scripts (chips, IndicShift letters) | Noto Sans Bengali, Tamil, Telugu, Kannada, Malayalam, Gujarati, Gurmukhi, Oriya; Noto Nastaliq Urdu for the Urdu chip | Regular/Bold | as layout | as layout |

- Mixed Hindi and English lines use Noto Sans Devanagari as the primary font, with Noto Sans as the Latin fallback. Both have matching x-heights, so do not fake bold or italics.
- Text shaping: render with Pillow using raqm/HarfBuzz (checked available) or ffmpeg/libass (checked: libharfbuzz, libfribidi, libass). Never use a renderer without HarfBuzz, because matras and conjuncts break. After the first render, check by eye that "ज़्यादा", "भाषाओं", "ଓଡ଼ିଆ", "ਪੰਜਾਬੀ" and "മലയാളം" are shaped correctly.
- Missing piece: none of these Noto Indic fonts is installed on this machine (fc-list, 2026-12-09). Install them from the official Noto/Google Fonts releases before ASSET_CREATION, and record each font's version in the manifest.
- On-screen text must match `script_long.md` §4 and `script_shorts.md` word for word. Line breaks may change, but wording may not. Text over 42 characters (16:9) or 24 characters (9:16) per line wraps onto at most 3 lines.

## 4. Layout and safe areas

16:9 (1920x1080):
- Title-safe margin is 96 px left and right, 54 px top and bottom.
- Source line sits bottom-left at baseline y=1030. The disclosure label sits bottom-right on the same baseline, so the two never overlap.
- Captions (if burned in) sit in the band from y=880 to 1000, above the source line. For long-form, captions are not burned in by default (see §7).
- The end screen (L46) holds the card for at least 12 s and leaves two video-slot areas and a subscribe area free for YouTube end-screen elements.

9:16 (1080x1920):
- Keep these areas clear of text: the top 250 px (status and search UI), the bottom 420 px (title, description and audio UI) and the right 140 px (action buttons).
- On-screen text cards go in the band from y=300 to 900. Burned-in captions go in the band from y=1180 to 1420. The sources strip (last 2 s) and source line sit at y=1440–1500.
- Re-lay graphics out natively for 9:16: stack vertically and enlarge type. Never letterbox a 16:9 frame. A stock clip may be centre-cropped from 4K landscape only if nothing important is lost.

## 5. Motion rules
- 30 fps. Cut on sentence boundaries of the voice track. Scene order follows `storyboard.json`; durations follow the final VO.
- Transitions: hard cuts by default. Cross-dissolves last 8–12 frames, and only between stock and graphics. No whip pans, glitch, RGB-split, light leaks or "hacker" effects.
- Text in: 10-frame fade with an 8 px rise (ease-out). Text out: 6-frame fade. Hold any on-screen text for at least 2.5 s, or 1 s per 6 words, whichever is longer.
- Camera on stills and graphics: slow push-in of at most 4% per shot, or a lateral drift of at most 2%. No rotation.
- Stock shots last 3–6 s in long-form and at most 4 s in Shorts. Do not speed-ramp, and do not reverse clips with visible people.
- Charts: bars grow over 15–20 frames from zero, and values appear only when the bar stops. Count-up animations land exactly on the scripted figure (for example ₹10,371.92 crore) and never pass through or round to a different value at the final frame.
- The COMPANY CLAIM stamp stamps in over 10 frames (105% to 100%, rotated -4°). It stays on screen for as long as a Chariot-sourced number is visible, and it never animates off before the number does.
- Token blocks split with a 2-frame stagger per block, in the TOK palette order.
- Shorts: the first frame must already show the hook text (no fade from black). Change the visual roughly every 2–4 s.

## 6. Honesty and labelling rules
1. Stock never stands in for Chariot's hardware, office, launch event, models or people. In a scene about Chariot, any stock shot carries the label "Representative stock footage — not Chariot's systems", or "Representative stock footage — not the launch event" for Delhi city shots.
2. Any token split that does not come from a recorded tokenizer run carries the label "Illustration — not a measurement". Real counts appear only in storyboard L22 variant A, after the DEMO-TBD run and log exist.
3. Diagrams of methods we cannot see (MoE routing, IndicShift atoms, CER pipeline) carry the label "Illustrative diagram". The hospital sequence carries "Analogy", and maps carry "Schematic map".
4. Every Chariot number shows the COMPANY CLAIM stamp and the line "Source: Chariot (company claim)". Every other figure shows its source line exactly as listed in `storyboard.json`.
5. Do not use logos, emblems, product UI or screenshots of Chariot, the PIB/Government of India emblem, OpenAI, Google (Gemma), Meta (Llama), Mistral, ElevenLabs, BharatGen, ThePrint, GitHub or Hugging Face. "Recreated text cards" are our own typography. They must not mimic another site's layout.
6. Do not show photos or likenesses of named people (S. Krishnan, Parth Sarthi, Suvrat Bhooshan, Prathosh A.P.). Quote cards are text-only, and their exact text is pending from the scriptwriter (L42).
7. Do not use AI-generated images or video (channel config `ai_generation: false`). When choosing stock, reject clips that the provider tags as AI-generated.
8. Stock selection: reject clips with visible brands or logos, readable third-party screens, close-up identifiable faces, or people in a context that could misrepresent them.

## 7. Caption style
- Caption source: the VO lines with `[Cn]` tags and stage directions removed (`storyboard.json` → `narration`), timed to the final TTS track.
- Long-form: upload an SRT as YouTube closed captions in Hindi (`hi`). Do not burn captions in, so they don't collide with on-screen text cards.
- Shorts: burn captions in (ASS via libass). Noto Sans Devanagari SemiBold 60 px, white, 6 px NAVY-900 outline at 80% opacity, no box. Show at most 2 lines and about 28 characters per line, chunked by phrase rather than word by word. The word being spoken may be highlighted in BLUE-300. No emoji (channel rule).
- Keep the scripted spellings of English terms (tokens, API, CER). Do not transliterate them in captions.
- Numbers appear in captions as written in the on-screen text (for example 7.60%, ₹10,371.92 crore).

## 8. Iconography and diagrams
- Line icons are drawn in-house with a 2 px stroke in BLUE-500 or WHITE, rounded caps and a 64 px grid. Icons are generic: device shapes have no notches or logos.
- Diagrams are flat, with no 3D bevels or drop shadows. At most one glow element per frame.
- Charts start at zero unless they are labelled "log scale". Every chart shows units and a source line.

## 9. Background
- G43 brand loop: a gradient from NAVY-900 to NAVY-700 with a faint drifting electric-blue grid at 5% opacity. It sits behind all cards and diagrams in both formats.

## 10. File conventions (for ASSET_CREATION)
- `assets/stock/<asset_id>/` holds the original download, unmodified, next to a `source.json` (provider, page URL, author, licence name, download date).
- `assets/graphics/<asset_id>/` holds the build script or SVG/ASS source and the renders `<asset_id>_16x9.mov` / `<asset_id>_9x16.mov` (ProRes 4444 when alpha is needed, otherwise H.264 high-bitrate intermediates).
- Never delete source assets. Update `asset_manifest.json` status from `planned` to `downloaded`/`built`.
