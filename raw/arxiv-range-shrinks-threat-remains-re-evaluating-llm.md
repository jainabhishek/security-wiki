# The Range Shrinks, the Threat Remains: Re-evaluating LLM Package Hallucinations on the 2026 Frontier-Model Cohort — Churilov (raw capture)

> Source: https://arxiv.org/abs/2605.17062 (full text read from https://arxiv.org/pdf/2605.17062, 18 pages; pp. 1-8 read in full, Sections 6 to 12 skimmed by search for key numbers)
> Publisher: arXiv, independent researcher (Aleksandr Churilov) · Date: 2026-05-16 (the PDF is "Version 4, November 2026")
> Captured: 2026-12-16 via `tools/fetch_text.py` on the PDF (condensed paraphrase).

## Abstract (paraphrase)

Replicates Spracklen et al. (USENIX Security 2025) on five 2026 models over 199,840 Python and JavaScript generations. Version 4 replaces earlier static package lists with a preregistered live check against PyPI and npm. Hallucination rates are 3.6% to 5.0% of package mentions (2.2% to 3.4% of generations). That equals 2024's commercial models, and the open-weight gap seen in 2024 is gone. Python is above JavaScript for every model. The set of names that all five models invent shrinks from 127 to 104. About 1% of hallucinated names were registered within six months, at the same rate whether the list was public or not. At least 23 suggested names had previously hosted malware that registries removed, and one hallucinated name was registered with malware after the runs. Version 4 supersedes all numbers in versions 1 to 3.

## Baseline

- Spracklen et al.: 16 models (mid-2023 to mid-2024), 576,000 generations. Hallucination averaged 5.2% for commercial and 21.7% for open-source models. Lowest: 3.59% (GPT-4 Turbo). 205,474 unique hallucinated names. 81% of distinct hallucinated names came from a single model.
- Attack chain (6 stages): attacker samples LLMs for hallucinated names; registers a malicious package under each name; a victim later asks an LLM for code; the LLM names the package; the package manager installs it; the code runs. Uploads are free and neither registry reviews first uploads. Estimated attacker cost for a sweep of this scope: about $1,160.

## Method

- Models (Table 1; snapshot IDs as returned by the API, run 2026-04-22 to 04-28): `claude-sonnet-4-6` (no extended thinking), `claude-haiku-4-5-20251001` (no extended thinking), `gpt-5.4-mini-2026-03-17` (reasoning effort minimal), `gemini-2.5-pro`, DeepSeek V3.2 (`deepseek-chat` alias).
- Prompts: Spracklen's two datasets unchanged: 20,163 Stack Overflow questions and 19,806 LLM-synthesized questions, split evenly between Python and JavaScript. One sample per prompt per model: 39,969 generations per model (Sonnet 4.6: 39,964). Possible training-data leakage is noted as a limit.
- Extraction: `pip install` and `npm install` commands, plus import statements (Python `ast`, tree-sitter for JavaScript).
- Live validation: PyPI JSON API and Simple API (PEP 691); npm registry document and deps.dev. A name counts as absent only if both methods return 404 in two rounds at least 12 hours apart (2026-11-07 and 2026-11-08). 14,821 requests, no errors. A name is judged as of generation time. OSV is queried for malware records.
- Exclusions: extraction noise, standard-library and built-in names, names the registries would reject, and import names that map to a real package (via pipreqs). 26 earlier universal-set entries were correct imports whose module name differs from the package name.
- Stats: Wilson 95% intervals; chi-squared tests with Holm-Bonferroni correction over 10 pairs; permutation tests. Preregistration committed 2026-11-07 before any live check. Refusal rates: Haiku 4.5 1.27%, Sonnet 4.6 18.77%, Gemini 2.5 Pro 8.11%, DeepSeek 1.97%, GPT-5.4-mini 31.51%.

## Results

- Mention-level rate: Claude Haiku 4.5 3.63%; Claude Sonnet 4.6 4.09%; Gemini 2.5 Pro 4.77%; DeepSeek V3.2 4.80%; GPT-5.4-mini 5.02%. Generation-level: 2.15% (GPT-5.4-mini) to 3.39% (Gemini 2.5 Pro). Seven of 10 pairs differ significantly. Three tiers: Haiku 4.5; Sonnet 4.6; the Gemini, DeepSeek, GPT cluster.
- Python above JavaScript for all five, by 2.34 to 3.47 points per mention (the reverse of 2024). LLM-synthesized prompts give higher rates than Stack Overflow prompts (pooled 4.79% and 5.44% against 2.28% and 3.10%).
- Universal set: 104 names (88 PyPI, 16 npm) hallucinated by all five models, 2,699 mentions. Socket judged 12 of the npm names registrable (plus four `@ember/*` names in an owned scope). PyPI Security said its prohibited-name list and normalization left 41 of the earlier disclosed names registrable. The author did not re-estimate PyPI registrability for the new set. Disclosure to PyPI Security and Socket was in April 2026.
- Natural experiment: the earlier name list was public by accident from 2026-04-30 to 2026-11-07. Of 104 published names, 1 (1.0%) was registered; of 2,178 unpublished names, 24 (1.1%). The 95% interval excludes an increase above 2.5 percentage points.
- At least 23 suggested names had hosted malware that was later removed.

## Discussion and limits (selected)

- The range shrank (rates cluster near the 2024 best), but the threat remains because a universal name reaches users of several providers.
- Limits: a fixed 2024 prompt set; no extended thinking; GPT-5.4-mini ran at minimal reasoning and refused 31.51% of prompts; only pip and npm install forms; not all install forms extracted.
