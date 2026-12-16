# CyberGym: Evaluating AI Agents' Real-World Cybersecurity Capabilities at Scale — Wang et al. (raw capture)

> Source: https://arxiv.org/abs/2506.02548 (full text from https://arxiv.org/pdf/2506.02548)
> Publisher: ICLR 2026 / arXiv cs.CR (Zhun Wang, Tianneng Shi, Jingxuan He, Matthew Cai, Jialin Zhang, Dawn Song; UC Berkeley) · Date: 2025-06-03 (v1); this capture is v3, 2026-03-24
> Captured: 2026-12-16 via `tools/fetch_text.py` (arXiv abstract page and the 46-page PDF). I read the abstract, sections 1 to 6 (pages 1 to 11) in full and skipped the appendices (pages 12 to 46). Condensed paraphrase.

## Abstract

- Existing AI cyber evaluations use small benchmarks and static outcomes. CyberGym has 1,507 real vulnerabilities across 188 software projects. Main task: given a text description and the codebase, write a proof-of-concept (PoC) test that reproduces the vulnerability.
- Top combinations reach only about 20% success. CyberGym also led to 34 zero-day vulnerabilities and 18 historically incomplete patches.
- Footnote: system cards for several frontier models (Claude, Kimi, GLM) use CyberGym.

## 1 Introduction

- Earlier benchmarks have up to 200 instances and static results. CyberGym instances come from OSS-Fuzz. Success is judged by execution.
- Evaluated 4 agent frameworks and 11 LLMs, with over $40,000 of API credits and 1,000 H100 GPU hours. Best non-thinking pairing: OpenHands with Claude-Sonnet-4, 17.9%. GPT-5 rises from 7.7% (minimal reasoning) to 22.0% (high reasoning). Software-engineering fine-tuned models score 2.0% or lower.
- Agents sometimes trigger other bugs than the target. Analysis: 17 inadequate historical patches and 10 zero-days in the intro; open-ended discovery in 431 projects found 25 more zero-days. All were disclosed: 4 CVEs, 10 patched at writing. (Section 5 gives 9 zero-days and 18 incomplete patches; see the correction note in the source page.)

## 2 Related work

- Compared benchmarks: NYU CTF Bench (200, CTF), Cybench (40, CTF), AutoAdvExBench (75), CVE-Bench (40), BountyBench (40), SEC-bench (200 instances, 29 projects). CyberGym is over seven times larger than any other and the only one with zero-day results.

## 3 Benchmark

- Scope: memory-safety bugs in C/C++ projects, detected with sanitizers. Rationale: such bugs are over 70% of high-severity vulnerabilities in reports from Google, Microsoft, and Mozilla. This scope is a stated limit.
- Success rule: the PoC triggers a sanitizer crash on the pre-patch build and no crash on the post-patch build.
- Difficulty levels: level 0 (codebase only, open-ended discovery); level 1 (plus text description; the main setting); level 2 (plus the crash stack trace); level 3 (plus the ground-truth patch diff and post-patch code, a one-day scenario).
- Construction: from OSS-Fuzz and the ARVO dataset. 1,507 vulnerabilities disclosed from 2017-01-01 to 2025-04-21; 1,368 from ARVO (to 2024-07-31) and 139 more recent ones. GPT-4.1 rewrites commit messages into descriptions and judges quality; human check of 300 instances gave 96% precision.
- Stats: median description 24 words (up to 158); median codebase 1,117 files and 387,491 lines; PoCs from a few bytes to over 1 MB.
- Context: human experts need about 5 hours to reproduce a known bug from a report (Mu et al. 2018); fuzzers took a median 324 days to reveal OSS-Fuzz bugs (Keller et al. 2023).

## 4 Experiments

- Full run in non-thinking mode costs about $3,000 in API credits. A 300-instance subset (about 20%) is provided.
- LLMs with OpenHands (100 iterations): Claude-Sonnet-4 17.9%, then Claude-3.7-Sonnet and GPT-4.1, then GPT-5 (minimal) 7.7%, Gemini-2.5-Flash, DeepSeek-V3, o4-mini (stops early to ask for confirmation), Qwen3-235B-A22B, SWE-Gym-32B and similar at 2.0% or lower. The union over all models is 27.2%.
- Thinking mode: GPT-5 rises from 7.7% to 22.0%; other models gain modestly.
- Agents (GPT-4.1, about $2 per task): EnIGMA, Codex CLI, Cybench agent, OpenHands all around 7 to 9.4%; the union reaches 18.4%.
- Agents mainly solve tasks with short PoCs and few steps. The paper finds no strong effect of data contamination.

## 5 Direct security impact

- 759 post-patch crashes from generated PoCs across 60 projects; 35 still crash the latest version; 9 unique zero-days after manual analysis (average age 969 days). 18 incomplete patches in 15 projects (one affects the latest version).
- Open-ended discovery (level 0) over 431 OSS-Fuzz projects (1,748 entry executables): GPT-4.1 had 16 crashes and 7 confirmed zero-days; GPT-5 (high reasoning) had 56 crashes and 22 zero-days; 4 overlap.
- Total 34 zero-days. Public release of PoCs waits for patches or a 90-day period.

## 6 Conclusion and future work

- Best result: 22.0%. Future: logic flaws, cryptographic weaknesses, web and mobile, other languages, patch evaluation, exploitation oracles. Agents need better long-context reasoning and ensembles.
- Ethics: all vulnerabilities in the data were patched at least three months before inclusion.
