---
title: "SoK: DARPA's AI Cyber Challenge (AIxCC): Competition Design, Architectures, and Lessons Learned"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Cen Zhang, Taesoo Kim, and 19 others
date: 2026-02-07
source_url: https://arxiv.org/abs/2602.07666
source_path: raw/arxiv-sok-darpa-s-ai-cyber-challenge-competition.md
source_id: S222
publisher: USENIX Security 2026 / arXiv (Georgia Tech Team Atlanta and others)
evidence: peer-reviewed
edition: arXiv v5 (2026-08-02); USENIX Security 2026
models: []
as_of:
status:
superseded_by: []
tags: [aixcc, darpa, cyber-reasoning-system, ai-patching, fuzzing, sok]
---

# SoK: DARPA's AI Cyber Challenge (AIxCC)

> The first systematic study of the AIxCC final: how the contest was scored, how seven systems were built, and what the results show about AI bug finding and patching.

## Summary

The authors (mostly from Team Atlanta, the winner) study the August 2025 AIxCC final. Seven teams ran fully autonomous systems for about 143 hours on 53 challenge projects in C and Java. The paper reports score breakdowns, runs its own baselines (parallel fuzzing and two patch agents), and lists nine key findings. Its main result: stability, engineering, and strategy decided the ranking at least as much as technique. The paper states that it is not an official DARPA statement.

## Key points

- Setup: 48 scored projects from 24 OSS-Fuzz repositories, 63 injected vulnerabilities (40 C, 23 Java, 34 CWE types), mostly synthetic to avoid training-data leaks. Each team had $85K cloud and $50K LLM credit.
- Scores: Team Atlanta 392.8, Trail of Bits 219.4, Theori 210.7, Fuzzing Brain 153.7, Shellphish 135.9, 42-b3yond-6ug 105.0, Lacrosse 9.6.
- Stability caused most of the gap: crashes, disk exhaustion (wireshark needed about 1 TB), and a submission bug cost teams points. An accuracy multiplier moved Theori below Trail of Bits.
- A plain parallel-fuzzing baseline solves 54% of the vulnerabilities (75% in C, 17% in Java). Six systems solved bugs that the baseline missed; the authors credit LLM components, mainly for diff-directed (delta) and constraint-heavy cases.
- Patches: two baseline agents (MultiRetrieval, Claude Code) wrote patches that pass automatic checks but are semantically wrong: Claude Code 20 of 53 (37.7%), MultiRetrieval 26 of 57 (45.6%). The paper's Key Finding 6 rounds this to 38 to 46%. The high-accuracy contest systems have 16 to 21% semantic incorrectness (Key Finding 7). Wrong patches often hide the crash instead of fixing the root cause.
- Seven Java bugs were never patched (infinite loops, ReDoS, JVM crash). Patch pipelines depend on crash stack traces.
- 91 of 99 bundles of linked findings were correct. 25 real 0-days found in 10 projects; 12 patched.
- About 94% of LLM spend went to Anthropic and OpenAI.

## Practical takeaways

- Do not accept an AI patch because tests and the sanitizer pass. Review it for root cause. About 4 in 10 baseline patches that passed checks were wrong.
- Run a plain fuzzing baseline first. Add LLM tools for diff-based scans on pull requests, where the paper shows the clearest gain.
- Invest in the pipeline: reproducible builds, sanitizers, crash deduplication, disk and memory limits. The paper shows these decided more results than model choice.
- Score your own AI tools on accuracy as well as volume. Low-accuracy submissions cost the most points in the contest.
- Treat timeouts and infinite loops as hard cases for both fuzzers and AI patchers.
- Use SARIF as the exchange format for scanner alerts, and let the AI judge each alert as valid or invalid.

## Entities

[[darpa]], [[microsoft]], [[openai]], [[anthropic]], [[google]], [[openssf]], [[oss-fuzz]], [[claude-code]], [[codeql]]

## Concepts

[[ai-vulnerability-discovery]], [[ai-patching]], [[fuzzing]], [[ai-security-benchmarks]], [[static-analysis]], [[vulnerability-management]]

## Notable claims & data

- `peer-reviewed` (USENIX Security 2026). The authors include members of the winning team and say the results are their own analysis, not DARPA's.
- The authors call their fuzzing and patch annotations approximations and lower bounds. They did not run an ablation study.
- Only three of the seven finalist teams confirmed the paper's taxonomy.
- Many CPVs are synthetic, so rates may differ on real-world bugs.

## Connections

Compare DARPA's own summary in [[darpa-ai-cyber-challenge-marks-pivotal-inflection-point]]. Open-source follow-up: [[arxiv-oss-crs-liberating-aixcc-cyber-reasoning-systems]]. Team Atlanta's lessons feed [[microsoft-defense-ai-speed-microsoft-s-new-multi]] and [[microsoft-3-lessons-frontier-ai-vulnerability-research]]. Benchmarks in the same area: [[arxiv-cybergym-evaluating-ai-agents-real-world-cybersecurity]].
