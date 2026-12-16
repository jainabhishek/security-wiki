# We Have a Package for You! A Comprehensive Analysis of Package Hallucinations by Code Generating LLMs — Spracklen et al. (raw capture)

> Source: https://www.usenix.org/conference/usenixsecurity25/presentation/spracklen (PDF read: https://www.usenix.org/system/files/usenixsecurity25-spracklen.pdf)
> Publisher: USENIX Security Symposium 2025 (34th); Distinguished Paper Award winner · Date: 2025-08-13 (presentation page date in the manifest)
> Captured: 2026-12-16 via `tools/fetch_text.py` on the presentation page and the 21-page PDF (condensed paraphrase). Read in full: abstract and sections 1-7 (RQ1 to RQ5, mitigation, conclusion). Appendices not read.

Authors: Joseph Spracklen, Raveen Wijewickrama, A H M Nazmus Sakib (University of Texas at San Antonio); Anindya Maiti (University of Oklahoma); Bimal Viswanath (Virginia Tech); Murtuza Jadliwala (University of Texas at San Antonio).

## Abstract

- Package hallucination: a code-generating LLM recommends or uses a package that does not exist. It is a new form of package confusion attack, because an attacker can publish a package under the hallucinated name.
- Study: 16 popular LLMs, two prompt datasets, 576,000 code samples in two languages (Python, JavaScript).
- Findings: average hallucination rate at least 5.2 percent for commercial models and 21.7 percent for open-source models; 205,474 unique hallucinated package names. Mitigations cut hallucinations while keeping code quality to a degree.

## Introduction (section 1)

- Cited context: up to 97 percent of developers use generative AI to some degree; about 30 percent of code written today is AI-generated (cited surveys).
- Checking a generated name against the package list is not enough, because an attacker may already have published the name. Presence in a repository does not prove a package is safe.
- Contributions: prevalence; effect of model settings (training data recency, temperature, decoding); traits of hallucinated names; mitigation tests; two public datasets (Python and JavaScript) with 19,500 prompts and 586,000 generated samples.

## Method (section 4)

- Prompt data: Stack Overflow set (240 tags with over 5,000 questions each, top 20 upvoted questions per tag, so 4,800 prompts per language; split into 2023 questions and earlier) plus an LLM-generated set.
- Models: the top EvalPlus leaderboard models as of 2024-01-20, off the shelf, plus GPT-3.5, GPT-4, GPT-4 Turbo. Includes CodeLlama (7B, 13B, 34B), DeepSeek (1B, 6.7B, 33B), WizardCoder, Magicoder, Mistral, Mixtral, OpenChat. Main tests: 16 models for Python and 14 for JavaScript, 30 tests.
- Detection: three heuristics to find package names: (1) parse `pip install` and `npm install` commands in output (these appeared in 7 percent of output); (2) ask the model which packages the generated code needs; (3) ask the model which packages the original prompt needs. A name is a hallucination if it is not on the PyPI or npm master list dated 2024-01-10. The master list may already hold malicious hallucinated packages, so results are a lower bound.
- Deeper analysis (RQ2 to RQ4) used Python only and GPT-4 Turbo, GPT-3.5, CodeLlama 7B, DeepSeek 6.7B.

## Results

- RQ1 prevalence: 30 tests produced 2.23 million packages, of which 440,445 (19.7 percent) were hallucinations, including 205,474 unique names. GPT-3.5 5.76 percent and GPT-4 4.05 percent, which is 4 to 6 times lower than an earlier study (24.2 and 22.2 percent). GPT-4 Turbo lowest at 3.59 percent. DeepSeek 1B best open-source at 13.63 percent. GPT series about 4 times less likely than open-source models (5.2 vs 21.7 percent). Python 15.8 percent on average vs JavaScript 21.3 percent; model propensity is correlated across languages.
- RQ2 settings: hallucination rises with temperature, sharply above 1 (OpenAI models limited to 2, open-source up to 5). Changing top-k, top-p, or min-p does not help. Newer prompt topics (2023 questions) raise the rate by about 10 percent.
- RQ3 behavior: of 500 hallucination-producing prompts repeated 10 times each, 43 percent of hallucinated packages came back in all 10 runs and 39 percent did not repeat at all. 58 percent repeated more than once, so most hallucinations are repeatable, not random. Models that suggest fewer distinct packages ("conservative") hallucinate less. Several models detected their own hallucinations with over 75 percent accuracy.
- RQ4 traits: most unique hallucinated names came from a single model (appeared in 1 of 16 tests). Most were not close in Levenshtein distance to a valid package. Deleted packages were a negligible source. JavaScript was the only significant source of cross-language hallucinations.

## Mitigation (section 6, RQ5)

- Filtering generated names against a package list (post-generation) does not work against an attacker who publishes the name. A curated known-good list is blunt and needs upkeep.
- Pre-generation strategies were tested on DeepSeek Coder 6.7B and CodeLlama 7B: Retrieval Augmented Generation (65,000 statements about the top 20,000 PyPI packages in a vector database, top 5 retrieved), self-refinement (the model checks its own package names, up to 5 regenerations), and supervised fine-tuning (560,000 hallucination-free samples).
- Hallucination rates (Table 4): baseline DeepSeek 16.14 percent, CodeLlama 26.28 percent. RAG 12.24 and 13.40 percent. Self-refinement 13.04 and 25.51 percent. Fine-tuning 2.66 and 10.27 percent. Ensemble 2.40 and 9.32 percent (85 percent and 64 percent below baseline).
- Cost: HumanEval pass@1 fell after fine-tuning: DeepSeek 51.4 to 25.3 percent; CodeLlama 19.6 to 16.4 percent.

## Discussion

- Newer models have appeared since the study, so rates may differ. Fewer commercial models were tested because of funding limits.
- Ethics and open science: code, datasets, and generated code are public. The master list of hallucinated names and full per-test results are not released, to avoid enabling attacks; verified researchers can request them.
