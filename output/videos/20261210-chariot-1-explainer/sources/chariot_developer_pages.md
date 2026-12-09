# Developer's own pages (primary, company; all numbers self-reported)
All accessed 2026-12-10 (IST).

## News index - https://chariot.in/news/
- 11 posts listed. Chariot-1 posts cover ASR (22 Oct 2026) and TTS (12 Nov 2026); Indic Shift research post (2 Dec 2026); Chariot One event post (23 Nov 2026). No post found about the Chariot-1 LLM, Nested Training, a technical report or a model card.

## Chariot One event page - https://chariot.in/chariot-one/
- Event: "Chariot One Launch & Research Showcase", listed for 25 Nov 2026, 1:00-4:30 PM, Bharat Mandapam. MeitY Secretary to inaugurate "the model"; fireside chat Bhooshan-Dhupar. Products listed: Chariot TTS, ASR, Studio, voice cloning. TTS 11 Indian languages, ASR 10.
- Note: date differs from PIB release date (26 Nov).

## Chariot-1-TTS-Multilingual - https://chariot.in/news/introducing-chariot-1-tts-multilingual/ (12 Nov 2026)
- English + 11 Indic languages (list includes Urdu); code-mixing between any two; up to 1,000 characters per generation; 50+ voices; instant voice cloning from "a few seconds of reference audio".
- Self-run benchmarks (11 Nov 2026): Hindi CER 7.60% (644 prompts, averaged over three ASR systems) vs ElevenLabs v3 8.00%, Cartesia Sonic-3.5 8.06%, Sarvam Bulbul v3 8.21%, AWS Polly 8.40%, OpenAI TTS-1 8.90% and others; 9-language Indic CER 6.47% vs Sarvam Bulbul v3 6.87%; English verbalisation 93.78% (1,029 sentences, 42 categories); NISQA 4.901 (automated quality predictor, English only).
- Test sets drawn from Sarvam benchmarks on Hugging Face, AI4Bharat IndicVoices-R, Seed-TTS-eval. Access via sign-up at platform.chariot.in; pricing page linked but no prices seen. No weights or licence stated.

## Chariot-1-ASR Realtime - https://chariot.in/news/introducing-chariot-1-asr-realtime/ (22 Oct 2026)
- Described as "post-trained from Chariot-1", called a speech-reasoning backbone. 10 Indian languages + Indian English.
- Self-reported: 79 public test sets, ~153,000 utterances; 10-language batch WER 20.64% vs Sarvam Saaras v4 22.67%, ElevenLabs Scribe v2 25.88%, Gemini 3.5 Transcribe 27.82%. Competitor settings chosen by Chariot; some competitor figures taken from Open ASR Leaderboard.
- "live on the Chariot platform now"; docs quickstart indicates API streaming. Built with NVIDIA NeMo Speech and Megatron Core. No weights/licence/compute figures.

## Indic Shift - https://chariot.in/news/indic-shift/ (2 Dec 2026)
- Open-source byte-level BPE tokenizer; reversible transform maps letters of ten Brahmic scripts to shared "atoms" before BPE; covers 22 scheduled languages (Urdu, Kashmiri, Santali pass through untransformed). Licence Apache 2.0.
- Self-reported fertility on IN22-Gen (22 languages): Indic Shift 262K "1.73" tokens/word vs Gemma 4 3.38, Llama 3.1 8.55. Claimed 1.4x fewer tokens than Sarvam-105B tokenizer, 1.5x fewer than BharatGen Param2-17B, 2.0x fewer than Gemma 4, 5x fewer than Llama 3.1 and Qwen3.
- 1B-parameter test models trained on 20B tokens: small bits-per-byte gains (about 1.7-2.1%) vs Gemma 4 and Sarvam tokenizers. Authors note single scale, single data stream, own evaluation harness.
- Note: my fetched summary of this page did not show the "2.5x vs OpenAI GPT tokeniser" figure quoted by PIB.

## NVIDIA partnership post - https://chariot.in/news/nvidia-indiaai/ (17 Feb 2026)
- Chariot featured in NVIDIA blog; uses NeMo to build real-time TTS. Calls Chariot one of four teams backed by IndiaAI to build foundation models; no round/date, no GPU details.

## AIM interview post - https://chariot.in/news/aim-parth-interview/ (10 Sep 2026)
- Calls Chariot "a frontier speech research lab". No founding date, no compute, no LLM size plans.

## platform.chariot.in
- Fetch blocked by robots.txt; contents not verified.
