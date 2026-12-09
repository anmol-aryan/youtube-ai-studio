# Research: Chariot-1 and the ideas behind it
video_id: 20261210-chariot-1-explainer | Stage: RESEARCH | Researcher: trend-researcher | Access date for all sources: 2026-12-10 (IST)

Source excerpts: `sources/pib_2341725.md`, `sources/pib_indiaai_mission.md`, `sources/chariot_developer_pages.md`, `sources/indic_shift_repos.md`, `sources/concept_papers.md`, `sources/secondary_coverage.md`.

Claim types: FACT = verified from an official or neutral record; DEV = developer claim or self-reported number (say so on air); FORECAST = a plan or prediction; OPINION = someone's view.

---

## 0. Ranked story beats (strongest first)

| Rank | Beat | Why it works | Source strength |
|---|---|---|---|
| 1 | Tokens explainer: why Hindi often "costs more" | Explains how every AI tool works, with a clear India angle and peer-reviewed sources | Strong (NeurIPS paper, arXiv studies, OpenAI docs) |
| 2 | What Chariot-1 actually is: sizes, MoE, TTS, what launched and what did not | Timely (PIB 26 Nov). Clears up the hype | Strong for the announced facts. Weak for availability |
| 3 | IndicShift: one shared alphabet for Indian scripts | New idea that is easy to show visually. Open source (Apache 2.0) | Developer only. No independent test |
| 4 | IndiaAI Mission context: money, GPUs, 12 model builders | Gives scale and background | Strong (PIB). Critique from ThePrint |
| 5 | Open questions: licence, LLM access, independent benchmarks | Builds trust and gives an honest close | Based on what was *not* found |

Suggested angle (Hinglish): "Chariot-1: Bharat ka 'from scratch' AI model, asal mein kya hai, Hindi ke tokens mehnge kyon padte hain, aur abhi kya pata nahi hai?" Use the "Indian foundation model" framing. Do not use "ChatGPT rival" framing (brief rule).

---

## 1. Chariot-1: facts from primary sources

**C1 [FACT]** PIB/MeitY published a release dated 26 Nov 2026 (11:23 AM) saying MeitY Secretary S. Krishnan launched the Chariot-1 foundation models at Bharat Mandapam, New Delhi.
- URL: https://pib.gov.in/PressReleasePage.aspx?PRID=2341725 | Publisher: PIB (MeitY) | Published: 2026-11-26 | Accessed: 2026-12-10
- Passage (paraphrase): the release describes the launch and inauguration by the Secretary at Bharat Mandapam.
- DATE CAUTION: Chariot's own event page lists the "Chariot One Launch & Research Showcase" for **25 Nov 2026** (https://chariot.in/chariot-one/, posted 23 Nov 2026), and Unite.AI says IndiaAI announced it on 25 Nov. The event may have been on 25 Nov and the PIB release on 26 Nov. Safe script wording: "26 November ko PIB ne announce kiya" / "pichhle mahine ke aakhir mein launch hua". Fact-checker should settle this.

**C2 [FACT, as stated by government]** The developer is Chariot Artificial Intelligence Pvt. Ltd. PIB calls it one of the "first four teams" selected under the IndiaAI Mission to build sovereign foundation models, and says the models were "pre-trained from scratch in India".
- Same PIB URL. Passage: developer name, "first four teams" description, and the from-scratch claim.
- DISCREPANCY: PIB's 25 Mar 2026 Lok Sabha reply lists 12 model builders and does **not** name Chariot. It does name Gan AI (C18). Inc42 (31 May 2025) reports that the first four were Sarvam, then Soket, Gnani.ai and Gan.ai, and that Gan.ai was founded by Suvrat Bhooshan, who co-founded Chariot. That suggests a link between Gan AI's mission slot and Chariot, but **no source I opened confirms a rename, spin-out or transfer**. Do not say this on air. Say "PIB ke mutabik, mission ke pehle chaar chune gaye teams mein se ek".
- "Pre-trained from scratch" is a government/developer statement. No training report was found to verify it.

**C3 [FACT, as announced; architecture is DEV]** Chariot-1 LLM: PIB describes "an 11-billion-parameter mixture-of-experts model with 4 billion active parameters per token", offered in three sizes: 10.7B, 1.7B and 745M parameters, for settings from data centres to phones and edge devices.
- Same PIB URL. Passage: the model suite section.
- UNCLEAR: no source explains how "11B MoE" relates to "10.7B". Presumably 10.7B is the exact size of the ~11B model, but this is not stated. YourStory notes the same gap. Script wording: "lagbhag 11 billion parameters, jisme har token par sirf ~4 billion active hote hain".

