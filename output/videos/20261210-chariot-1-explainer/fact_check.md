# fact_check.md — 20261210-chariot-1-explainer (FACT_CHECK round 2; rounds 3, 4 and 5 appended at the end)

- Checker: fact-checker | Checked: script_long.md (v2, changelog section 8) and script_shorts.md (v2) against research.md, sources/*.md, reports/SCRIPT_scriptwriter.json, and the round-1 findings.
- Date context: system date 2026-12-09 (UTC), which is 2026-12-10 in IST.
- Reopened live this round: https://chariot.in/news/indic-shift/ (company blog, primary) and the Business Today Patram 1.5 article (secondary). Both were accessed 2026-12-09 UTC / 2026-12-10 IST.

## Round-1 summary
Round 1 (v1 scripts) returned NEEDS_REVISION with 8 required fixes:
1. An invented "12 vs ten scripts" conflict.
2. A selective "1.7–2.1%" range.
3. Short 2 had a "सिर्फ़ जो पक्का है" title and an unattributed architecture claim.
4. The "10 December तक" Hugging Face date rested on cached evidence.
5. 26 Nov was labelled as the launch date on screen.
6. The IIT professor was misparaphrased as talking about funding.
7. The "gap घट रहा है" line overgeneralised.
8. The Krutrim line had a dangling "ये आंकड़ा" and did not name the tokenizer.

Round 1 also noted upstream that research.md C6 was outdated: the 2.5x figure is in the blog, measured against GPT o200k.

## A. Verification of the round-1 required fixes

| # | Fix | v2 text (where) | Verdict | Evidence |
|---|---|---|---|---|
| 1 | Scripts conflict | L125: "PIB के मुताबिक ये 350 साझा letters से 12 scripts के 1,012 characters represent करता है; company के blog के मुताबिक इनमें से दस Brahmic scripts पर ये mapping लागू होती है, और Urdu जैसी बाकी scripts बिना बदलाव के जाती हैं।" On-screen 5:25 and 5:30. | **Fixed. Verified.** | Blog (reopened): "India's 22 scheduled official languages are written across 12 scripts"; "ten Brahmic scripts (covering 19 of those 22 languages) plus Arabic script for Urdu and Kashmiri and Ol Chiki for Santali"; "Urdu, Kashmiri and Santali, which are not written in Brahmic scripts, pass through unchanged." PIB: "1,012 characters across 12 scripts through 350 letters". Small precision point: Urdu is a language, not a script (see optional O1). |
| 2 | 1–5% bits-per-byte | L131: "Company के मुताबिक, उसके अपने 1 billion parameter वाले test models में, अलग-अलग test sets पर, एक technical पैमाने — bits-per-byte — पर सुधार करीब 1 से 5 percent के बीच रहा।" On-screen 6:20. Short 3 0:30 and its card. | **Fixed. Verified as attributed.** | Blog Table 2 (1B Llama-style models, 262K vocabulary, 20B training tokens): reductions vs Gemma 4 range from -1.03% (math) to -5.23% (Indic web held-out). Reductions vs Sarvam-105B range from -1.04% to -4.74%. The blog's separate compute-matched control run (15.46B tokens) shows two reductions under 1% (-0.68%, -0.94%). That run is a different experiment, so leaving it out does not mislead. "करीब 1 से 5" fairly covers 1.03–5.23. PIB's metric-less "5–8%" was dropped. I confirmed it does not appear in the blog. |
| 3 | Short 2 framing and attribution | Title: "official तौर पर क्या बताया गया". 0:00: "क्या announce हुआ और क्या अभी पता नहीं". 0:16: "PIB के मुताबिक इसमें एक LLM है ...". The card also says "PIB के मुताबिक". | **Fixed.** | PIB 2341725 |
| 4 | Hugging Face date | L145, on-screen 7:25, Short 2 0:33: "हमारी research के समय तक (दिसंबर 2026 की शुरुआत)", with production notes. | **Accepted as a pre-recording blocker, per the Main Brain's instruction.** The wording now matches the evidence (cached 27 Nov / 3 Dec). The gate stays open: before recording, re-check huggingface.co/chariot-ai and chariot.in/news live and date the check. | sources/chariot_developer_pages.md; round-1 HF caches |
| 5 | PIB release date label | On-screen 0:40: "PIB release, 26 Nov 2026: Chariot-1 launch की घोषणा". Short 2 card: "PIB release · 26 Nov 2026". | **Fixed.** | PIB "Posted On: 26 NOV 2026 11:23AM"; the event page lists 25 Nov |
| 6 | IIT professor | L159: "एक IIT professor का कहना है कि "language" पर इतना ज़ोर ठीक नहीं — language ही अकेला frontier नहीं है।" | **Fixed. Verified.** | ThePrint: "We need to get rid of language fixation"; "Language is not the only frontier" |
| 7 | Tokenizer gap | L108: "कुछ नए tokenizers में ये gap कम हुआ है, पर ख़त्म नहीं हुआ।" On-screen 4:50. Short 1 card: "कुछ models में gap कम हुआ". | **Fixed. Verified.** | Tamang & Bora 2411.12240; Krutrim 2511.03237; blog o200k at 4.40 tokens/word |
| 8 | Krutrim line | L98: "Meta के LLaMA-4 tokenizer पर Odia में एक शब्द औसतन 10.5 tokens तक में टूटता है।" On-screen 4:15. | **Fixed. Verified.** | Krutrim 2511.03237: "up to 10.5 for LLaMA-4's tokenizer on Odia" |

Other v2 changes, all checked and accepted:
- Hook retag to [C25]–[C28].
- "हमें मिले public records में".
- "पिछले महीने" changed to "नवंबर 2026 में". Launch in November is supported by both the 25 Nov event page and the 26 Nov PIB release.
- "एक ही आवाज़" in L123 and Short 3. This matches the blog's "one shared phonetic atom, bha".
- "अपने-आप समझदार नहीं".
- The bits-per-byte gloss. It is a general definition and is acceptable.

## B. Ruling: Patram 1.5 "उसी दिन" (L148) — REQUIRED
- Exact sentence: "तुलना के लिए, उसी दिन BharatGen ने Patram 1.5 नाम का 7 billion parameter का model निकाला, जिसके weights Hugging Face पर हैं।"
- Issue: "उसी दिन" tells viewers that Patram 1.5 launched on the same day as Chariot-1. Business Today, reopened this round, says Patram 1.5 was "Launched on November 26, 2026" (published 26 Nov 2026, 2:27 PM IST). It does not mention Chariot or a shared event. Chariot's own event page lists the launch event for 25 Nov, and the script itself tells viewers this two lines later (L150). So the best available evidence points to the two launches being on different days. The phrase states as fact a coincidence that the sources do not support, and it contradicts the script's own rule that 26 Nov is not the Chariot launch date. The error is small, but it is a factual one, so the fix is required rather than optional.
- Suggested correction: "तुलना के लिए, 26 November को BharatGen ने Patram 1.5 नाम का 7 billion parameter का model निकाला, जिसके weights Hugging Face पर हैं।" Optionally add "documents पढ़ने वाला". The on-screen 7:40 card ("BharatGen Patram 1.5 (7B): open weights · 26 Nov 2026") is already correct.

## C. Full re-scan for DEV claims voiced as fact
No new DEV-as-fact problems were introduced. Every Chariot number (C5, C6, C8, C10, C11, C15) is still voiced as a company or PIB claim, in both the long-form and the Shorts. One borderline line is listed as optional O2. Lines checked include:
- L63, L69–74, L83, L124–133, L137–140, L144, L149, L152, L164–172.
- Short 2: 0:04–0:43.
- Short 3: 0:00–0:44.

No "ChatGPT rival" framing, superiority framing, Gan AI mention or ThePrint per-company figures were found.

## D. Required fixes (round 2)
1. L148 (long-form scorecard): change "उसी दिन" to "26 November को" (see section B).

## E. Optional recommendations (not blocking)
- O1. L125: "Urdu जैसी बाकी scripts" is slightly loose, because Urdu is a language. More precise: "...और Urdu, Kashmiri और Santali की scripts बिना बदलाव के जाती हैं।"
- O2. L164 (opinion): "ये छोटे sizes में बना है, phone से data centre तक के लिए" states PIB's sizes and deployment claim in fact voice. Context makes the source clear, but "PIB के मुताबिक ये छोटे sizes में है..." would be cleaner.
- O3. On-screen 6:20 and the Short 3 card: add the baseline, for example "vs Gemma 4 / Sarvam tokenizers", so it is clear what "सुधार" is measured against.
- O4. Short 2 0:43: "Hype नहीं, facts।" is acceptable, but the Short mostly reports official claims. "Hype नहीं, sources।" would match the retitle better.
- O5. Carried over from round 1 and still not applied:
  - Krishnan "launch का उद्घाटन".
  - The exact quote "frontier speech research lab".
  - The MoE analogy caveat.
  - "22 भाषाओं के औसत पर" / o200k for 2.5x and 1.73.
  - "(कुछ high-end GPUs को छोड़कर)" for ₹65/GPU-hour, in the VO and on-screen 8:40.
  - "8 October तक" for ThePrint.
  - "निर्भर नहीं रह सकता" for the Sarthi quote.
- O6. Editorial, not factual: script_long.md header lines 14–15 have the brief-rules sentence spliced around the production note ("...no Gan AI mention; **PRODUCTION NOTE**... no "ChatGPT rival" framing..."). Tidy this for readability.

## F. Open gates (not script failures)
- Pre-recording blocker (accepted): before recording, re-check huggingface.co/chariot-ai and chariot.in/news live and dated, then update L145, on-screen 7:25 and Short 2 0:33 if anything has changed.
- DEMO-TBD stays cut unless the demo is run and recorded.
- Upstream: research.md C6 is outdated (2.5x vs o200k is in the blog; the bits-per-byte range is 1.03–5.23%, not 1.7–2.1%; there is no scripts conflict). brief.md "launched 26 Nov" must not be used in SEO metadata.

Round 2 result: NEEDS_REVISION (superseded by round 3 below; this line was relabelled in round 3 so that the file ends with a single result line)

---

## Round 3 (narrow) — script_long.md v3 and script_shorts.md v3

- Checker: fact-checker | Date: 2026-12-09 UTC (2026-12-10 IST).
- Scope: only the v3 changes listed in script_long.md section 8 (v3 changelog) and the v3 note in script_shorts.md. Lines that did not change rely on the round-2 verification above.
- Reopened live this round (accessed 2026-12-09 UTC):
  - https://chariot.in/news/indic-shift/ (company blog, primary). Used for Table 2 baselines and the script pass-through sentence.
  - https://pib.gov.in/PressReleasePage.aspx?PRID=2341725 (government, primary). Used for the sizes and deployment sentence.
- The Business Today Patram date was verified in round 2 and was not re-fetched.

### R3-A. Verification of the v3 changes

| # | Change | v3 text (where) | Verdict | Evidence |
|---|---|---|---|---|
| D1 (required) | Patram date | L148: "तुलना के लिए, 26 November को BharatGen ने Patram 1.5 नाम का 7 billion parameter का model निकाला, जिसके weights Hugging Face पर हैं।" | **Fixed. Verified.** | Business Today (round 2): "Launched on November 26, 2026". The line no longer implies a same-day launch with Chariot-1. It agrees with on-screen 7:40 ("· 26 Nov 2026") and does not conflict with L150 (event page 25 Nov, PIB 26 Nov). |
| O1 | Scripts line | L125: "...company के blog के मुताबिक इनमें से दस Brahmic scripts पर ये mapping लागू होती है, और Urdu, Kashmiri और Santali की scripts बिना बदलाव के जाती हैं।" | **Verified.** | Blog (reopened): "Urdu, Kashmiri and Santali, which are not written in Brahmic scripts, pass through unchanged." The blog also gives the scripts as "Arabic script for Urdu and Kashmiri and Ol Chiki for Santali". 10 Brahmic + Arabic + Ol Chiki = 12, which matches PIB's "12 scripts". On-screen 5:25 and 5:30 are unchanged and still consistent. |
| O2 | PIB attribution | L164: "Chariot-1 को किसी global AI से मुकाबले की तरह देखना सही नहीं — PIB के मुताबिक ये छोटे sizes में है, phone से data centre तक के लिए।" [C3] | **Verified.** | PIB (reopened): "it is available in three model sizes-10.7 billion, 1.7 billion and 745 million parameters", "enabling deployment across data centres, laptops, smartphones and edge devices". "छोटे" is the channel's own description, and it sits inside the clearly labelled "मेरी राय" section. Same wording as C3, which the 0:35 section already voices. |
| O3 | Baseline on the 1–5% cards | On-screen 6:20: "COMPANY CLAIM: ~1–5% सुधार vs Gemma 4 / Sarvam tokenizers (bits-per-byte, 1B test models)". Short 3 0:30 card: "COMPANY: ~1–5% सुधार vs Gemma 4 / Sarvam tokenizers (bits-per-byte, 1B test models)". | **Verified. The change improves accuracy (see the ruling below).** | Blog Table 2 ("Controlled 1B models at 20B tokens (bits per UTF-8 byte ↓)"): the arms are Indic Shift 262K, Plain-BPE Twin, Gemma 4 and Sarvam-105B. Δ vs Gemma 4 runs from -1.03% to -5.23%. Δ vs Sarvam-105B runs from -1.04% to -4.74%. |
| O4 | Short 2 sign-off | Short 2 0:43: "Hype नहीं, sources।" | **Accepted.** | Editorial line with no factual content. It matches the "official तौर पर क्या बताया गया" framing and the sources card. |
| O6 | Header tidy | script_long.md L14 (brief rules, one sentence) and L15 (production note, on its own line). Draft label v3. | **Accepted.** | Editorial only. The brief-rules line still says 26 Nov is used only as the PIB release date, that TTS counts are attributed, that the scripts are 12 with 10 Brahmic mapped, and that there is no Gan AI mention, no "ChatGPT rival" framing and no ThePrint per-company figures. All of this matches the body. |

### R3-B. Ruling: is "Sarvam-105B" needed on the O3 cards?
- **Not required for PASS.** The blog's only Sarvam baseline is the Sarvam-105B tokenizer. "Gemma 4 / Sarvam tokenizers" reads naturally as "the Gemma 4 and Sarvam tokenizers". It names the right company, and the 1–5% range holds against both baselines. The project's own source notes (sources/chariot_developer_pages.md L24) use the same phrase. Nothing on the card is false or materially misleading.
- **Recommended precision fix (optional; the Main Brain can apply it as a one-word edit without another fact-check round).** Sarvam has published more than one tokenizer, so naming the exact one is cleaner. In both cards, change "Sarvam" to "Sarvam-105B": "...vs Gemma 4 / Sarvam-105B tokenizers (bits-per-byte, 1B test models)". This touches on-screen text only, not VO. The pronunciation table needs no change.
- **Why the baseline label matters (context, not a new required fix).** Table 2 also has a "Plain-BPE Twin" arm: the same corpus and rules with only the IndicShift mapping removed. Against that twin, IndicShift's gains are much smaller, about 0.1–0.9%. Computed from Table 2: Indic web held-out 0.4597 vs 0.4610 (about -0.28%), IN22-Gen 0.7263 vs 0.7331 (about -0.93%), held-out web Indic 0.5034 vs 0.5040 (about -0.12%). So "~1–5%" is correct only as a comparison against other companies' tokenizers, which is why the v3 card label is a real accuracy improvement. The VO at L131 and Short 3 0:30 still does not name the baseline. It was accepted in round 2 and is voiced as a company claim next to the labelled card, so it is not blocking.
- **Optional O7.** If the Main Brain wants the VO to match the card, add the baseline to L131: "...Gemma 4 और Sarvam के tokenizers के मुकाबले, सुधार करीब 1 से 5 percent के बीच रहा।"

### R3-C. Check for new issues
- No new factual claims were introduced in v3. All six changes narrow, correct or attribute existing claims (C3, C6, C21).
- Tags are consistent with the changed lines: L125 [C6], L148 [C21], L164 [C3]. The 6:20 card is tagged C6.
- The Short 2 and Short 3 v3 changes match the long-form text. No DEV claim is voiced as fact, and there is no Gan AI mention, "ChatGPT rival" framing or ThePrint per-company figure.
- The Patram VO does not repeat "open-weight vision-language model for documents". That is a choice to leave detail out, not an error.

### R3-D. Required fixes (round 3)
None.

### R3-E. Open gates and upstream notes (not script failures)
- **Pre-recording blocker (accepted, still open):** re-check huggingface.co/chariot-ai and chariot.in/news live and dated before recording. Update L145, on-screen 7:25 and Short 2 0:33 if LLM weights, an API or a licence have appeared.
- DEMO-TBD stays cut unless the demo is run and recorded.
- **Upstream, stale same-day wording:** research.md C21 ("On the same day (26 Nov 2026)") and sources/secondary_coverage.md L21 ("launched same day") still carry the same-day framing that was removed from the script. SEO and description writers must not reuse it. research.md C6 is still outdated, as noted in round 2. brief.md "launched 26 Nov" must not reach the SEO metadata.
- Optional items not applied: O5 (skipped per the Main Brain), the R3-B "Sarvam-105B" precision fix, and O7.

Round 3 result: PASS (superseded by round 4 below; this line was relabelled in round 4 so that the file ends with a single result line)

---

## Round 4 (narrow) — script_long.md v4 and script_shorts.md v4 (new owner evidence)

- Checker: fact-checker | Date: 2026-12-09 UTC (2026-12-10 IST).
- Scope: only the v4 changes (script_long.md section 8, v4 entry items 1–5; script_shorts.md v4 note and Short 2 0:33 / sources card), plus the requested ruling on L148. Lines that did not change rely on rounds 2 and 3.
- Evidence used:
  - sources/hf_owner_check_20261210.md: a first-hand, dated observation by the channel owner of https://huggingface.co/chariot-ai, 2026-12-10 ~05:00 IST (= 2026-12-09 ~23:30 UTC, consistent with this server's clock). It lists chariot-ai/chariot-1-asr-realtime, chariot-ai/indic-shift-262k and chariot-ai/indic-shift-131k, and says "Chariot-1 LLM weights: not published". It does not record the ASR licence or chariot.in/news.
  - research.md, "Addendum (Main Brain, 2026-12-10): HF-CHECK". It matches the owner record word for word in substance.
  - huggingface.co is not reachable from this server, so I could not independently confirm the listing. The owner's dated observation is accepted as the evidence, as instructed.
- Reopened live this round (accessed 2026-12-09 UTC / 2026-12-10 IST):
  - https://chariot.in/news/ (company, primary). It has 11 posts. The newest are "Research Indic Shift: One Vocabulary for India's Languages" (2 Dec 2026), "Join us at Chariot One" (23 Nov 2026), "Introducing Chariot-1-TTS-Multilingual" (12 Nov 2026) and "Introducing Chariot-1-ASR Realtime" (22 Oct 2026). No post announces weights, an API, an app, a licence or a release plan for the Chariot-1 LLM. The page also does not say the ASR model is on Hugging Face. This closes the chariot.in/news half of the pre-recording re-check that the owner record left open.
  - https://chariot.in/news/introducing-chariot-1-asr-realtime/ (company, primary, dated 22 October 2026). It says "it is live on the Chariot platform now" and points to a docs quickstart. It does not mention Hugging Face, open weights or a model licence; the only licence on the page is CC BY 4.0 for a sample audio clip. It describes the model this way: "It is Chariot-1, the speech-reasoning backbone we are building, post-trained for one task." It does not mention a Chariot-1 LLM or any LLM release.

### R4-A. Verification of the v4 changes

| # | Change | v4 text (where) | Verdict | Evidence |
|---|---|---|---|---|
| 1a | LLM API/app/licence | L145: "पता नहीं — Chariot-1 LLM का public API, app या licence; इनकी जानकारी हमें नहीं मिली। [C9]" | **Verified (re-confirmed live today).** | C9; chariot.in/news (reopened) has no LLM availability post; the ASR page mentions no LLM release; the HF-CHECK shows no LLM. platform.chariot.in is still unverified (robots.txt, C10). The "हमें नहीं मिली" wording correctly covers that gap. |
| 1b | Dated HF line | L146: "10 दिसंबर 2026 को हमने Hugging Face check किया: वहाँ company के दो tokenizers और एक speech-recognition, यानी ASR, model दिखे, लेकिन Chariot-1 LLM के weights नहीं। [C9][HF-CHECK]" | **Verified against the owner record.** | The owner record lists exactly 2 tokenizers (indic-shift-262k, -131k) and 1 ASR repo (chariot-1-asr-realtime), and records the LLM weights as not published. The ASR page confirms that Chariot-1-ASR Realtime is a speech-recognition model. The date (10 Dec 2026) matches the record. "हमने" (the channel) is fair because the owner did the check. The line claims no licence for the ASR model and does not say its weights can be downloaded, which is correct: neither was recorded. |
| 1c | Inline note | L147: "(Note: Hugging Face status per owner's live check, ...)" | **Accepted.** | This is a production note, not VO. voice-producer must not read it aloud. |
| 2 | On-screen 7:25 | "Hugging Face (10 Dec 2026): 2 tokenizers + 1 ASR model · Chariot-1 LLM weights नहीं · LLM API / licence: जानकारी नहीं मिली" | **Verified.** | Same evidence as 1a and 1b. |
| 3 | IndicShift wording | L130: "...और IndicShift एक tokenizer है, पूरा model नहीं। [C7]". On-screen 6:05: "IndicShift: Apache 2.0 open source · GitHub + Hugging Face · tokenizer है, पूरा model नहीं". | **Verified.** | C7 (Apache 2.0; GitHub Chariot-AI/indic-shift; HF indic-shift-262k/-131k). Naming IndicShift as the subject removes the clash with the now-listed ASR model. The facts did not change. |
| 4 | Header notes, draft label | script_long.md L3, L15 | **Accepted.** | Editorial. Both cite sources/hf_owner_check_20261210.md. |
| 5a | Short 2 0:33 VO | "क्या पता नहीं? 10 दिसंबर 2026 को Hugging Face पर Chariot-1 LLM के weights नहीं दिखे, और API या licence की जानकारी हमें नहीं मिली। Training data और GPUs भी नहीं बताए गए। [C9][HF-CHECK][C13]" | **Verified.** | HF-CHECK; C9 plus chariot.in/news (reopened); C13 unchanged. Short 2 has no "closed" line, so the R4-B issue does not apply to it. |
| 5b | Short 2 card and sources card | "Hugging Face, 10 Dec 2026: LLM weights नहीं · API/licence: जानकारी नहीं मिली"; "Sources: PIB release (26 Nov 2026) · Inc42 · Hugging Face (chariot-ai, checked 10 Dec 2026)" | **Verified.** | Matches the owner record and the date. |

### R4-B. Ruling: L148 "इसका मतलब ये नहीं कि model closed है" — REQUIRED change
- Exact sentence (script_long.md L148): "इसका मतलब ये नहीं कि model closed है — बस public जानकारी हमें नहीं मिली। [C9]"
- Classification: **partially supported; misleading by implication.** This is no longer accurate or fair as written.
- Issue 1. The second half, "बस public जानकारी हमें नहीं मिली", is now wrong about the weights. We no longer just lack information. We have a positive, dated observation that the Chariot-1 LLM weights are not published (HF-CHECK, 10 Dec 2026). Coming straight after L146, the line walks back what the script has just shown.
- Issue 2. "model closed नहीं है" pushes viewers toward thinking the LLM may be openly available. As of 10 Dec 2026, every channel we checked (Hugging Face per the owner, chariot.in/news and the ASR page reopened today, PIB and the other C9 sources) shows no public weights, and we found no public API or app. In practical terms the LLM is not open-weight today. The reason for the original wording (C9: "do not say it is closed") was that the evidence was a stale cache. For the weights, that reason no longer applies.
- What still holds. There is no company statement about the licence or about future release plans, so the script should not call the model permanently or deliberately "closed" either. The fix should say what is true now and leave the future open.
- Why this is required. LLM availability is a central takeaway of the scorecard, and thumbnail concept C ("पता है / पता नहीं?") depends on it. A line that suggests openness against the evidence fails the gate, even though it is short.
- Suggested correction (L148; tag change from [C9] to [C9][HF-CHECK]):
  - "यानी 10 दिसंबर 2026 तक Chariot-1 LLM open-weight नहीं है। Company इसे आगे release करेगी या नहीं, इस पर company का कोई बयान हमें नहीं मिला — इसलिए हम इसे हमेशा के लिए 'closed' भी नहीं कह रहे। [C9][HF-CHECK]"
  - Shorter acceptable alternative: "यानी 10 दिसंबर तक ये open-weight model नहीं है; आगे का plan company ने बताया हो, ऐसा हमें नहीं मिला। [C9][HF-CHECK]"
  - Add "open-weight" (ओपन-वेट) to the pronunciation table in section 1 if voice-producer needs it.
- If either wording is applied verbatim, round 5 only needs to confirm that the text matches. No new sources are needed.
- Optional, not required: append "· अभी open-weight नहीं" to the on-screen 7:25 card so the card and the VO agree.

### R4-C. Optional recommendation (not blocking)
- O8. Name the ASR model in L146 and on 7:25. The HF repo is called chariot-1-asr-realtime, and Chariot's ASR page says this model "is Chariot-1, the speech-reasoning backbone ..., post-trained for one task." A viewer who opens Hugging Face and sees a "chariot-1-..." repo may think the script missed a Chariot-1 release. Suggested VO: "...वहाँ company के दो tokenizers और एक speech-recognition model, Chariot-1-ASR Realtime, दिखे; लेकिन Chariot-1 LLM के weights नहीं।" Suggested card: "2 tokenizers + Chariot-1-ASR Realtime (ASR)". Do not state a licence for it, and do not say its weights can be downloaded; neither was recorded.

### R4-D. Downstream artifacts still carrying the old wording (not script failures; owners must sync)
- storyboard.json L1114 and L1914: old "हमारी research के समय तक ..." VO. Notes at L20, L1130, L1140, L1928 and L1938 still say PRODUCTION HOLD. L914 has the old IndicShift wording "और ये tokenizer है" (v4 says "IndicShift एक tokenizer है"). L1115 has the L148 line that must change (R4-B).
- asset_manifest.json L730: the 7:25 text is still marked PRODUCTION HOLD.
- metadata.json L65 (Short 2 description) still says "हमारी research के समय (दिसंबर 2026 की शुरुआत) तक LLM weights, API या licence की जानकारी हमें नहीं मिली". The notes at L78 and L86 also need updating. Suggested description wording: "10 दिसंबर 2026 को Hugging Face पर Chariot-1 LLM के weights नहीं दिखे; API या licence की जानकारी हमें नहीं मिली।" Check the long-form description (L15) for the same sentence.
- voice-producer seg_07 and short2_seg_06 are on HOLD. Regenerate them from v4 text after R4-B is fixed.
- status.json L45 gate: the Hugging Face part is closed by the owner check (10 Dec 2026, ~05:00 IST). The chariot.in/news part is closed by this round's live check (2026-12-09 UTC / 2026-12-10 IST). Both on-screen texts carry the date, so the claim stays accurate as a dated statement. Re-check only if the LLM is announced before publishing.

### R4-E. Required fixes (round 4)
1. script_long.md L148 (and storyboard.json L1115): replace the line with the R4-B suggested correction.

Round 4 result: NEEDS_REVISION (superseded by round 5 below; this line was relabelled in round 5 so that the file ends with a single result line)

---

## Round 5 (text-match only) — script_long.md v5

- Checker: fact-checker | Date: 2026-12-09 UTC (2026-12-10 IST).
- Scope: confirm that script_long.md L148 matches the R4-B wording, confirm the O8 change to on-screen 7:25, and check that no other script line changed. No new sources were needed or fetched (R4-B said so). Evidence for O8: sources/hf_owner_check_20261210.md (repo chariot-ai/chariot-1-asr-realtime) and the round-4 live read of https://chariot.in/news/introducing-chariot-1-asr-realtime/ (page title "Introducing Chariot-1-ASR Realtime").

### R5-A. Text match

| # | Item | v5 text | Verdict | Notes |
|---|---|---|---|---|
| 1 | L148 (R4-B, required) | "यानी 10 दिसंबर 2026 तक Chariot-1 LLM open-weight नहीं है। Company इसे आगे release करेगी या नहीं, इस पर company का कोई बयान हमें नहीं मिला — इसलिए हम इसे हमेशा के लिए "closed" भी नहीं कह रहे। [C9][HF-CHECK]" | **Match. Fixed.** | Every word, the date, the em dash, the full stops and the tags [C9][HF-CHECK] match the R4-B wording. The only difference is typographic: "closed" uses double quotes where fact_check.md R4-B used single quotes. The round-4 JSON summary already gave the wording with double quotes, and double quotes match the script's style elsewhere (for example "tokens", "foundation"). The spoken text is the same and the quotes are removed before TTS. Not an issue. |
| 2 | On-screen 7:25 (O8, optional) | "Hugging Face (10 Dec 2026): 2 tokenizers + 1 ASR model (Chariot-1-ASR Realtime) · Chariot-1 LLM weights नहीं · LLM API / licence: जानकारी नहीं मिली" | **Verified.** | The only change from the round-4 card is the inserted name "(Chariot-1-ASR Realtime)". The name matches the HF repo in the owner record and the company's own page title. The card states no licence and does not say the weights can be downloaded, as O8 required. The wording differs from the suggested O8 card ("2 tokenizers + Chariot-1-ASR Realtime (ASR)"), but the content is the same. The O8 VO for L146 was not applied. That was optional, and L146 is unchanged from round 4. The optional "· अभी open-weight नहीं" suffix was not added. Also optional. |

### R5-B. Did anything else change?
- Script lines checked against the text quoted in rounds 2–4: L61–L74, L76–L77, L98, L107–L108, L123–L133, L137–L140, L144–L147, L149–L153, L157–L161, L165–L168, and on-screen 0:40, 4:15, 4:50, 5:25, 5:30, 6:05, 6:20, 7:40. All are unchanged, apart from the known line-number shift of +1 from L148 onward, which v4 caused by splitting the scorecard line in two.
- On-screen 6:20 now reads "vs Gemma 4 / Sarvam-105B tokenizers". Round 3 saw "Sarvam tokenizers". This is the R3-B precision fix, which I said could be applied without another round. status.json records that the Main Brain applied it after round 3. It is accurate (blog Table 2 baseline is Sarvam-105B). Accepted.
- Housekeeping (editorial, not blocking):
  - The changelog was edited after the fact. v3 item 4 now says "Sarvam-105B", but round 3 checked "Sarvam". v4 item 2 now quotes the 7:25 card with "(Chariot-1-ASR Realtime)", but round 4 checked the card without the name. Both changes are actually v5-or-later edits. Suggest restoring the v3/v4 entries to what was shipped and recording these changes under v5, so the changelog stays a true history.
  - The header (L3) still says "Draft: v4". Suggest "Draft: v5".
  - "open-weight" is not in the pronunciation table (R4-B suggestion). Suggest adding "open-weight | ओपन-वेट" before TTS.
- Limitation: there is no stored copy of v4, so this is a line-by-line comparison against the text quoted in earlier rounds, not a byte-level diff. Lines never quoted in a round (section 3 scene beats, section 5 B-roll, section 6 CTA) were read and contain no new factual claims.

### R5-C. Required fixes (round 5)
None.

### R5-D. Downstream sync (not script failures; carried over from R4-D)
- storyboard.json (L1115 must take the new L148 wording; L1114, L1914, L914 and the HOLD notes), asset_manifest.json L730 (7:25 text, now with the ASR model name), metadata.json L65/L78/L86 (and check L15), and voice-producer seg_07 / short2_seg_06 must be regenerated from v5 text. QC must confirm this before the package moves on.
- Upstream notes from rounds 2 and 3 (research.md C6 and C21, secondary_coverage.md L21, brief.md "launched 26 Nov") still apply to SEO and description writers.

FACT_CHECK_RESULT: PASS
