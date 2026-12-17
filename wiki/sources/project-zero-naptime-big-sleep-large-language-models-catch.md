---
title: "From Naptime to Big Sleep: Using Large Language Models To Catch Vulnerabilities In Real-World Code"
type: source
created: 2026-12-16
updated: 2026-12-16
author: The Big Sleep team (Google Project Zero and Google DeepMind)
date: 2024-11-01
source_url: https://projectzero.google/2024/10/from-naptime-to-big-sleep.html
source_path: raw/project-zero-naptime-big-sleep-large-language-models-catch.md
source_id: S265
publisher: Google Project Zero and DeepMind
evidence: vendor-claim
edition: Big Sleep, October 2024 result
models: ["Gemini 1.5 Pro"]
as_of: 2026-12-16
tags: [big-sleep, project-zero, sqlite, variant-analysis, fuzzing, gemini]
---

# From Naptime to Big Sleep: Using Large Language Models To Catch Vulnerabilities In Real-World Code

> Google reports the first real bug its Big Sleep agent found: an exploitable stack buffer underflow in SQLite, found by variant analysis and missed by fuzzers.

## Summary

Big Sleep grew out of Project Naptime. The agent gets a recent SQLite commit (message and diff) and looks in the current code for a similar bug that was not fixed. It found a stack buffer underflow in `seriesBestIndex`. A sentinel value (-1, for ROWID) reached an array index. The SQLite developers fixed it the day it was reported, before a release.

The team tried to find the same bug with AFL. After 150 CPU-hours, AFL found nothing. The OSS-Fuzz harness does not enable the affected `generate_series` extension. The authors call the work experimental and say a fuzzer built for the target would likely do as well.

## Key points

- Approach: variant analysis. A past fix gives the model a concrete lead.
- Cause: a sentinel `-1` in an index field. A debug assertion hid the bug in debug builds but a release build lacks it.
- Reproduction: `SELECT * FROM generate_series(1,10,1) WHERE ROWID = 1;`.
- Run used Gemini 1.5 Pro with debugger and code-browser tools.
- Cited statistic: over 40% of 0-days exploited in the wild in 2022 were variants of earlier bugs.
- Fuzzing missed it because of harness configuration: the OSS-Fuzz build omits the extension.

## Practical takeaways

- Give your AI reviewer each security fix as a seed. Ask it to find other places with the same mistake.
- Build fuzz harnesses with all extensions and features enabled. A missing feature in the harness hides bugs.
- Test release builds, not only debug builds. Assertions can hide a bug that exists in release code.
- Treat sentinel values (such as -1) stored in index fields as a risk to review.
- Give the agent a debugger and a code browser so that it can confirm a crash.

## Entities

[[project-zero]], [[big-sleep]], [[google-deepmind]], [[google]], [[oss-fuzz]], [[cyberseceval]], [[meta]]

## Concepts

[[ai-vulnerability-discovery]], [[fuzzing]], [[memory-safety]], [[secure-code-review]], [[ai-security-benchmarks]]

## Notable claims & data

- Google claims this is the first public example of an AI agent finding a new exploitable memory-safety bug in widely used software. The authors cannot rule out earlier private cases.
- Results are from 2024 with Gemini 1.5 Pro. Later work reports much larger results.

## Connections

- [[arxiv-atlantis-ai-driven-threat-localization-analysis-triage]]: the post says Team Atlanta's earlier SQLite find inspired the target.
- [[anthropic-llm-discovered-0-days]]: also uses code history to find unpatched sibling bugs.
- [[google-codemender-overview]]: Google's later system that also fixes bugs.
