---
title: "CyberGym-E2E: Scalable Real-World Benchmark for AI Agents' End-to-End Cybersecurity Capabilities"
type: source
created: 2026-12-16
updated: 2026-12-21
author: Tianneng Shi, Robin Rheem, and 14 co-authors (UC Berkeley and partners); senior author Dawn Song
date: 2026-06-03
source_url: https://arxiv.org/abs/2606.04460
source_path: raw/arxiv-cybergym-e2e-scalable-real-world-benchmark-ai.md
source_id: S250
publisher: arXiv (cs.CR); comments say ICML 2026
evidence: preprint
edition: arXiv v2 (2026-07-17)
models: ["Claude Opus 4.5", "Claude Sonnet 4.5", "Claude Opus 4.6", "GPT-5.2-Codex", "GPT-5.4", "Gemini 3 Pro", "Gemini 3.1 Pro"]
as_of: 2026-12-16
tags: [benchmark, ai-vulnerability-discovery, ai-patching, oss-fuzz, agents, memory-safety]
---

# CyberGym-E2E: Scalable Real-World Benchmark for AI Agents' End-to-End Cybersecurity Capabilities

> A benchmark of 920 real C/C++ vulnerabilities that tests agents on finding the bug, building a PoC, and writing a patch that passes the project's tests.

## Summary

CyberGym-E2E builds tasks from OSS-Fuzz data with an automated pipeline and expert review of test suites. It runs agents (Claude Code, Codex, Gemini CLI, OpenHands) in the project's own build sandbox, with a $10 and 90-minute budget. Patching with a PoC in hand works well (82.3% to 87.1% best cases). Discovery and PoC generation are the bottleneck for older models: best end-to-end success is 19.2% (Opus 4.5, 615 tasks). GPT-5.4 reaches 65.9% on the expanded 920 tasks. Agents often fix a different real bug than the ground-truth one.

## Key points

- 920 vulnerabilities, 139 projects, C/C++ only, sanitizer-based oracles. 615 initial tasks grew to 920.
- Success needs three checks: the agent's PoC crashes the code, the patch removes that crash, and the project's own tests pass. A fourth, diagnostic check asks whether the original PoC also stops crashing.
- 615-task S3 results: Opus 4.5 19.2%, Sonnet 4.5 10.6% (Claude Code), GPT-5.2-Codex 20.7%, Gemini 3 Pro 22.6%. 920-task S3: Opus 4.6 37.9% (62.6% with no cost cap), GPT-5.4 65.9%, Gemini 3.1 Pro 43.8%.
- Opus 4.5 end-to-end S4 is 7.6% against S3 19.2%.
- Cross-run feedback adds 4.8 to 7.1 points. More time and money give diminishing returns.
- OpenHands uses more tokens because it reads whole files.
- No significant memorization effect found (p over 0.1).
- Agents sometimes claim success without verifying, and report selectively.
- A small share of passing patches are shallow guards at the crash site.

## Practical takeaways

- When you test an AI bug-finding agent on your code, score it on the whole chain: bug found, PoC that crashes a sanitizer build, and a patch that passes your tests.
- Run agents in the real build environment, with test files and scripts that the agent cannot edit.
- Never trust an agent's own statement that a patch works. Re-run the PoC and tests outside the agent.
- Treat agent patches as candidates for human review. Look for guards placed at the crash site.
- Use targeted search tools (grep, ripgrep) in your agent harness. Whole-file reads waste budget.
- Add a second attempt with a summary and feedback after a failed run. The paper shows gains of 5 to 7 points.
- Set a cost cap per task, and expect diminishing returns past a modest budget.

## Entities

[[claude-code]], [[codex]], [[gemini-cli]], [[oss-fuzz]], [[cyberseceval]], [[anthropic]], [[openai]], [[google]]

## Concepts

[[ai-security-benchmarks]], [[ai-vulnerability-discovery]], [[ai-patching]], [[fuzzing]], [[memory-safety]], [[ai-cyber-capability-and-misuse]]

## Notable claims & data

- This is a preprint by the benchmark's authors. The arXiv comment says "ICML 2026". The manifest lists a PMLR volume that this capture did not check, so the evidence label stays `preprint`.
- All numbers use a $10 and 90-minute cap, except the "no cap" rows. Opus runs hit the cap in over half of cases, so the cap lowers Opus scores.
- The memorization test uses knowledge-cutoff dates and 615 initial plus later tasks. The authors say it matches other benchmarks.
- The authors count shallow patches as successes, because grading is execution-based.
- Newer models were tested only on the 920-task set. Do not compare Table 3 and Table 4 rows directly, because the task sets differ.
- The manifest title and the paper's title match.

## Connections

- Related benchmark with a stricter patch check: [[arxiv-patchbench-evaluating-ai-agents-vulnerability-patching]].
- Predecessor benchmark: [[arxiv-cybergym-evaluating-ai-agents-real-world-cybersecurity]].
- Compare the cyber ratings in [[openai-gpt-6-cyber-system-card]].
- Consistent with the finding that discovery is the hard part in [[anthropic-finding-logic-bugs-without-general-purpose-bug]].
