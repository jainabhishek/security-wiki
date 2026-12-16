---
title: "AI Cyber Challenge marks pivotal inflection point for cyber defense"
type: source
created: 2026-12-16
updated: 2026-12-16
author: DARPA
date: 2025-08-08
source_url: https://www.darpa.mil/news/2025/aixcc-results
source_path: raw/darpa-ai-cyber-challenge-marks-pivotal-inflection-point.md
source_id: S226
publisher: DARPA
evidence: standard
edition: AIxCC final results, DEF CON 2025
models: []
as_of:
status:
superseded_by: []
tags: [aixcc, darpa, cyber-reasoning-system, results, open-source]
---

# AI Cyber Challenge marks pivotal inflection point for cyber defense

> DARPA's official results for the AI Cyber Challenge final: Team Atlanta won, and the systems found 54 of 63 synthetic bugs and patched 43.

## Summary

DARPA reports the August 2025 AIxCC final. Seven teams ran autonomous cyber reasoning systems on challenges built from real open-source code. DARPA states the headline numbers: 86% of synthetic bugs found, 68% of those patched, and about $152 per task. All seven systems are to be released as open source. The label `standard` here means government-published information, not a technical standard.

## Key points

- Winners: Team Atlanta ($4 million), Trail of Bits ($3 million), Theori ($1.5 million).
- Final round: 54 million lines of code. 54 of 63 synthetic vulnerabilities found (86%) and 43 patched (68% of found).
- Real bugs: 18 non-synthetic vulnerabilities (6 in C, 12 in Java) and 11 patches for real vulnerabilities, under responsible disclosure.
- Cost and speed: about $152 per task; patches in about 45 minutes on average.
- Progress from the 2024 semifinal: find rate from 37% to 86%, patch rate from 25% to 68%.
- Anthropic, Google, and OpenAI gave $350,000 each in LLM credits ($50,000 per team). Microsoft and OpenSSF gave expertise.
- DARPA and ARPA-H add $1.4 million in prizes for integration into real critical-infrastructure software.
- Editor's note: DARPA corrected the number of synthetic vulnerabilities from 70 to 63.

## Practical takeaways

- Four of the seven systems were open-sourced on 2025-08-08 (archive.aicyberchallenge.com). Review them if you want to test an in-house cyber reasoning system.
- Use the $152-per-task figure only as a rough scale. It covers competition tasks, not your codebase.
- Treat synthetic-bug rates as an upper bound for real-world rates. The challenges were built to be solvable and checkable.

## Entities

[[darpa]], [[anthropic]], [[google]], [[openai]], [[microsoft]], [[openssf]]

## Concepts

[[ai-vulnerability-discovery]], [[ai-patching]], [[ai-security-benchmarks]], [[coordinated-vulnerability-disclosure]]

## Notable claims & data

- The page counts 63 synthetic vulnerabilities after a correction. Earlier press copies may say 70.
- The finding rate (86%) is for synthetic bugs. For the 18 real bugs, the page gives counts only.
- The page names only the top three team prizes: $4 million, $3 million, $1.5 million. [[microsoft-3-lessons-frontier-ai-vulnerability-research]] gives Team Atlanta a "total award of $6 million"; the two sources do not explain the gap (the $1.4 million integration prizes and the semifinal prize may explain part of it).

## Connections

The independent analysis is [[arxiv-sok-darpa-s-ai-cyber-challenge-competition]] (final scores, patch correctness, failure causes). Open-source follow-up: [[arxiv-oss-crs-liberating-aixcc-cyber-reasoning-systems]]. Team Atlanta members later built MDASH: [[microsoft-defense-ai-speed-microsoft-s-new-multi]].
