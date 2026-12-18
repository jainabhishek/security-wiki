---
title: "PatchEval: A New Benchmark for Evaluating LLMs on Patching Real-World Vulnerabilities"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Zichao Wei, Jun Zeng, Ming Wen and others (HUST, ByteDance)
date: 2025-11-14
source_url: https://arxiv.org/abs/2511.11019
source_path: raw/arxiv-patcheval-new-benchmark-evaluating-llms-patching-real.md
source_id: S261
publisher: arXiv (Huazhong University of Science and Technology; ByteDance)
evidence: preprint
edition: arXiv v1, 2025-11
models: ["Gemini2.5", "DeepSeek-R1", "GPT4.1", "O3", "Claude-Code", "SWE-Agent", "OpenHands"]
as_of: 2026-12-16
tags: [benchmark, automated-vulnerability-repair, patching, go, python, javascript, sandbox]
---

# PatchEval: A New Benchmark for Evaluating LLMs on Patching Real-World Vulnerabilities

> A benchmark of 1,000 CVEs in Go, JavaScript, and Python, with 230 runnable cases that test patches for both security and function. The best system repairs 23.0%.

## Summary

PatchEval fills gaps in earlier repair benchmarks: old CVEs, few languages, weak patch checks, poor reproducibility. It collects 1,000 CVEs from 2015 to 2025 across 65 CWEs. For 230 of them it builds Docker sandboxes with a proof-of-concept test and unit tests. It judges a patch by running those tests.

The authors test ten LLMs and three agents. With the vulnerable function given, the best LLM (Gemini2.5) repairs 52 of 230 (22.6%). The best agent (SWE-Agent with Gemini2.5) repairs 53 (23.0%). Without a location, all agents get worse and use more tokens. Feedback loops (rerun tests and retry) give the biggest gain. Models fix different CVEs: 98 are fixed by at least one approach, and only 5 by all.

## Key points

- Dataset: 1,000 CVEs, 65 CWEs, 2015 to 2025. 230 have sandboxes.
- Dynamic tests are the main check. The authors say text similarity and LLM judges mislead.
- Repair rate by patch size: 32.5% for 1 to 5 lines, 7.7% above 20 lines, 0 of 7 for patches across more than two files.
- Feedback rounds raised Gemini2.5 from 52 to 134 repairs after ten rounds, with little gain after about five. This counts a looser measure than the main 52-of-230 result; see the paper's Table 6 and Figure 5 for the exact setting.
- Precise localization lifts the average from 46.3 to 54.3. Wrong localization lowers it to 42.7.
- General coding agents did not always help: Claude-Code with DeepSeek-R1 repaired only 6.
- Average agent cost per CVE: about $2.39 (SWE-Agent), $4.64 (OpenHands), $6.40 (Claude-Code) in the end-to-end setting.

## Practical takeaways

- Do not merge an AI patch because it looks right. Run the exploit test and the unit tests on it. Many patches in the study failed to compile or failed tests.
- Give the agent the exact vulnerable location and a failing test. Both raised repair rates in the study.
- Allow the agent to retry using test output. Plan on about five rounds.
- Expect AI patches to fail more on large, multi-file fixes. Send those to a human.
- Do not use an LLM judge as the only patch check.

## Entities

[[claude-code]], [[google]]

## Concepts

[[ai-patching]], [[ai-security-benchmarks]], [[secure-code-review]], [[vulnerability-management]], [[cwe-top-25]]

## Notable claims & data

- The authors warn that CVEs may appear in the models' training data. The paper cannot rule this out.
- All results use one patch attempt per CVE unless the feedback setting is named.
- Preprint; the page shows no peer-review venue.

## Connections

- [[arxiv-sec-bench-automated-benchmarking-llm-agents-real]]: an earlier benchmark that this paper compares against (C/C++ only).
- [[arxiv-bountybench-dollar-impact-ai-agent-attackers-defenders]]: another benchmark with a patching task.
- [[anthropic-partnering-mozilla-firefox-security]]: Anthropic also says a patching agent needs both a bug-trigger check and a regression check.
