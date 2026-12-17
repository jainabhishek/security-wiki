---
title: CodeShield (Insecure Code Detector) in Purple Llama
type: source
created: 2026-12-16
updated: 2026-12-16
author: Meta
date: undated
source_url: https://github.com/meta-llama/PurpleLlama/tree/main/CodeShield
source_path: raw/meta-codeshield-purple-llama.md
source_id: S211
publisher: Meta (GitHub, PurpleLlama)
evidence: docs
edition: PurpleLlama main branch, read 2026-12-16
tags: [codeshield, static-analysis, ai-generated-code, purple-llama, meta]
---

# CodeShield (Insecure Code Detector) in Purple Llama

> The README of Meta's CodeShield, a filter that runs static analysis on LLM-generated code before the code reaches a user or a build.

## Summary

CodeShield scans code that an LLM produces and can block it, or add a warning. It relies on the Insecure Code Detector (ICD), a set of static analysis tools. Meta says ICD covers 7 languages and more than 50 CWEs. The scan has two layers: a quick pattern check, then a deeper check for suspicious content. Meta reports that over 98% of production traffic needs no deep check, about 99% of requests finish in 70 ms, and the p90 for the rest is 450 ms. The README points to Meta's CyberSecEval study as the reason for the tool. This page has no detection accuracy figures. The README does not say which rule sets or tools ICD runs.

## Key points

- Purpose: stop insecure LLM-generated code before it reaches production.
- Engine: ICD static analysis, 7 languages, more than 50 CWEs (Meta's count).
- Two-layer scan for speed. Meta reports a p90 of 450 ms for the deep path.
- Output options: block, warn, or let benign code through faster.
- It flags code hygiene issues as well as directly exploitable bugs.
- Motivation: the CyberSecEval study found that code models often produce insecure code.
- The README gives no precision or recall figures.

## Practical takeaways

- Put a static analysis scan between the model and the user or build for any AI feature that returns code. Block high-severity matches and warn on the rest.
- Keep your normal CI scanner (CodeQL, Semgrep-style rules) as well. CodeShield checks model output at generation time and does not replace a scan of the merged code.
- Measure false positives on your own code before you set it to block.
- Check language coverage. A language outside the 7 gets no scan.

## Entities

[[meta]], [[llamafirewall]], [[cyberseceval]], [[codeql]]

## Concepts

[[static-analysis]], [[ai-generated-code-risks]], [[secure-coding]], [[coding-agent-security]]

## Notable claims & data

- Meta reports 7 languages and 50+ CWEs here. The LlamaFirewall docs say CodeShield supports eight languages. The two Meta pages disagree.
- Meta reports 98%+ benign traffic and a 70 ms typical latency. The LlamaFirewall docs report about 90% resolved in the first tier and under 70 ms. These describe Meta's internal traffic and cannot be checked from outside.

## Connections

- Runs as the `CODE_SHIELD` scanner in [[meta-llama-llamafirewall-documentation]] and [[arxiv-llamafirewall-open-source-guardrail-system-building-secure]].
- Built on findings from [[meta-llama-cyberseceval-4]] and its earlier editions.
- Related to the code security results in [[arxiv-asleep-keyboard-assessing-security-github-copilot-s]].
