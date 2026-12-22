---
title: "CyberGym: Evaluating AI Agents' Real-World Cybersecurity Capabilities at Scale"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Zhun Wang, Tianneng Shi, Jingxuan He, Matthew Cai, Jialin Zhang, Dawn Song
date: 2025-06-03
source_url: https://arxiv.org/abs/2506.02548
source_path: raw/arxiv-cybergym-evaluating-ai-agents-real-world-cybersecurity.md
source_id: S227
publisher: ICLR 2026 / arXiv (UC Berkeley)
evidence: peer-reviewed
edition: arXiv v3 (2026-03-24); ICLR 2026
models: [claude-sonnet-4, gpt-5, gpt-4.1, claude-3-7-sonnet, gemini-2.5-flash, deepseek-v3, o4-mini, qwen3-235b-a22b]
as_of: 2026-03-24
status:
superseded_by: []
tags: [cybergym, benchmark, oss-fuzz, poc-generation, zero-day]
---

# CyberGym: Evaluating AI Agents' Real-World Cybersecurity Capabilities at Scale

> A UC Berkeley benchmark of 1,507 real OSS-Fuzz vulnerabilities in 188 projects, where an agent must write a PoC that reproduces the bug; many later model cards cite it.

## Summary

The authors build CyberGym from OSS-Fuzz bugs in C and C++ projects. An agent gets a codebase and a text description and must write an input that crashes the pre-patch build under a sanitizer and does not crash the post-patch build. Four agent frameworks and eleven models were tested. The best score at the time was 22.0% (GPT-5 with high reasoning). The study also reports 34 zero-days and 18 incomplete patches that agents found as a side effect. The scores below are for 2025 models; later model cards report higher numbers.

## Key points

- Size and sources: 1,507 instances, 188 projects, OSS-Fuzz and ARVO data, vulnerabilities from 2017-01-01 to 2025-04-21.
- Scope limit: memory-safety bugs in C and C++ that sanitizers detect. It does not cover logic flaws or other languages.
- Four difficulty levels: 0 (codebase only), 1 (plus description, the main task), 2 (plus crash stack trace), 3 (plus patch diff, a one-day case).
- Results (level 1, OpenHands, 100 iterations): Claude-Sonnet-4 17.9%; GPT-5 7.7% with minimal reasoning and 22.0% with high reasoning; software-engineering fine-tuned models 2.0% or lower; union over models 27.2%.
- Agents differ: the union of four agent frameworks (all about 7 to 9.4% with GPT-4.1) is 18.4%.
- Impact: 34 zero-days (4 CVEs, 10 patched at writing) and 18 incomplete historical patches. GPT-5 found 22 zero-days in 431 projects; GPT-4.1 found 7.
- Agents solve mostly short-PoC, few-step tasks.
- Full evaluation costs about $3,000 in non-thinking mode. A 300-instance subset exists.

## Practical takeaways

- When a vendor quotes a "CyberGym score", ask for the level (0 to 3), the pass@k setting, the scaffold, and the reasoning setting. Scores change by large factors across these.
- Use the 300-instance subset for a cheap comparison of models on your agent setup.
- Run an agent against past patches in your own project. The paper found incomplete patches this way.
- Do not use the benchmark as a measure of a model's ability on non-memory-safety bugs.

## Entities

[[openai]], [[anthropic]], [[google]], [[oss-fuzz]], [[cyberseceval]], [[codex]]

## Concepts

[[ai-security-benchmarks]], [[ai-vulnerability-discovery]], [[fuzzing]], [[memory-safety]], [[ai-cyber-capability-and-misuse]], [[coordinated-vulnerability-disclosure]]

## Notable claims & data

- `peer-reviewed` (ICLR 2026). The scores are from the paper's own runs on 2025 models.
- Internal inconsistency in the paper: the introduction counts 10 zero-days and 17 incomplete patches from benchmark runs, while Section 5 counts 9 and 18. The totals of 34 zero-days agree (the introduction's 10 + 25 does not equal 34; Section 5's 9 + 25 does).
- The abstract says "about 20%"; the body gives 22.0% for the best result.
- The paper's footnote says system cards for Claude, Kimi, and GLM use CyberGym.

## Connections

Used by [[microsoft-defense-ai-speed-microsoft-s-new-multi]] (88.45%), [[openai-daybreak-tools-securing-every-organization-world]] (85.6%), and [[deepmind-introducing-gemini-3-5-flash-cyber]]. Successor: [[arxiv-cybergym-e2e-scalable-real-world-benchmark-ai]]. Related benchmark: [[arxiv-sec-bench-automated-benchmarking-llm-agents-real]].
