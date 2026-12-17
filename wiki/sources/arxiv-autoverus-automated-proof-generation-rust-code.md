---
title: "AutoVerus: Automated Proof Generation for Rust Code"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Yang et al. (Microsoft Research and universities)
date: 2024-09-19
source_url: https://arxiv.org/abs/2409.13082
source_path: raw/arxiv-autoverus-automated-proof-generation-rust-code.md
source_id: S381
publisher: ACM OOPSLA 2025 / arXiv
evidence: peer-reviewed
edition: OOPSLA 2025 (arXiv v3, 2025-08-22)
models: ["GPT-4o", "GPT-4-turbo", "GPT-3.5-turbo", "DeepSeek-R1-32B"]
as_of: 2025-08-22
tags: [verus, rust, formal-verification, llm-agents, proof-generation, benchmark]
---

# AutoVerus: Automated Proof Generation for Rust Code

> An OOPSLA 2025 paper that uses a network of LLM agents plus Verus feedback to write proof annotations for Rust functions that already have specs.

## Summary

AutoVerus mimics how Verus experts work: write preliminary loop invariants, refine them, then debug using Verus error messages. Verus and a custom tool (Lynette) filter, rank, and merge candidates, and reject cheating such as editing the spec, editing the code, or adding `assume`. On Verus-Bench (150 small tasks), AutoVerus proves 137 (91.3 percent) with GPT-4o. A baseline that calls GPT-4o repeatedly proves 67 (44.7 percent) with a larger budget.

## Key points

- Verus-Bench: 150 tasks (CloverBench 11, Diffy 38, MBPP 78, Misc 23). 88 trivial tasks removed.
- Phase counts: phase 1 proves 78 tasks, phase 2 adds 22, phase 3 adds 37.
- Efficiency: 81 tasks in 30 seconds; 67 tasks need only 22 seconds or 2 LLM calls (baseline needs 458 seconds or 59 calls).
- Cost: about $37 for the suite, 8.8 LLM calls per proved task on average.
- Model results on a 30-task sample: GPT-4o 26, GPT-4-turbo 26, GPT-3.5-turbo 18, DeepSeek-R1-32B 23. Higher temperature (1.0) gave the best count.
- The authors state the spec is an input. AutoVerus does not write specs, and it works on one function at a time.

## Practical takeaways

- If you adopt Verus for Rust, an agent loop that feeds Verus errors back to the model is a working pattern for loop invariants and small lemmas.
- Reject agent output that edits the spec or the code under proof, or that adds `assume(...)`. Automate that check (the paper does it with an AST tool).
- Do not generalize from 150 small tasks to a large codebase. The authors say dependencies, spec quality, and varied proof skills are open problems.

## Entities

[[verus]], [[microsoft]], [[openai]]

## Concepts

[[ai-assisted-formal-verification]], [[rust-verification]], [[formal-verification]], [[ai-security-benchmarks]], [[specification-gap]]

## Notable claims & data

- Model scope: GPT-4o version 2024-05-13 was the default. Results are as of the paper's 2025 evaluation and use older models than the 2026 sources in this wiki.
- Paper provides a Verus-Bench benchmark and the AutoVerus implementation (Lynette tool).

## Connections

- Extended to whole crates with gates by [[arxiv-ai-approach-verified-production-cryptographic-libraries]], which names AutoVerus as prior work.
- Verus background: [[acm-verus-practical-foundation-systems-verification]] and [[verus-tutorial-reference]].
- Repository-scale benchmark: [[arxiv-vero-can-ai-agents-build-formally-verified]].
