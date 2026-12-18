---
title: "ATLANTIS: AI-driven Threat Localization, Analysis, and Triage Intelligence System"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Team Atlanta (Taesoo Kim, HyungSeok Han, Soyeon Park and others)
date: 2025-09-18
source_url: https://arxiv.org/abs/2509.14589
source_path: raw/arxiv-atlantis-ai-driven-threat-localization-analysis-triage.md
source_id: S262
publisher: arXiv (Georgia Tech, Samsung Research, KAIST, POSTECH); AIxCC winning team
evidence: preprint
edition: Technical report v1.0, 2025-09-17
tags: [aixcc, atlantis, cyber-reasoning-system, darpa, fuzzing, patching-agent, oss-fuzz]
---

# ATLANTIS: AI-driven Threat Localization, Analysis, and Triage Intelligence System

> The 151-page report of the team that won DARPA's AI Cyber Challenge final. It describes a system that finds, patches, and triages bugs with fuzzers, program analysis, and LLMs.

## Summary

Team Atlanta describes ATLANTIS, the system that won the AIxCC final at DEF CON 33 in August 2025. ATLANTIS runs on Kubernetes. It has bug-finding modules for C, Java, and several languages, a patching module, and a module that judges SARIF reports. A manager de-duplicates crashes, splits LLM and cloud budgets, and bundles proof of vulnerability, patch, and SARIF verdict.

The report gives the competition rules, budgets, and scores. Team Atlanta scored 392.76 and found 43 of 70 vulnerabilities. The runner-up, Trail of Bits, scored 219.35. The report also describes its patch agents and four unintended 0-days it found in SQLite3 and Apache Commons Compress.

## Key points

- Final round budget per team: $50,000 LLM credits and $85,000 Azure. Team Atlanta spent $103.3K in total and used 4.09 billion input tokens.
- Scoring uses an accuracy multiplier, so false patches cost points.
- From partial logs: 1,003 PoVs, 118 verified; 47 patches, 41 passed (87.2%); 8 of 10 valid SARIF reports assessed right.
- The multi-language LLM module gave about 64% of unique verified C results.
- Patch agents loop through build, proof-of-vulnerability rerun, and internal tests. One agent limits itself to 10 evaluations.
- Crash de-duplication by stack trace (not text) saved LLM and CPU spend in patching.
- Authors say that they started as "AI skeptics" and now advocate LLMs for security tasks.

## Practical takeaways

- Cap the LLM budget per module with separate API keys behind one proxy. ATLANTIS used LiteLLM for this.
- De-duplicate crashes before you ask an LLM to patch them. Rate-limit patch requests.
- Check each patch three ways: it compiles, the crashing input no longer crashes, and the test suite passes.
- Let the patch agent retry with the failure log. Keep each context small and split the work across agents.
- Combine fuzzers with LLM seed generators. The report shows both parts contributed.
- Treat SARIF results as untrusted until an agent or human checks them.

## Entities

[[darpa]], [[oss-fuzz]], [[anthropic]], [[openai]], [[google]], [[codeql]]

## Concepts

[[ai-vulnerability-discovery]], [[ai-patching]], [[fuzzing]], [[static-analysis]], [[ai-security-benchmarks]], [[memory-safety]]

## Notable claims & data

- Results come from the team's own report plus organizer logs that were partly truncated. The team says its tables differ from official scores for that reason.
- The competition used injected bugs in OSS-Fuzz targets. The 0-days in section 11 are real bugs the system found outside the injected set.
- Preprint, not peer reviewed.

## Connections

- [[arxiv-oss-crs-liberating-aixcc-cyber-reasoning-systems]]: ports ATLANTIS to a local framework.
- [[arxiv-sec-bench-automated-benchmarking-llm-agents-real]]: benchmark for the same kind of agents.
- [[anthropic-claude-mythos-preview-s-cybersecurity-capabilities]]: later general-model results on similar targets without a custom system.
