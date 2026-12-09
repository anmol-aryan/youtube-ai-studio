# script_long.md — Chariot-1 explainer (long-form)

- video_id: 20261210-chariot-1-explainer | Stage: SCRIPT | Author: scriptwriter | Draft: v5 (SCRIPT update from owner's 10 Dec 2026 Hugging Face check; changelog at bottom)
- Format: 16:9, Hindi/Hinglish, target runtime about 10:30 (9–11 min window)
- Narration length: about 1,480 spoken words by hand count (claim tags, stage directions, on-screen text and the DEMO spec excluded). At about 145 words/min that is about 10:15 of voice, plus graphic pauses.
- Working title (for SEO to refine): "Chariot-1: भारत का नया AI model असल में क्या है? हिंदी के tokens महँगे क्यों पड़ते हैं"
- Inputs: brief.md, research.md (C1–C28), sources/*.md, config/channel.json

## How to read this script
- `[Cn]` = claim ID from research.md. Every factual sentence is tagged. Untagged lines are transitions, analogies or the channel's own framing (clearly opinion), and make no factual claims.
- **DEV claims** (C5, C6, C8, C10, C11, C15) are always voiced as "company का दावा / company के मुताबिक / company कहती है". C28 (Krutrim) is voiced as "researchers के मुताबिक".
- `[DEMO-TBD]` = token-count demo NOT run yet. No numbers are stated. Spec under Section 2, Tokens.
- Voice producer: read only lines starting with "VO:". Strip all `[...]` tags, `(stage directions)` and headings before TTS.
- Brief rules followed: 26 Nov 2026 is used only as the PIB release/announcement date, never as the launch date (company event page lists 25 Nov); TTS language counts always attributed (PIB 10 vs company 11), never settled; script counts: PIB and the company blog agree on 12 scripts, of which 10 Brahmic scripts share the phonetic mapping (no conflict); no Gan AI mention; no "ChatGPT rival" framing and no claim that it beats global models; no ThePrint per-company figures (aggregate only).
- Note: the Hugging Face status in the scorecard (section 2, 7:15; on-screen 7:25; Short 2 0:33) comes from the owner's live check on 10 Dec 2026, recorded in sources/hf_owner_check_20261210.md.

---

## 1. Pronunciation notes (voice-producer, edge-tts hi-IN-MadhurNeural)

| Term | Say it as | Note |
|---|---|---|
| Chariot-1 | शैरियट वन | Standard English "chariot". Company's own preferred pronunciation not verified |
| IndicShift | इंडिक शिफ़्ट | |
| tokenizer / tokens | टोकनाइज़र / टोकन्स | |
| Mixture-of-Experts | मिक्स्चर ऑफ़ एक्सपर्ट्स | Do not spell "M-O-E" |
| parameters | पैरामीटर्स | |
| LLM / TTS / CER / API | एल-एल-एम / टी-टी-एस / सी-ई-आर / ए-पी-आई | Letters |
| PIB | पी-आई-बी | Letters |
| MeitY | माइटी | Letters "M-E-I-T-Y" also acceptable |
| S. Krishnan | एस. कृष्णन | |
| Bharat Mandapam | भारत मंडपम | |
| Parth Sarthi | पार्थ सारथी | |
| Suvrat Bhooshan | सुव्रत भूषण | |
| Hugging Face | हगिंग फ़ेस | |
| Apache 2.0 | अपाची टू पॉइंट ओ | |
| Mixtral | मिक्सट्रल | Mistral AI's model; do not say "Mistral" for the model |
| Gemma 4 / Llama 3.1 | जेमा फ़ोर / लामा थ्री पॉइंट वन | |
| GPT-4o | जी-पी-टी फ़ोर ओ | |
| SUTRA | सूत्र | |
| Krutrim | कृत्रिम | |
| BharatGen / Patram 1.5 | भारतजेन / पत्रम वन पॉइंट फ़ाइव | |
| ElevenLabs v3 | इलेवनलैब्स वी-थ्री | |
| Prathosh A.P. | प्रतोष ए.पी. | |
| IISc | आई-आई-एस-सी | Letters |
| NeurIPS | न्यूरिप्स | |
| ₹10,371.92 crore | "दस हज़ार तीन सौ इकहत्तर दशमलव नौ दो करोड़ रुपये" | Exact figure also on screen |
| 7.60 percent | "सात दशमलव छह शून्य percent" | |
| 38,231 | "अड़तीस हज़ार दो सौ इकतीस" | |

TTS check: MadhurNeural may misread Latin-script words inside Devanagari lines. Spot-check "IndicShift", "Mixtral", "Apache", "CER", "MeitY", "GPT-4o", and substitute the Devanagari spelling above if needed. Do not let the engine read "~70" as "tilde"; the VO line already says "करीब 70".

---

## 2. Narration (timestamps approximate)

### [0:00–0:35] HOOK

(Screen: black. A Hindi sentence types itself and breaks into coloured blocks.)

VO: जब आप किसी AI से हिंदी में बात करते हैं, तो बहुत से models के लिए वही बात, अंग्रेज़ी के मुकाबले, ज़्यादा "tokens" में टूटती है। [C25][C26][C27][C28]
VO: और AI की दुनिया में tokens का मतलब है — पैसा, speed और memory। [C24][C25]
VO: नवंबर 2026 में भारत में Chariot-1 नाम की एक AI model family launch हुई, और उसका एक हिस्सा इसी problem को कम करने का दावा करता है। [C1][C6]
VO: आज समझते हैं — ये असल में क्या है, क्या साबित है, और क्या अभी तक पता ही नहीं है।

### [0:35–2:00] क्या announce हुआ

VO: पहले basics। 26 November 2026 को PIB, यानी सरकार की Press Information Bureau, ने बताया कि MeitY के Secretary एस. कृष्णन ने नई दिल्ली के भारत मंडपम में Chariot-1 foundation models launch किए। [C1]
VO: इन्हें Noida की company Chariot Artificial Intelligence ने बनाया है, जिसके co-founders हैं पार्थ सारथी और सुव्रत भूषण। [C2][C14]
VO: PIB के मुताबिक ये company IndiaAI Mission की "पहली चार teams" में से एक है, और ये models "भारत में scratch से pre-train" किए गए हैं। [C2]
VO: ये सरकार और company का statement है; इसे जाँचने वाली कोई technical report हमें नहीं मिली। [C2][C13]
VO: पहली चीज़ है एक LLM — large language model, यानी text पढ़ने-लिखने वाला AI।
VO: PIB के मुताबिक ये करीब 11 billion parameters का model है, जिसमें हर token पर सिर्फ़ लगभग 4 billion active होते हैं। [C3]
VO: और ये तीन sizes में है — 10.7 billion, 1.7 billion और 745 million — data centre से लेकर phone तक के लिए। [C3]
VO: दूसरी चीज़ है text-to-speech, यानी लिखे text को आवाज़ में बदलने वाला model।
VO: PIB के मुताबिक ये English के साथ 10 Indian languages में बोलता है, जबकि company की अपनी website Urdu जोड़कर 11 बताती है। [C4]
VO: PIB ये भी कहता है कि ये numbers, dates, currency और URLs को context के हिसाब से पढ़ता है। [C4]

### [2:00–3:15] Foundation model क्या होता है? "11 में से 4 active" का मतलब

VO: अब, "foundation model" होता क्या है? Stanford के researchers के 2021 के एक paper के मुताबिक — ऐसा model जो बहुत बड़े, broad data पर train हो, और फिर कई अलग-अलग कामों के लिए adapt किया जा सके। [C22]
VO: उन्होंने "foundation" शब्द सोच-समझकर चुना — नींव ज़रूरी है, पर अधूरी भी; इमारत उस पर बाकी लोग बनाते हैं। [C22]
VO: Chariot में भी यही pattern दिखता है: company कहती है कि उसका speech recognition model Chariot-1 से ही post-train किया गया है, और वो खुद को "speech research lab" बताती है। [C11]
VO: अब "11 में से 4 billion active" का मतलब। Mixture-of-Experts design में हर layer में कई "experts", यानी छोटे sub-networks होते हैं, और एक router हर token को उनमें से सिर्फ़ कुछ के पास भेजता है। [C23]
VO: जैसे बड़े hospital में हर मरीज़ हर doctor के पास नहीं जाता — reception उसे सही department भेज देता है।
VO: मसलन, Mistral AI के Mixtral में कुल करीब 47 billion parameters हैं, पर हर token पर सिर्फ़ 13 billion इस्तेमाल होते हैं। [C23]
VO: हाँ, "11 billion" और "10.7 billion" का आपस में रिश्ता किसी source में साफ़ नहीं लिखा। [C3]

### [3:15–5:00] Tokens: हिंदी अक्सर "महँगी" क्यों पड़ती है

VO: अब आज का सबसे ज़रूरी idea — tokens। AI text को टुकड़ों में तोड़कर पढ़ता है; एक token पूरा शब्द हो सकता है, शब्द का हिस्सा, या एक अकेला character। [C24]
VO: OpenAI का English के लिए rule of thumb है — एक token लगभग 4 characters के बराबर। [C24]
VO: API का bill tokens पर बनता है, और OpenAI खुद मानता है कि कुछ भाषाओं में ज़्यादा tokens लगने से इस्तेमाल महँगा पड़ सकता है। [C24]
VO: ज़्यादा tokens का मतलब धीमा जवाब, और model की memory — context window — में कम text। [C25]
VO: Oxford के researchers ने NeurIPS 2023 के एक paper में दिखाया कि एक ही text अलग-अलग भाषाओं में 15 गुना तक ज़्यादा tokens ले सकता है। [C25]
VO: ये सबसे बुरा case है, हिंदी का figure नहीं — पर ये फ़र्क multilingual tokenizers में भी दिखा। [C25]
VO: एक और 2023 study ने कहा कि OpenAI के API पर कई भाषाओं के users असल में "overcharged" हो रहे हैं, और अक्सर results भी कमज़ोर पाते हैं। [C26]
VO: Krutrim AI के researchers के मुताबिक, Meta के LLaMA-4 tokenizer पर Odia में एक शब्द औसतन 10.5 tokens तक में टूटता है। [C28]

(DEMO-TBD: use the next two lines ONLY after the demo has been run and recorded.)

VO: चलिए खुद देखते हैं — एक ही वाक्य, English और हिंदी में; हर रंग एक token। [DEMO-TBD]
VO: गिनती screen पर है — हमने खुद चलाकर record की है; tool, version और तारीख नीचे लिखी है। [DEMO-TBD]

(Fallback if the demo is not run: cut both DEMO lines and show the coloured-block graphic with the label "Illustration — not a measurement".)

VO: लेकिन कहानी रुकी नहीं है। 2024 की एक study ने 12 LLMs के tokenizers को सभी 22 official Indian languages पर जाँचा — SUTRA का tokenizer सबसे अच्छा रहा, और GPT-4o का, GPT-4 से बेहतर निकला। [C27]
VO: यानी "हिंदी महँगी" वाली बात model पर depend करती है; कुछ नए tokenizers में ये gap कम हुआ है, पर ख़त्म नहीं हुआ। [C27][C28]

#### DEMO-TBD spec (producer note; not narration)
- Status: NOT RUN. No token numbers may be voiced or shown until it is run and recorded.
- Exact input strings (UTF-8, NFC-normalised, no trailing space or newline):
  - EN: `India is a country of many languages.`
  - HI: `भारत कई भाषाओं का देश है।`
- Tools (free, local):
  1. `tiktoken` (record package version) with encodings `cl100k_base` and `o200k_base`.
  2. IndicShift from https://github.com/Chariot-AI/indic-shift (record commit hash or package version) using vocabulary `chariot-ai/indic-shift-262k` (https://huggingface.co/chariot-ai/indic-shift-262k).
- Record per run: tool, version/commit, encoding/vocab name, character count, token count, token split (for the colour graphic), date run, OS.
- On screen: "हमारा test · [date] · [tool + version]". Do not present one sentence as confirming or refuting the company's "2.5x" claim (research.md section 6).

### [5:00–6:35] IndicShift: Indian scripts के लिए साझा "atoms"

VO: यहीं आता है Chariot का IndicShift tokenizer। हिंदी का "भ", गुजराती का "ભ", ओड़िया का "ଭ", तेलुगु का "భ" — दिखते अलग हैं, पर चारों एक ही आवाज़ "भ" के अक्षर हैं। [C6]
VO: Company के blog के मुताबिक IndicShift, tokens बनाने से पहले, ऐसे अक्षरों को एक साझा set of "atoms" पर map करता है — और ये reversible है, यानी वापस original script में बदला जा सकता है। [C6]
VO: PIB के मुताबिक ये 350 साझा letters से 12 scripts के 1,012 characters represent करता है; company के blog के मुताबिक इनमें से दस Brahmic scripts पर ये mapping लागू होती है, और Urdu, Kashmiri और Santali की scripts बिना बदलाव के जाती हैं। [C6]
VO: अब numbers — और ध्यान रहे, ये सब company के अपने दावे हैं।
VO: PIB release में company का दावा है कि IndicShift, Indian text पर, OpenAI के GPT tokenizer से "ढाई गुना तक कम" tokens लेता है। [C6]
VO: Blog में दावा है — करीब 1.73 tokens प्रति शब्द, जबकि Gemma 4 पर 3.38 और Llama 3.1 पर 8.55। [C6]
VO: ये tests company ने खुद चलाए; कोई independent जाँच हमें नहीं मिली। [C6]
VO: जो पक्का है — IndicShift Apache 2.0 licence के साथ GitHub और Hugging Face पर open source है; और IndicShift एक tokenizer है, पूरा model नहीं। [C7]
VO: पर कम tokens का मतलब अपने-आप समझदार model नहीं। Company के मुताबिक, उसके अपने 1 billion parameter वाले test models में, अलग-अलग test sets पर, एक technical पैमाने — bits-per-byte — पर सुधार करीब 1 से 5 percent के बीच रहा। [C6]
(Jargon gloss, optional if time allows: "bits-per-byte — मोटे तौर पर, model अगला text कितनी अच्छी तरह predict करता है; कम मतलब बेहतर।")
VO: Training पर भी दो दावे हैं — "Nested Training" से 62 percent और "Mixture of Vocabularies" से 38 percent तेज़ training; दोनों पर कोई paper हमें नहीं मिला। [C8]

### [6:35–7:15] आवाज़ वाला हिस्सा: TTS के दावे

VO: Chariot का असली focus आवाज़ लगता है। Company का दावा है कि उसके TTS का हिंदी में character error rate, यानी CER, 7.60 percent है। [C11][C5]
VO: CER मतलब — AI की आवाज़ को दूसरा AI सुनकर text में लिखता है, और गिना जाता है कितने अक्षर गलत निकले; कम मतलब बेहतर। [C5]
VO: Company के page पर ElevenLabs v3 का 8.00 percent है — फ़र्क छोटा है, और test company ने खुद, automatic speech recognisers से चलाया। [C5]
VO: Speech models company के platform पर sign-up से मिलते बताए गए हैं; prices, licence और terms हमें नहीं दिखे। [C10]

### [7:15–8:20] Scorecard: क्या पता है, क्या नहीं

VO: तो scorecard। पता है — launch हुआ, sizes बताए गए, और tokenizer open है। [C1][C3][C7]
VO: पता नहीं — Chariot-1 LLM का public API, app या licence; इनकी जानकारी हमें नहीं मिली। [C9]
VO: 10 दिसंबर 2026 को हमने Hugging Face check किया: वहाँ company के दो tokenizers और एक speech-recognition, यानी ASR, model दिखे, लेकिन Chariot-1 LLM के weights नहीं। [C9][HF-CHECK]
(Note: Hugging Face status per owner's live check, sources/hf_owner_check_20261210.md.)
VO: यानी 10 दिसंबर 2026 तक Chariot-1 LLM open-weight नहीं है। Company इसे आगे release करेगी या नहीं, इस पर company का कोई बयान हमें नहीं मिला — इसलिए हम इसे हमेशा के लिए "closed" भी नहीं कह रहे। [C9][HF-CHECK]
VO: तुलना के लिए, 26 November को BharatGen ने Patram 1.5 नाम का 7 billion parameter का model निकाला, जिसके weights Hugging Face पर हैं। [C21]
VO: Training data, GPUs, कुल compute — ये भी नहीं बताए गए। [C13]
VO: तारीख पर भी फ़र्क है: company के event page पर 25 November लिखा है, PIB release 26 की है। [C1]
VO: और PIB इसे "पहली चार teams" में गिनता है, जबकि March 2026 की 12 model builders वाली सरकारी list में Chariot का नाम नहीं; ये कैसे जुड़ता है, हमें मिले public records में साफ़ नहीं। [C2][C18]
VO: आगे company करीब 70 billion parameter model और लंबे समय में trillion parameters का plan बताती है — ये plan है, fact नहीं। [C15]

### [8:20–9:25] IndiaAI Mission का बड़ा picture

VO: ये सब IndiaAI Mission का हिस्सा है, जिसे Cabinet ने 7 March 2024 को 10,371.92 crore रुपये के outlay के साथ मंज़ूर किया; target है 10,000 से ज़्यादा GPUs। [C17]
VO: 25 March 2026 को सरकार ने Lok Sabha में बताया कि 12 organisations और consortia को foundation models के लिए support मिल रहा है, और 38,231 GPUs onboard हैं, औसतन 65 रुपये प्रति GPU-hour की subsidised दर पर। [C18]
VO: पर सवाल भी हैं। ThePrint के analysis के मुताबिक compute subsidy के 1,275 crore में से 1,058 crore नौ model builders को गए, और researchers और students को सिर्फ़ करीब 0.8 percent। [C19]
VO: IISc के प्रतोष ए.पी. कहते हैं कि GPU access नाकाफ़ी और बिखरा हुआ है; एक IIT professor का कहना है कि "language" पर इतना ज़ोर ठीक नहीं — language ही अकेला frontier नहीं है। [C20]
VO: वहीं Chariot के co-founder पार्थ सारथी का कहना है कि भारत जैसे बड़े, विविध देश को कहीं और बने AI पर निर्भर नहीं रहना चाहिए। [C16]

### [9:25–10:00] Balanced take और खुले सवाल

VO: तो मेरी राय? Chariot-1 को किसी global AI से मुकाबले की तरह देखना सही नहीं — PIB के मुताबिक ये छोटे sizes में है, phone से data centre तक के लिए। [C3]
VO: Token gap एक असली problem है, और Chariot ही नहीं, Krutrim जैसी teams भी इस पर काम कर रही हैं। Tokenizer open है — ये अच्छी बात है। [C25][C28][C7]
VO: पर हर बड़ा number अभी company का अपना है। [C5][C6][C8]
VO: तीन सवाल याद रखिए: LLM कब और किस licence पर आएगा? Independent tests क्या कहेंगे? और data और compute की जानकारी कब मिलेगी? [C9][C13]

### [10:00–10:30] Ending + CTA

VO: अगली बार जब आप AI से हिंदी में बात करें, तो याद रखिए — हर शब्द के पीछे tokens का हिसाब चल रहा है।
VO: Chariot-1 उस हिसाब को बदलने की एक कोशिश है। कितनी कामयाब — ये independent tests बताएँगे।
VO: Comment में बताइए — आप AI से किस भाषा में सबसे ज़्यादा बात करते हैं? और ऐसे ही साफ़-सुथरे AI explainers के लिए channel subscribe कर लीजिए।

---

## 3. Scene beats

| Time | Beat | Visual | Claims |
|---|---|---|---|
| 0:00–0:35 | Hook | Original: Hindi sentence typing, then splitting into coloured token blocks; quick abstract server stock | C1, C6, C24–C28 |
| 0:35–2:00 | What was announced | Recreated text card of PIB headline (no screenshot); map pin "Bharat Mandapam, New Delhi"; model-size ladder (10.7B / 1.7B / 745M) with server, laptop, phone icons; TTS language chips with "PIB: 10 · company site: 11" toggle | C1–C4, C13, C14 |
| 2:00–3:15 | Foundation model + MoE | Foundation-and-building animation; hospital reception -> department rooms as router/experts; Mixtral bar 47B total vs 13B active | C3, C11, C22, C23 |
| 3:15–5:00 | Tokens | Word-splitting animation; triad "पैसा · speed · memory"; "up to 15x" bar labelled "worst case"; DEMO-TBD split screen (or illustration fallback); 2024 study card "कुछ models में gap कम हुआ, ख़त्म नहीं" | C24–C28, DEMO-TBD |
| 5:00–6:35 | IndicShift | भ ભ ଭ భ morph into one "atom" and back (reversible); red "COMPANY CLAIM" stamp on every number; Apache 2.0 text card (recreated); caveat card "कम tokens ≠ समझदार model" | C6, C7, C8 |
| 6:35–7:15 | TTS claims | Waveform -> ASR -> text diff animation for CER; small bar 7.60 vs 8.00 labelled "Company-run test" | C5, C10, C11 |
| 7:15–8:20 | Scorecard | Two-column board "पता है / पता नहीं"; date chips "Event page 25 Nov · PIB 26 Nov"; "Plan, not fact" stamp for 70B | C1–C3, C7, C9, C13, C15, C18, C21 |
| 8:20–9:25 | IndiaAI Mission | Rupee counter; GPU grid; ThePrint aggregate split bar; attributed quote cards | C16–C20 |
| 9:25–10:00 | Balanced take | Three open-question cards | C3, C5–C9, C13, C25, C28 |
| 10:00–10:30 | Ending + CTA | Return to hook graphic, blocks re-forming; subscribe end card | — |

---

## 4. On-screen text (exact)

| Time | Text | Claim |
|---|---|---|
| 0:06 | "एक बात, ज़्यादा tokens?" | C25, C26, C27, C28 |
| 0:12 | "Tokens = पैसा · speed · memory" | C24, C25 |
| 0:40 | "PIB release, 26 Nov 2026: Chariot-1 launch की घोषणा · Bharat Mandapam" | C1 |
| 0:52 | "Chariot Artificial Intelligence Pvt. Ltd. · Noida" | C2, C14 |
| 1:05 | "'Pre-trained from scratch' — सरकार/company का statement" | C2 |
| 1:20 | "LLM: ~11B parameters (MoE) · ~4B active per token" | C3 |
| 1:28 | "Sizes: 10.7B · 1.7B · 745M" | C3 |
| 1:40 | "TTS (PIB): English + हिंदी, বাংলা, मराठी, தமிழ், తెలుగు, ಕನ್ನಡ, മലയാളം, ગુજરાતી, ਪੰਜਾਬੀ, ଓଡ଼ିଆ" | C4 |
| 1:45 | "Company website: 11 Indian languages (Urdu सहित)" | C4 |
| 2:10 | "Foundation model: broad data पर train, कई कामों के लिए adapt — Bommasani et al., Stanford, 2021" | C22 |
| 2:55 | "Mixtral: ~47B total · 13B active per token" | C23 |
| 3:10 | "11B बनाम 10.7B: रिश्ता sources में साफ़ नहीं" | C3 |
| 3:30 | "English: 1 token ≈ 4 characters (OpenAI rule of thumb)" | C24 |
| 3:55 | "Up to 15x tokens — worst case, Hindi figure नहीं · Petrov et al., NeurIPS 2023" | C25 |
| 4:15 | "Odia: up to 10.5 tokens/word (LLaMA-4 tokenizer) · Krutrim AI research" | C28 |
| 4:25 | DEMO-TBD: "हमारा test · [date] · [tool + version]" (numbers only after run; else "Illustration — not a measurement") | DEMO-TBD |
| 4:50 | "Gap model पर depend करता है · कुछ नए tokenizers में कम हुआ, ख़त्म नहीं · Tamang & Bora, 2024" | C27, C28 |
| 5:25 | "PIB: 350 letters → 12 scripts के 1,012 characters" | C6 |
| 5:30 | "12 scripts · mapping: 10 Brahmic scripts (company blog)" | C6 |
| 5:40 | "COMPANY CLAIM: up to 2.5x fewer tokens vs OpenAI GPT tokenizer" | C6 |
| 5:50 | "COMPANY CLAIM: 1.73 tokens/word · Gemma 4: 3.38 · Llama 3.1: 8.55" | C6 |
| 6:05 | "IndicShift: Apache 2.0 open source · GitHub + Hugging Face · tokenizer है, पूरा model नहीं" | C7 |
| 6:15 | "कम tokens ≠ अपने-आप समझदार model" | framing (C6) |
| 6:20 | "COMPANY CLAIM: ~1–5% सुधार vs Gemma 4 / Sarvam-105B tokenizers (bits-per-byte, 1B test models)" | C6 |
| 6:28 | "COMPANY CLAIM: Nested Training 62% · MoV 38% तेज़ · paper नहीं मिला" | C8 |
| 6:45 | "COMPANY CLAIM: Hindi CER 7.60% (ElevenLabs v3: 8.00%)" | C5 |
| 6:58 | "Company-run test · automatic ASR से measured" | C5 |
| 7:25 | "Hugging Face (10 Dec 2026): 2 tokenizers + 1 ASR model (Chariot-1-ASR Realtime) · Chariot-1 LLM weights नहीं · LLM API / licence: जानकारी नहीं मिली" | C9, HF-CHECK |
| 7:40 | "BharatGen Patram 1.5 (7B): open weights · 26 Nov 2026" | C21 |
| 7:55 | "Event page: 25 Nov · PIB release: 26 Nov" | C1 |
| 8:12 | "Plan, fact नहीं: ~70B model · long-term trillion" | C15 |
| 8:25 | "IndiaAI Mission: ₹10,371.92 crore · Cabinet, 7 Mar 2024" | C17 |
| 8:40 | "38,231 GPUs · 14 providers · avg ₹65/GPU-hour (25 Mar 2026)" | C18 |
| 8:55 | "ThePrint analysis: ₹1,058 cr of ₹1,275 cr → 9 model builders · ₹10.14 cr (0.8%) → researchers/students/fellows" | C19 |
| 9:50 | "खुले सवाल: Licence? Independent tests? Data & compute?" | C9, C13 |
| 10:25 | "Subscribe" end card | — |

Source line (small, bottom of frame) whenever a figure is shown: "Source: PIB", "Source: Chariot (company claim)" or the paper name, matching the claim.

---

## 5. B-roll (free stock or original graphics only)

No company footage, product screenshots or logos unless the Main Brain clears rights (brief rule).

| Segment | Pexels/Pixabay search terms or original graphic |
|---|---|
| Hook | Original token-block animation. Stock: "typing on phone", "person using smartphone India" |
| Announcement | Stock: "New Delhi skyline", "conference hall", "data center servers". Original: model-size ladder, language chips |
| Foundation model | Stock: "building foundation construction". Original: hospital/router analogy |
| Tokens | Stock: "keyboard close up", "code on screen". Original: word-splitting animation, demo split screen |
| IndicShift | Original only: letters morphing into a shared atom (Noto fonts, SIL OFL) |
| TTS | Stock: "sound wave", "microphone studio", "person with headphones". Original: CER diff animation |
| Scorecard | Original checklist board |
| IndiaAI Mission | Stock: "GPU chip", "server rack", "students laptop". Original: rupee counter, split bar |
| Ending | Stock: "people talking street India", "family smartphone" |

---

## 6. CTA

- Spoken (10:15): "Comment में बताइए — आप AI से किस भाषा में सबसे ज़्यादा बात करते हैं? और ऐसे ही साफ़-सुथरे AI explainers के लिए channel subscribe कर लीजिए।"
- Pinned comment suggestion: "आप AI से किस भाषा में बात करते हैं? इस video के सभी sources description में हैं।"
- No promise of future testing, no sponsor, no product endorsement.

---

## 7. Summary

About a 10:30 explainer (about 1,480 spoken words). It opens with the token-cost problem for Hindi, then covers what PIB's 26 Nov 2026 release announced (C1–C4; event page lists 25 Nov), what a foundation model and Mixture-of-Experts are (C22, C23), why Indian languages often need more tokens and why the gap has narrowed in some newer tokenizers but not closed (C24–C28, plus an unrun [DEMO-TBD]), the IndicShift tokenizer as company claims (C6–C8), the TTS claims (C5, C10), an honest known/unknown scorecard (C9, C13, C15, C18, C21), IndiaAI Mission context with critiques (C16–C20), and a balanced close with three open questions. Every Chariot number is voiced as a company claim. TTS language counts are attributed to their sources and never settled; script counts (12 total, 10 Brahmic mapped) are consistent across PIB and the blog.

---

## 8. Changelog

**v2 — 2026-12-09, SCRIPT revision 1 (applies fact_check.md round 1, section D plus Main Brain rulings).** No new factual claims were added. All changes narrow, correct or re-attribute existing claims.

1. On-screen 0:40: "PIB, 26 Nov 2026: Chariot-1 launch" changed to "PIB release, 26 Nov 2026: Chariot-1 launch की घोषणा". 26 Nov is now only the PIB release date; the event page lists 25 Nov. Short 2 card and sources line changed to "PIB release · 26 Nov 2026". The header brief-rules line was updated to match.
2. Section 5:00 (former L124) plus on-screen 5:25 and 5:30: removed the invented "PIB 12 vs blog ten" scripts conflict. PIB and the blog both say 12 scripts; per the blog, the mapping applies to 10 Brahmic scripts and Urdu-type scripts pass through unchanged.
3. Section 5:00 (former L122) and Short 3 (title and 0:00): "एक ही अक्षर" changed to "एक ही आवाज़", meaning one shared phonetic unit "bha".
4. Section 5:00 (former L126): dropped PIB's metric-less "5 से 8 percent gain" so it is no longer placed next to the blog figures. Former L130 and Short 3 0:30: the selective "1.7 से 2.1 percent" changed to "करीब 1 से 5 percent" (bits-per-byte, 1B test models, across test sets), voiced as a company claim. Added on-screen 6:20 for this figure and an optional jargon gloss for bits-per-byte. "समझदार नहीं" softened to "अपने-आप समझदार नहीं" (long-form and Short 3).
5. Section 8:20 (former L156): the IIT professor line now paraphrases only what he said ("language" पर इतना ज़ोर ठीक नहीं; language is not the only frontier). The funding wording was removed.
6. Section 3:15 (former L107), on-screen 4:50, scene beat and summary: "नए tokenizers में gap घट रहा है" changed to "कुछ नए tokenizers में gap कम हुआ है, पर ख़त्म नहीं हुआ", tagged C27 and C28. Short 1 on-screen changed to "कुछ models में gap कम हुआ".
7. Section 3:15 (former L97): the Krutrim line now names Meta's LLaMA-4 tokenizer, and the dangling "ये आंकड़ा" was removed.
8. Short 2 0:16: the model-size claims (about 11B total, about 4B active, 3 sizes) are now attributed: "PIB के मुताबिक...". Short 2 title and 0:00 "सिर्फ़ जो पक्का है" changed to "official तौर पर क्या बताया गया" (fact_check D3).
9. Hook line (0:00) and Short 1 0:00: retagged [C25][C26][C27][C28]. On-screen 0:06 and the scene-beat tags were updated to match.
10. Scorecard (former L148): "public record में" changed to "हमें मिले public records में".
11. Scorecard (former L143), on-screen 7:25 and Short 2 0:33: "10 December तक" changed to "हमारी research के समय तक (दिसंबर 2026 की शुरुआत)". Production notes were added (header and inline) requiring a live, dated re-check of huggingface.co/chariot-ai and chariot.in/news before recording, because our server could not reach huggingface.co.
12. Hook (former L62): "पिछले महीने" changed to "नवंबर 2026 में".

Not changed (fact_check "REC" items outside the required list, left for the Main Brain to decide): the Krishnan "launch का उद्घाटन" wording, the exact "frontier speech research lab" quote, the MoE analogy caveat, "22 भाषाओं के औसत पर" / o200k naming for the 2.5x and 1.73 figures, the "(कुछ high-end GPUs को छोड़कर)" caveat, "8 October तक" for ThePrint, the "निर्भर नहीं रह सकता" paraphrase, and "उसी दिन" → "26 November को" for Patram 1.5.

**v3 — 2026-12-09, SCRIPT revision 2 (applies fact_check.md round 2, section D required fix plus optional O1, O2, O3, O4, O6 as instructed by the Main Brain; O5 skipped).** No new factual claims were added.

1. REQUIRED (fact_check D1 / section B), scorecard 7:15 Patram line: "उसी दिन BharatGen ने" changed to "26 November को BharatGen ने". The script no longer implies Patram 1.5 and Chariot-1 launched on the same day (event page lists 25 Nov for Chariot; Business Today gives 26 Nov for Patram 1.5). On-screen 7:40 was already correct and is unchanged.
2. O1, IndicShift 5:00 scripts line: "Urdu जैसी बाकी scripts" changed to "Urdu, Kashmiri और Santali की scripts", matching the blog's pass-through note (Urdu is a language, not a script).
3. O2, balanced take 9:25: "ये छोटे sizes में बना है, phone से data centre तक के लिए" changed to "PIB के मुताबिक ये छोटे sizes में है, phone से data centre तक के लिए", so the sizes and deployment claim are attributed.
4. O3, on-screen 6:20 and Short 3 0:30 card: added the baseline "vs Gemma 4 / Sarvam-105B tokenizers" so the ~1–5% bits-per-byte figure names what it is measured against.
5. O4, Short 2 0:43: "Hype नहीं, facts।" changed to "Hype नहीं, sources।".
6. O6, header: the brief-rules sentence is no longer split around the production note; the "no ChatGPT rival / no ThePrint per-company figures" clauses are back on the brief-rules line, and the production note stands alone. Draft label updated to v3.

Still not changed (O5, skipped per Main Brain): Krishnan "launch का उद्घाटन", the exact "frontier speech research lab" quote, the MoE analogy caveat, "22 भाषाओं के औसत पर" / o200k for 2.5x and 1.73, "(कुछ high-end GPUs को छोड़कर)" for ₹65/GPU-hour, "8 October तक" for ThePrint, "निर्भर नहीं रह सकता" for the Sarthi quote.

**v4 — SCRIPT update from new owner evidence (not a fact-check failure).** Source: sources/hf_owner_check_20261210.md (owner's live check of https://huggingface.co/chariot-ai, 10 Dec 2026, about 05:00 IST). New facts are tagged [C9][HF-CHECK]. Nothing else was changed.

1. Scorecard 7:15: the line "हमारी research के समय तक (दिसंबर 2026 की शुरुआत) ... सिर्फ़ दो tokenizer दिखे" is now two VO lines. (a) The LLM's API, app and licence stay "जानकारी नहीं मिली" [C9]. (b) New dated line: "10 दिसंबर 2026 को हमने Hugging Face check किया: वहाँ company के दो tokenizers और एक speech-recognition, यानी ASR, model दिखे, लेकिन Chariot-1 LLM के weights नहीं।" [C9][HF-CHECK]. No licence is stated for the ASR model.
2. On-screen 7:25 now reads "Hugging Face (10 Dec 2026): 2 tokenizers + 1 ASR model (Chariot-1-ASR Realtime) · Chariot-1 LLM weights नहीं · LLM API / licence: जानकारी नहीं मिली". The "replace with live re-check" note was removed.
3. IndicShift 5:00 VO (former L130): "ये tokenizer है" changed to "IndicShift एक tokenizer है, पूरा model नहीं". On-screen 6:05 "tokenizer only" changed to "IndicShift: Apache 2.0 open source · GitHub + Hugging Face · tokenizer है, पूरा model नहीं". This way the line does not contradict the ASR model listing.
4. The header PRODUCTION NOTE and the inline scorecard PRODUCTION NOTE were removed and replaced with one-line notes that cite sources/hf_owner_check_20261210.md. Draft label changed to v4.
5. script_shorts.md: in Short 2 0:33, the VO and card now use the 10 Dec 2026 check date and the re-check note is gone. The sources card now reads "Hugging Face (chariot-ai, checked 10 Dec 2026)". The header PRODUCTION NOTE was replaced with a one-line note.

### v5 (Main Brain, applying fact_check Round 4 verbatim)
- L148 replaced with the fact-checker's exact R4-B wording (LLM not open-weight as of 10 Dec 2026; no company statement on future release).
- O8: on-screen 7:25 names the ASR model "Chariot-1-ASR Realtime".
