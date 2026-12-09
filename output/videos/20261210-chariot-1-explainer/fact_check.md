# fact_check.md — 20261210-chariot-1-explainer (FACT_CHECK round 2; round 3 appended at the end)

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

FACT_CHECK_RESULT: PASS
