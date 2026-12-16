---
title: "Defense at AI speed: Microsoft's new multi-model agentic security system tops leading industry benchmark (MDASH)"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Taesoo Kim
date: 2026-05-12
source_url: https://www.microsoft.com/en-us/security/blog/2026/05/12/defense-at-ai-speed-microsofts-new-multi-model-agentic-security-system-tops-leading-industry-benchmark/
source_path: raw/microsoft-defense-ai-speed-microsoft-s-new-multi.md
source_id: S220
publisher: Microsoft Security Blog
evidence: vendor-measured
edition: MDASH limited private preview, May 2026
models: []
as_of:
status:
superseded_by: []
tags: [mdash, ai-vulnerability-discovery, windows, cybergym, multi-agent]
---

# Defense at AI speed: Microsoft's new multi-model agentic security system (MDASH)

> Microsoft introduces MDASH, a harness of more than 100 agents that finds, debates, and proves bugs, and reports 16 Windows CVEs and a CyberGym score of 88.45%.

## Summary

Microsoft's Autonomous Code Security team describes MDASH, a pipeline with five stages (prepare, scan, validate, dedupe, prove) run by specialized agents over several models. Microsoft reports 16 CVEs in the 12 May 2026 Patch Tuesday, recall on five years of internal cases, a planted-bug test, and the top CyberGym score on the public leaderboard. It argues that the harness, not the model, creates the value.

## Key points

- Stages: prepare, scan (auditor agents), validate (debater agents argue reachability), dedupe, prove (build triggering inputs, for example with ASan).
- Ensemble: a heavy frontier model, distilled models as cheap debaters, and a second frontier model as independent check. Disagreement counts as a signal.
- Plugins add domain facts (kernel lock rules, IPC boundaries) and can use a CodeQL database.
- Private test: 21 of 21 planted bugs found, zero false positives, on a driver never published (so not in model training data).
- Historical recall: 96% of 28 MSRC cases in `clfs.sys`; 100% of 7 in `tcpip.sys`. Microsoft says these are retrospective on a finite set.
- CyberGym: 88.45% of 1,507 tasks versus 83.1% for the next entry, with generally available models and the level 1 setup.
- The 16 CVEs include Critical RCE in `tcpip.sys` (CVE-2026-33827), `ikeext.dll` (CVE-2026-33824), `netlogon.dll` (CVE-2026-41089), and `dnsapi.dll` (CVE-2026-41096). Ten are kernel-mode, six are user-mode.
- Single-model scans missed bugs that need cross-file comparison with a correct copy of the same pattern, and ownership tracking across branches.

## Practical takeaways

- Do not buy or build a scanner by model name. Ask how it validates, deduplicates, and proves findings, and how it swaps models.
- Build a debate step: one agent argues the bug is real, another tries to refute it. Keep only findings that survive.
- Require a proof for each finding: a failing test, a sanitizer crash (ASan), or a triggering input.
- Test any scanner on private code with known planted bugs, so model training data cannot explain the result.
- Write domain plugins or rules for your own invariants (locking, ownership, trust boundaries).
- Look for "one site differs from the other sites" bugs. Ask reviewers and tools to compare a call site with similar correct call sites.

## Entities

[[microsoft]], [[darpa]], [[codeql]], [[oss-fuzz]], [[mitre]]

## Concepts

[[ai-vulnerability-discovery]], [[ai-security-benchmarks]], [[fuzzing]], [[memory-safety]], [[static-analysis]], [[vulnerability-management]]

## Notable claims & data

- `vendor-measured`: the CyberGym score and the planted-bug test are Microsoft's runs. The leaderboard and the test driver are public or private respectively, so only the CyberGym score can be cross-checked.
- Microsoft states the MSRC recall numbers are retrospective on internal code and do not predict future rates.
- The post calls the DARPA AIxCC a $29.5 million challenge; [[microsoft-3-lessons-frontier-ai-vulnerability-research]] gives Team Atlanta a $6 million award. These describe different amounts (competition total versus one team's prize).

## Connections

Followed by [[microsoft-3-lessons-frontier-ai-vulnerability-research]] (October 2026 results). Built on lessons from [[arxiv-sok-darpa-s-ai-cyber-challenge-competition]] and [[darpa-ai-cyber-challenge-marks-pivotal-inflection-point]]. Benchmark: [[arxiv-cybergym-evaluating-ai-agents-real-world-cybersecurity]].