**C4 [FACT, as announced]** Chariot-1 TTS: PIB says it produces speech in English plus 10 Indian languages: Hindi, Bengali, Marathi, Tamil, Telugu, Kannada, Malayalam, Gujarati, Punjabi and Odia. It reads numbers, dates, currencies, units, URLs and abbreviations according to context.
- Same PIB URL.
- DISCREPANCY: Chariot's TTS page (12 Nov 2026) lists **11** Indic languages, adding Urdu, plus English, and supports code-mixing (https://chariot.in/news/introducing-chariot-1-tts-multilingual/). Chariot's event page also says TTS covers 11. Script wording: "English ke saath 10 se zyada Indian languages", or cite PIB's 10 and note that the company's page lists 11.

**C5 [DEV, self-reported]** TTS benchmarks: over 97% verbalisation accuracy on the "Async TTS Pronunciation Benchmark" (1,029 sentences, 2,251 non-standard text instances, 42 categories). Hindi character error rate (CER) 7.60%. Average CER 6.47% across nine other Indian languages. Called the lowest among the systems evaluated, but PIB does not name those systems.
- Same PIB URL. Passage: benchmark paragraph.
- Developer page detail (https://chariot.in/news/introducing-chariot-1-tts-multilingual/, 12 Nov 2026): Hindi CER 7.60% on 644 prompts, averaged over three speech recognisers. Comparisons: ElevenLabs v3 8.00%, Cartesia Sonic-3.5 8.06%, Sarvam Bulbul v3 8.21%, AWS Polly 8.40%, OpenAI TTS-1 8.90%. The page also reports English verbalisation accuracy of 93.78%, which differs from the ">97%" in PIB. PIB's figure may be a different metric or subset, so do not merge the two.
- Caveats: Chariot ran the tests, picked the configurations and wrote the evaluation standard. CER is measured by automatic speech recognisers, and audio quality (NISQA) by an automated predictor, not human listeners. The margins are small (7.60% vs 8.00%).

**C6 [DEV, self-reported]** IndicShift tokenizer: PIB says it uses 350 shared letters to represent 1,012 characters across 12 scripts, uses "up to 2.5 times fewer tokens" on Indian text than OpenAI's GPT tokeniser, and gives a 5-8% gain on Indian languages at the same compute. PIB also calls it open source.
- Same PIB URL.
- Developer blog (https://chariot.in/news/indic-shift/, 2 Dec 2026): a byte-level BPE tokenizer with a reversible transform that maps letters across ten Brahmic scripts to shared "atoms". It covers 22 scheduled languages. Urdu, Kashmiri and Santali pass through without the transform. Self-reported fertility on IN22-Gen: 1.73 tokens/word vs Gemma 4 at 3.38 and Llama 3.1 at 8.55. The blog claims 1.4x fewer tokens than Sarvam-105B's tokenizer, 1.5x fewer than BharatGen Param2-17B's, 2.0x fewer than Gemma 4's and 5x fewer than Llama 3.1/Qwen3's.
- NOTE: the "2.5x vs OpenAI" figure did not appear in my fetched summary of the blog. "12 scripts" (PIB) and "ten Brahmic scripts" (blog) also differ. Attribute the 2.5x to "company ka daava, PIB release mein".

**C7 [FACT]** IndicShift is released under Apache 2.0 on GitHub (Chariot-AI/indic-shift) and Hugging Face (chariot-ai/indic-shift-262k and -131k) as a tokenizer, not a model.
- URLs: https://github.com/Chariot-AI/indic-shift ; https://huggingface.co/chariot-ai/indic-shift-262k | Publisher: Chariot (repos) | Published: not shown | Accessed: 2026-12-10 (the tool returned copies captured about 2026-11-27)
- Passage: the licence file and model card state Apache 2.0, with transform tables also under the Unicode License V3.

**C8 [DEV, self-reported]** Training methods: "Nested Training" trains three sizes in one run with shared weights and is said to be 62% faster than separate runs. "Mixture of Vocabularies" splits the vocabulary into 11 groups, cutting the vocabulary entries scored per word 5.7x, with 38% faster training on the same GPUs and negligible change in loss.
- Same PIB URL. No technical report or paper was found for either method.

**C9 [FACT, based on what was searched]** Availability of the LLM: none of the sources I opened offer downloadable weights, a public API, an app or a licence for the **Chariot-1 LLM**. The Chariot Hugging Face organisation listed only the two IndicShift tokenizers (captured around 2026-11-27). The Chariot news page has no post about the LLM.
- URLs: https://huggingface.co/chariot-ai ; https://chariot.in/news/ ; PIB URL | Accessed: 2026-12-10
- Script wording: "LLM ke weights ya public access ki jaankari abhi public nahi mili (10 Dec tak)". Do not say "it is closed". Say "we could not find it".

**C10 [DEV]** The speech models are usable through Chariot's platform. The ASR page says the model is "live on the Chariot platform now", and its docs quickstart describes streaming from your own code, which points to API access. The TTS page sends sign-ups to platform.chariot.in. No prices were seen. The licence and terms of use for TTS and ASR are unknown.
- URLs: https://chariot.in/news/introducing-chariot-1-asr-realtime/ (22 Oct 2026) ; https://chariot.in/news/introducing-chariot-1-tts-multilingual/ (12 Nov 2026)
- platform.chariot.in blocked automated fetching (robots.txt), so I could not verify it.

**C11 [DEV]** Chariot says its ASR model is "post-trained from Chariot-1", which it calls a speech-reasoning backbone, and that it was built with NVIDIA NeMo Speech and Megatron Core. Chariot describes itself as "a frontier speech research lab".
- URLs: https://chariot.in/news/introducing-chariot-1-asr-realtime/ ; https://chariot.in/news/aim-parth-interview/ (10 Sep 2026)
- Why this matters: "Chariot-1" seems to be a family name covering a shared backbone plus LLM, TTS and ASR. The company is speech-first. Exactly how the LLM and the speech backbone relate is not documented.

**C12 [DEV, self-reported]** ASR benchmark: 10-language batch word error rate of 20.64%, vs Sarvam Saaras v4 at 22.67%, ElevenLabs Scribe v2 at 25.88% and Gemini 3.5 Transcribe at 27.82%, across 79 public test sets (~153k utterances). Chariot chose the competitor settings, and some competitor figures come from the Open ASR Leaderboard.
- URL: https://chariot.in/news/introducing-chariot-1-asr-realtime/ | 2026-10-22. Optional detail for the script.

**C13 [FACT, unknown items]** Training data, GPU type, GPU count, total compute and any IndiaAI compute-portal allocation for Chariot are **not stated** in PIB, on Chariot's pages or in the coverage I read. Chariot's NVIDIA post (17 Feb 2026) mentions NeMo but gives no GPU details. ThePrint's analysis of compute-portal approvals does not mention Chariot.
- URLs: PIB URL ; https://chariot.in/news/nvidia-indiaai/ ; ThePrint URL (C19).

**C14 [FACT, secondary]** The company is based in Noida. Its co-founders are Parth Sarthi and Suvrat Bhooshan (Stanford alumni), and Inc42 reports a core team of 12. Inc42 also says the company was founded "earlier this year" (2026), though Chariot's own news page has a January 2026 post. Treat the founding date as approximate.
- URL: https://inc42.com/buzz/indiaai-mission-backed-chariot-ai-unveils-11-bn-parameter-llm-speech-models/ | Inc42 | 2026-11-26 | Accessed 2026-12-10

**C15 [FORECAST, DEV]** Chariot told Inc42 that a ~70B-parameter model is in progress and that its long-term aim is a trillion-parameter model.
- Same Inc42 URL. Present this as the company's plan, not as a fact.

**C16 [OPINION]** Co-founder Parth Sarthi said a country of India's scale and diversity "cannot depend on AI built elsewhere". Suvrat Bhooshan said they want researchers and developers to "build on this foundation".
- URL: https://www.varindia.com/news/chariot-launches-indiaai-backed-language-and-speech-models | VARINDIA | date not captured | Accessed 2026-12-10. Prefer short attributed paraphrases.

---

## 2. IndiaAI Mission context

**C17 [FACT]** The Cabinet approved the IndiaAI Mission on 7 Mar 2024 with an outlay of Rs 10,371.92 crore. Its compute pillar targets 10,000+ GPUs through public-private partnership. It has seven components, including an Innovation Centre for indigenous foundation models.
- URL: https://pib.gov.in/PressReleasePage.aspx?PRID=2012355 | PIB | 2024-03-07 | Accessed 2026-12-10
- The five-year duration comes from YourStory (secondary). It was not visible in my PIB fetch.

**C18 [FACT]** As of 25 Mar 2026, the government told Lok Sabha that it supports 12 organisations and consortia building sovereign foundation models: Sarvam AI, Soket AI, Gnani AI, Gan AI, Avatar AI, the IIT Bombay consortium (BharatGen), GenLoop, Zentieq, Intellihealth, Shodh AI, Fractal Analytics and Tech Mahindra Maker's Lab. It also said 38,231 GPUs had been onboarded from 14 providers, at a subsidised average of Rs 65 per GPU-hour (excluding some high-end GPUs).
- URL: https://pib.gov.in/PressReleasePage.aspx?PRID=2245063 | PIB | 2026-03-25 | Accessed 2026-12-10

**C19 [FACT, journalism analysis]** ThePrint analysed 304 approvals on the IndiaAI Compute Portal (as updated 8 Oct 2026). Nine foundation-model builders received Rs 1,058 crore of the Rs 1,275 crore in committed compute subsidy, while researchers, students and fellows received Rs 10.14 crore (0.8%).
- URL: https://theprint.in/tech/indiaai-mission-9-model-builders-get-rs-1058-cr-of-govts-compute-subsidy-researchers-only-rs-10-cr/3076401/ | ThePrint (Vrinda Tulsian) | 2026-10-20 | Accessed 2026-12-10
- CAUTION: as summarised, the article attributes Rs 1,058.52 crore to BharatGen alone, which equals the total for nine builders. That looks like a summary or article inconsistency. Use only the aggregate figures, and fact-check them before using any per-company number.

**C20 [OPINION]** Critiques reported by ThePrint: IISc's Prathosh A.P. says India's GPU access is inadequate and fragmented, and that rates are still too high for academics. An anonymous IIT professor says funding leans too heavily on language models over climate, health and materials. IIT-Delhi's Manabendra Saharia reports waiting about six months for compute.
- Same ThePrint URL.

**C21 [FACT, secondary]** On the same day (26 Nov 2026), BharatGen, another mission-backed effort anchored at IIT Bombay, released Patram 1.5, a 7B open-weight vision-language model for documents, with weights on Hugging Face.
- URL: https://www.businesstoday.in/technology/story/bharatgen-launches-patram-1-5-a-made-in-india-ai-model-that-can-read-messy-handwritten-documents-569849-2026-11-26 | Business Today | 2026-11-26 | Accessed 2026-12-10
- Useful as a sourced comparison point: Patram has open weights, while for Chariot-1 LLM weights we found none.

---

## 3. Concept explainers

**C22 [FACT, academic definition]** A "foundation model" is a model trained on broad data at scale that can be adapted to many downstream tasks (examples in the paper: BERT, GPT-3, DALL-E). The Stanford authors chose the term to stress that these models are central but "incomplete": others build on them.
- URL: https://arxiv.org/abs/2108.07258 | Bommasani et al., Stanford CRFM/HAI | v1 2021-08-16 | Accessed 2026-12-10

**C23 [FACT]** Mixture-of-experts, simply put: each layer has several "expert" sub-networks, and a router sends each token to only a few of them. Mixtral 8x7B, for example, has ~47B total parameters but uses only 13B per token. That is why Chariot-1 can be "11B total, 4B active".
- URL: https://arxiv.org/abs/2401.04088 | Mistral AI (Jiang et al.) | 2024-01-08 | Accessed 2026-12-10

**C24 [FACT]** Tokens are the pieces of text a model reads and writes. Pieces can be whole words, parts of words or characters. OpenAI's rule of thumb for English is ~4 characters or ~3/4 of a word per token. OpenAI notes that some languages have a higher token-to-character ratio, which can make API use costlier.
- URL: https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them | OpenAI Help Center | undated (the page looks old, citing davinci/ada and 2,048-token limits) | Accessed 2026-12-10
- Use only for the general rule of thumb, not for current limits or prices.

**C25 [FACT, peer-reviewed]** The same text translated into different languages can need very different numbers of tokens, "up to 15 times" more in some cases. The gap persists even in tokenizers built for multilingual use. The result is higher cost, longer latency and less usable context for speakers of the affected languages.
- URL: https://arxiv.org/abs/2305.15425 | Petrov, La Malfa, Torr, Bibi (Univ. of Oxford), NeurIPS 2023 | 2023-05-17 (rev. 2023-10-20) | Accessed 2026-12-10
- The 15x is a worst case across all languages studied, not a Hindi figure.

**C26 [FACT, study finding]** A study of OpenAI's API across 22 languages found that speakers of many supported languages are "overcharged" because their text needs more tokens. They often get worse results too, and many live where these APIs are already less affordable.
- URL: https://arxiv.org/abs/2305.13707 | Ahia et al. | 2023-05-23 (preprint) | Accessed 2026-12-10
- These are 2023-era models. Newer tokenizers have narrowed the gap (see C27).

**C27 [FACT, study finding]** An evaluation of 12 LLMs' tokenizers across all 22 official Indian languages found large differences. SUTRA's tokenizer did best, and GPT-4o's tokenizer improved on GPT-4's for Indian languages. So the "Hindi costs more" gap depends on the model and has been shrinking in newer tokenizers.
- URL: https://arxiv.org/abs/2411.12240 | Tamang & Bora | 2024-11-19 | Accessed 2026-12-10

**C28 [DEV, industry research]** Krutrim AI researchers report that English-centric multilingual tokenizers have much higher fertility (tokens per word) on Indic languages, up to 10.5 for LLaMA-4's tokenizer on Odia. Their Indic tokenizer cut average fertility 39.5% vs LLaMA-4 and raised inference throughput 44%.
- URL: https://arxiv.org/html/2511.03237v1 | Rana et al., Krutrim AI | 2025-11-05 | Accessed 2026-12-10
- This is an independent (non-Chariot) data point showing that Indic-specific tokenizers are a known, active research area. Chariot is not the only one working on this.

**Why it matters (synthesis of C24-C28; no new facts):** APIs bill per token, and context windows and generation speed are counted in tokens. If a Hindi sentence takes 2-3x the tokens of its English version, the same task costs more, runs slower and fits less text in the context window. Fewer tokens per word is one lever. Others are model size, pricing and hardware.

---

## 4. Balanced view: limitations, critiques, open questions

- **Independent evaluation:** none found for any Chariot-1 number (C5, C6, C8, C12). Every benchmark was run, configured and reported by Chariot. Secondary outlets (YourStory, TheOutpost) say the same.
- **Scale:** ~11B total / ~4B active parameters is small next to frontier general-purpose models. Small models suit cheaper deployment on phones, laptops and edge devices; that trade-off is the company's stated aim (C3). Do not frame it as a ChatGPT competitor.
- **Openness:** only the tokenizer is open (Apache 2.0). LLM weights, licence and API status are unknown. Compare with BharatGen Patram 1.5, which shipped open weights (C21).
- **Compute and data transparency:** no GPU or data disclosures (C13). "From scratch" cannot be checked without a technical report.
- **Mission-level critiques:** compute subsidy is concentrated in model builders, academic access is hard, and the focus is LLM-heavy (C19, C20).
- **Selection history:** the "first four teams" wording versus the March 2026 list of 12 (C2). The link to Gan AI is unconfirmed.
- **Comparisons with other Indic efforts (sourced only):** Sarvam (Bulbul TTS, Saaras ASR, Sarvam-105B tokenizer) and BharatGen (Param2-17B tokenizer, Patram 1.5) appear only in **Chariot's own** comparisons (C5, C6, C12), plus Business Today for Patram. Krutrim's IndicSuperTokenizer and SUTRA (C27, C28) show that other groups are also tackling Indic tokenization.
- **Token savings ≠ intelligence:** fewer tokens lowers cost and latency, but it does not by itself make the model more accurate. Chariot's own pretraining test shows only ~1-2% bits-per-byte gains at 1B scale (C6, blog).

## 5. Open unknowns (say explicitly in the script)
1. Chariot-1 LLM: licence, weights, API, app, pricing.
2. Training data sources and size, GPU type, GPU count and total compute.
3. Names of the systems behind PIB's "lowest CER" claim (the company page names them, but PIB does not).
4. Exact event date (25 vs 26 Nov).
5. Language count: 10 (PIB) vs 11 (company TTS page, which adds Urdu).
6. How Chariot's IndiaAI selection relates to the "first four" and to Gan AI.
7. How the 11B MoE, 10.7B size, nested sizes and "speech-reasoning backbone" fit together.

## 6. Production notes
- Any on-screen token-count demo is NOT done in this stage. If one is added, the producer must record the tool and version (for example `tiktoken` with a named encoding, and `indic-shift` from PyPI with its version), the exact Hindi/English input string, and the date run. The demo must show a measured result, not reuse the 2.5x claim.
- Visuals: script-alphabet animation (भ ભ ଭ భ mapped to one symbol) as an original graphic, matching the developer's own example. No Chariot product screenshots unless rights are cleared.
- Use the PIB date (26 Nov) for "announced", per the brief. Say "company ka daava" for every C5/C6/C8/C12 number.

## Addendum (Main Brain, 2026-12-10): HF-CHECK
**HF-CHECK [FACT, owner observation]** Owner checked https://huggingface.co/chariot-ai live on 2026-12-10 (~05:00 IST). It listed chariot-ai/chariot-1-asr-realtime, chariot-ai/indic-shift-262k and chariot-ai/indic-shift-131k. Chariot-1 LLM weights were not published. ASR model licence not recorded. chariot.in/news was not re-checked. Record: sources/hf_owner_check_20261210.md. Supersedes the cached-copy evidence in C9 for model listings.
