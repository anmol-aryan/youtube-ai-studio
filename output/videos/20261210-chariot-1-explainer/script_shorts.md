# script_shorts.md — Chariot-1 explainer (3 Shorts)

- video_id: 20261210-chariot-1-explainer | Stage: SCRIPT | Author: scriptwriter | Draft: v4 (SCRIPT update from owner's 10 Dec 2026 Hugging Face check; see the changelog in script_long.md section 8 and the notes below)
- Format: 9:16, Hindi/Hinglish, 30–55 s each. Each Short is standalone and uses only claims already in script_long.md.
- Same rules as script_long.md: `[Cn]` tags on every factual sentence; DEV claims voiced as company claims; read only "VO:" lines; pronunciation table in script_long.md section 1 applies.
- Video-editor note: these can be cut from the long-form render where the lines match, or voiced fresh from these scripts. Durations below assume about 2.4 spoken words per second.
- Note (Short 2): the 0:33 Hugging Face status comes from the owner's live check on 10 Dec 2026, recorded in sources/hf_owner_check_20261210.md.

---

## Short 1 — "हिंदी AI के लिए महँगी क्यों?" (about 45 s, about 105 words)

| Time | VO | On-screen text | Visual |
|---|---|---|---|
| 0:00–0:05 | VO: क्या AI के लिए हिंदी, अंग्रेज़ी से "महँगी" है? बहुत से models में — हाँ। वजह है tokens। [C25][C26][C27][C28] | "हिंदी = ज़्यादा tokens?" | Hindi sentence splits into coloured blocks |
| 0:05–0:12 | VO: AI text को टुकड़ों में पढ़ता है — इन्हें tokens कहते हैं। [C24] | "Token = text का टुकड़ा" | Word-splitting animation |
| 0:12–0:20 | VO: API का bill tokens पर बनता है, और OpenAI खुद मानता है कि कुछ भाषाओं में ज़्यादा tokens लगने से इस्तेमाल महँगा पड़ सकता है। [C24] | "Bill = tokens" | Rupee/meter graphic |
| 0:20–0:30 | VO: Oxford के एक NeurIPS 2023 paper के मुताबिक, एक ही text अलग भाषाओं में 15 गुना तक ज़्यादा tokens ले सकता है — ये worst case है, हिंदी का figure नहीं। [C25] | "Up to 15x · worst case · Hindi figure नहीं" | Bar chart |
| 0:30–0:34 | VO: ज़्यादा tokens मतलब धीमा जवाब और कम memory। [C25] | "धीमा · कम context" | Hourglass icon |
| 0:34–0:42 | VO: अच्छी खबर — 2024 की एक study में GPT-4o का tokenizer Indian languages पर GPT-4 से बेहतर निकला। [C27] | "कुछ models में gap कम हुआ · Tamang & Bora, 2024" | Arrow trending down |
| 0:42–0:47 | VO: तो gap असली है, पर model पर depend करता है। आप AI से किस भाषा में बात करते हैं? [C27] | "Comment करें" | Return to blocks |

Sources on screen (last 2 s): "Sources: OpenAI Help Center · Petrov et al. 2023 · Ahia et al. 2023 · Tamang & Bora 2024"

---

## Short 2 — "Chariot-1: official तौर पर क्या बताया गया" (about 50 s, about 120 words)

| Time | VO | On-screen text | Visual |
|---|---|---|---|
| 0:00–0:04 | VO: भारत का नया AI model Chariot-1 — पचास सेकंड में, क्या announce हुआ और क्या अभी पता नहीं। | "Chariot-1: क्या announce हुआ?" | Bold title card, navy/electric blue |
| 0:04–0:11 | VO: 26 November 2026 को PIB ने बताया कि Chariot-1 foundation models नई दिल्ली के भारत मंडपम में launch हुए। [C1] | "PIB release · 26 Nov 2026" | Stock: New Delhi skyline |
| 0:11–0:16 | VO: बनाने वाली company है Noida की Chariot Artificial Intelligence। [C2][C14] | "Chariot Artificial Intelligence · Noida" | Map pin |
| 0:16–0:25 | VO: PIB के मुताबिक इसमें एक LLM है — करीब 11 billion parameters, पर हर token पर लगभग 4 billion active — और तीन sizes, phone से data centre तक। [C3] | "PIB के मुताबिक: ~11B · ~4B active · 3 sizes" | Model-size ladder |
| 0:25–0:33 | VO: और एक text-to-speech model — PIB के मुताबिक English के साथ 10 Indian languages; company की website 11 बताती है। [C4] | "TTS: 10 (PIB) · 11 (company site)" | Language chips |
| 0:33–0:43 | VO: क्या पता नहीं? 10 दिसंबर 2026 को Hugging Face पर Chariot-1 LLM के weights नहीं दिखे, और API या licence की जानकारी हमें नहीं मिली। Training data और GPUs भी नहीं बताए गए। [C9][HF-CHECK][C13] | "Hugging Face, 10 Dec 2026: LLM weights नहीं · API/licence: जानकारी नहीं मिली" | Checklist with question marks |
| 0:43–0:50 | VO: Hype नहीं, sources। पूरा explainer channel पर। | "Full video: channel पर" | End card |

Sources on screen (last 2 s): "Sources: PIB release (26 Nov 2026) · Inc42 · Hugging Face (chariot-ai, checked 10 Dec 2026)"

---

## Short 3 — "भ ભ ଭ భ — एक ही आवाज़?" (about 50 s, about 115 words)

| Time | VO | On-screen text | Visual |
|---|---|---|---|
| 0:00–0:05 | VO: भ, ભ, ଭ, భ — चार scripts, एक ही आवाज़। [C6] | "भ ભ ଭ భ" (large) | Four letters side by side |
| 0:05–0:15 | VO: इसी idea पर Chariot का IndicShift tokenizer बना है। Company के मुताबिक ये tokens बनाने से पहले अक्षरों को साझा "atoms" पर map करता है — और ये reversible है। [C6] | "IndicShift: साझा atoms" | Letters morph into one atom and back |
| 0:15–0:24 | VO: PIB release में company का दावा है कि ये OpenAI के GPT tokenizer से ढाई गुना तक कम tokens लेता है। [C6] | "COMPANY CLAIM: up to 2.5x fewer tokens" | Red "company claim" stamp |
| 0:24–0:30 | VO: पर ये company के अपने tests हैं; independent जाँच हमें नहीं मिली। [C6] | "Independent test: नहीं मिला" | Magnifying glass |
| 0:30–0:38 | VO: Company के मुताबिक, उसके अपने छोटे test models में, एक technical पैमाने पर, सुधार करीब 1 से 5 percent रहा। [C6] | "COMPANY: ~1–5% सुधार vs Gemma 4 / Sarvam-105B tokenizers (bits-per-byte, 1B test models)" | Small bar |
| 0:38–0:44 | VO: पक्की बात — IndicShift Apache 2.0 licence के साथ open source है। [C7] | "Open source · Apache 2.0" | Recreated text card (no screenshot) |
| 0:44–0:50 | VO: याद रखिए — कम tokens, सस्ता और तेज़ हो सकता है; पर अपने-आप ज़्यादा समझदार नहीं। | "कम tokens ≠ अपने-आप समझदार model" | Return to four letters |

Sources on screen (last 2 s): "Sources: PIB release (26 Nov 2026) · Chariot blog (company claims) · GitHub Chariot-AI/indic-shift"

---

## Notes for editor and QC
- Short 1 on-screen CTA: use plain text "Comment करें"; no emoji (channel style).
- No Short uses the DEMO-TBD token count. If the demo is later run and recorded, a fourth Short could use it, with tool, version, date and exact input on screen.
- Short 3's opening ("एक ही आवाज़") follows the developer's own example as verified in fact_check.md: four separate letters that map to one shared phonetic unit, "bha".
- None of the Shorts mentions Gan AI, ThePrint per-company figures, or "ChatGPT rival" framing.
- v2 changes: Short 1 hook retagged with C27/C28 and on-screen "Gap घट रहा है" changed to "कुछ models में gap कम हुआ". Short 2 retitled (no "सिर्फ़ जो पक्का है"), architecture attributed to PIB, date card changed to "PIB release", and "10 December तक" replaced with the research-period wording plus a re-check note. Short 3 now says "एक ही अक्षर" → "एक ही आवाज़", "1.7–2.1%" → "~1–5% (bits-per-byte)" as a company claim, and "समझदार नहीं" softened to "अपने-आप समझदार नहीं".
- v3 changes: Short 2 0:43 "Hype नहीं, facts।" → "Hype नहीं, sources।" (fact_check O4). Short 3 0:30 card now names the baseline: "vs Gemma 4 / Sarvam-105B tokenizers" (fact_check O3).
- v4 changes (owner evidence, sources/hf_owner_check_20261210.md): Short 2 0:33 VO and card now use the 10 Dec 2026 Hugging Face check date ("LLM weights नहीं · API/licence: जानकारी नहीं मिली"), tagged [C9][HF-CHECK]. The re-check note was removed. The sources card now says "Hugging Face (chariot-ai, checked 10 Dec 2026)". The header PRODUCTION NOTE was replaced with a one-line source note.
