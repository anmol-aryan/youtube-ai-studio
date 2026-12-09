# Concept sources (papers and documentation)
All accessed 2026-12-10 (IST).

## Foundation models - Bommasani et al., Stanford CRFM/HAI
- https://arxiv.org/abs/2108.07258 | v1 16 Aug 2021, v3 12 Jul 2022
- Paraphrase: a foundation model is trained on broad data at scale and can be adapted to many downstream tasks (examples BERT, DALL-E, GPT-3). Name chosen to stress their "critically central yet incomplete character".

## Mixture of experts - Mixtral of Experts (Mistral AI)
- https://arxiv.org/abs/2401.04088 | 8 Jan 2024
- Paraphrase: each layer has 8 expert feed-forward blocks; a router picks two per token; ~47B total parameters but 13B "active" per token at inference.

## Tokens - OpenAI Help Center
- https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them | undated (page appears old; mentions davinci/ada and 2048-token limits)
- Paraphrase: tokens are pieces of words; English rule of thumb ~4 characters or ~3/4 word per token; some languages have a higher token-to-character ratio, which can make the API costlier.

## Tokenizer unfairness - Petrov, La Malfa, Torr, Bibi (Oxford), NeurIPS 2023
- https://arxiv.org/abs/2305.15425 | 17 May 2023, rev. 20 Oct 2023
- Paraphrase: same text in different languages can differ in token length by "up to 15 times"; persists in multilingual tokenizers; leads to higher cost, longer latency, less usable context for some languages.

## Do All Languages Cost the Same? - Ahia et al. (UW, CMU and others)
- https://arxiv.org/abs/2305.13707 | 23 May 2023 (preprint)
- Paraphrase: studied OpenAI API across 22 languages; speakers of many languages are "overcharged" while often getting worse results; many are in regions where APIs are already less affordable.

## Indian-language tokenizer evaluation - Tamang & Bora
- https://arxiv.org/abs/2411.12240 | 19 Nov 2024 (v2 26 Nov 2024)
- Paraphrase: compared tokenizers of 12 LLMs across all 22 official Indian languages using normalised sequence length; SUTRA best (14 of 22 languages); GPT-4o better than GPT-4 for Indian languages.

## IndicSuperTokenizer - Krutrim AI
- https://arxiv.org/html/2511.03237v1 | 5 Nov 2025
- Paraphrase: English-centric multilingual tokenizers show much higher fertility on Indic languages, e.g. up to 10.5 for LLaMA-4's tokenizer on Odia; their Indic tokenizer improved average fertility 39.5% vs LLaMA-4 and reported 44% higher inference throughput vs LLaMA-4 (developer-reported).
- Only the first ~100k characters of the HTML were read.
