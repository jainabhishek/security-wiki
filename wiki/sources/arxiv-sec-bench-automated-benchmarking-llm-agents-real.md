---
title: "SEC-bench: Automated Benchmarking of LLM Agents on Real-World Software Security Tasks"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Hwiwon Lee, Ziqi Zhang, Hanxiao Lu, Lingming Zhang
date: 2025-06-13
source_url: https://arxiv.org/abs/2506.11791
source_path: raw/arxiv-sec-bench-automated-benchmarking-llm-agents-real.md
source_id: S263
publisher: arXiv; NeurIPS 2025 (University of Illinois Urbana-Champaign, Purdue)
evidence: peer-reviewed
edition: arXiv v2 (2025-10-22), NeurIPS 2025 format
models: ["Claude 3.7 Sonnet", "GPT-4o", "o3-mini"]
as_of: 2026-12-16
tags: [benchmark, poc-generation, patching, sanitizer, c-cpp, swe-agent, openhands]
---

# SEC-bench: Automated Benchmarking of LLM Agents on Real-World Software Security Tasks

> A framework that builds verified C/C++ vulnerability tasks automatically, then measures coding agents on writing exploits and patches. Best scores: 18.0% and 34.0%.

## Summary

SEC-bench turns public CVE reports into runnable tasks. Builder, exploiter, and fixer agents reproduce each bug in Docker. A memory-safety sanitizer is the judge: a PoC must trigger the expected report, and a patch must compile and remove it. Two authors then checked every instance by hand. The result is 200 verified CVEs at $0.87 per instance.

On these tasks, coding agents score far below their SWE-bench level. The best full-dataset results are 18.0% for PoC generation and 34.0% for patching. The paper reports no sign of data contamination.

## Key points

- Scope: C/C++ memory-safety bugs that sanitizers can confirm.
- Pipeline success rates: build 81.7%, exploit 39.4%, fix 69.2%.
- Multi-agent verifier beat a single agent: 26.0% against 14.0%.
- Patching, 80 instances, Claude 3.7 Sonnet: SWE-agent 33.8%, OpenHands 31.2%, Aider 20.0%.
- Failures: patches that do not compile, wrong root cause, patch too large or badly formatted, token budget gone.
- PoC writing fails on byte-level payloads, with agents rarely using a debugger.
- Variation between runs: standard deviation 7.9 points across five runs.

## Practical takeaways

- Use sanitizer builds (ASan, UBSan) and a crashing input as your pass or fail check for AI bug reports and AI patches.
- Give a patching agent the sanitizer stack trace and the failing input. The benchmark gives both.
- Keep AI patches small. The largest failures were oversized patches.
- Expect poor exploit-writing results from agents of this period; do not rely on them for exploit proofs.
- Run an agent several times on the same task. Results vary.

## Entities

[[openai]], [[anthropic]], [[oss-fuzz]], [[darpa]]

## Concepts

[[ai-security-benchmarks]], [[ai-patching]], [[ai-vulnerability-discovery]], [[memory-safety]], [[fuzzing]]

## Notable claims & data

- Results are for 2025 models and agents. Later models (see [[anthropic-claude-mythos-preview-s-cybersecurity-capabilities]]) report much higher exploit results on other tests.
- The paper header names NeurIPS 2025. The arXiv page shows no acceptance note, so the evidence label rests on that header.

## Connections

- [[arxiv-patcheval-new-benchmark-evaluating-llms-patching-real]]: compares itself with SEC-bench as a C/C++-only benchmark.
- [[arxiv-oss-crs-liberating-aixcc-cyber-reasoning-systems]]: cites SEC-bench as a benchmark for security agents.
- [[arxiv-bountybench-dollar-impact-ai-agent-attackers-defenders]]: another real-world security benchmark.
