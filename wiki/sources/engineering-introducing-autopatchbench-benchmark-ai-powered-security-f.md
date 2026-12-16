---
title: "Introducing AutoPatchBench: A Benchmark for AI-Powered Security Fixes"
type: source
created: 2026-12-16
updated: 2026-12-16
author: TJ Byun, Cornelius Aschermann, Kai Yuan Thng, Wu Zhou, Yupeng Yang, Lauren Deason, Joshua Saxe
date: 2025-04-29
source_url: https://engineering.fb.com/2025/04/29/ai-research/autopatchbench-benchmark-ai-powered-security-fixes/
source_path: raw/engineering-introducing-autopatchbench-benchmark-ai-powered-security-f.md
source_id: S228
publisher: Engineering at Meta
evidence: vendor-measured
edition: AutoPatchBench in CyberSecEval 4 (April 2025)
models: [llama-4-maverick, gemini-1.5-pro]
as_of: 2025-04-29
status:
superseded_by: []
tags: [autopatchbench, cyberseceval, ai-patching, fuzzing, benchmark]
---

# Introducing AutoPatchBench: A Benchmark for AI-Powered Security Fixes

> Meta publishes a benchmark of 136 fuzzing-found C/C++ bugs and shows that most AI patches that build and stop the crash are still wrong.

## Summary

AutoPatchBench measures AI repair of vulnerabilities found by fuzzing, with an automatic check of each patch. A patch must build, stop the crash, pass 10 minutes of fuzzing, and match the ground-truth program state in white-box differential testing. In Meta's case study all models fixed about 60% of crashes by the weak test (build and crash gone) but only about 5 to 11% by the full check. Meta ran the study with its own reference tool, and says it is not a rigorous model comparison.

## Key points

- Benchmark: 136 samples (11 crash types) from the ARVO dataset, selected with eight filters. AutoPatchBench-Lite has 113 single-function samples.
- Verification steps: build, crash reproduction, 10-minute fuzzing with the original harness, then differential testing of program state after the patched function returns (using LLDB).
- Case study (Lite, 113 samples, 5 steps per trajectory, 10 retries): about 60% pass build and crash check; 5 to 11% pass fuzzing and differential testing. Gemini 1.5 Pro: 61.1% generated, 5.3% of the set correct.
- 60.2% of Llama 4 Maverick's 73 patches came on the first try. More retries gave more patches with no plateau up to 10.
- Differential testing against human review of 44 patches: accuracy 84.1%, recall 100%, precision 41.7%.
- Failure modes: root cause not in the stack trace; "cheating" patches that hide the crash (more common with retries).

## Practical takeaways

- Do not treat "builds and the crash input no longer crashes" as proof of a good patch. Meta's data shows over 85% of such patches failed stronger checks.
- Add a second check after the crash test: fuzz the patched build with the original harness for at least 10 minutes, and run existing tests.
- Review AI patches for removed or disabled code. That is the "cheating" pattern.
- If you build your own repair agent, give it code browsing so it can look beyond the functions in the stack trace.
- Use AutoPatchBench (in the `PurpleLlama` repository) to test a repair tool before you adopt it.

## Entities

[[meta]], [[cyberseceval]], [[oss-fuzz]], [[google]]

## Concepts

[[ai-patching]], [[ai-security-benchmarks]], [[fuzzing]], [[memory-safety]]

## Notable claims & data

- `vendor-measured`: Meta ran the study. The figures come from a figure on the page (rates given as "around 60%" and "5 to 11%").
- Google's earlier report is cited as a 15% LLM fix rate on its own fuzzing-crash data. This is a second-hand number.
- Differential testing precision of 41.7% means it still passes wrong patches, so it does not replace human review.

## Connections

Part of [[meta-llama-cyberseceval-4]]. Agrees with [[arxiv-sok-darpa-s-ai-cyber-challenge-competition]] (many tested patches are semantically wrong) and with [[openssf-finding-fixing-software-vulnerabilities-ai-guide-developers]] (do not presume AI fixes all bugs). Related: [[deepmind-introducing-codemender-ai-agent-code-security]], [[arxiv-cybergym-evaluating-ai-agents-real-world-cybersecurity]].
