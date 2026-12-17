---
title: "Zoncolan: Using static analysis to prevent security issues"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Francesco Logozzo, Manuel Fahndrich, Ibrahim Mosaad, Pieter Hooimeijer (Meta)
date: 2019-08-15
source_url: https://engineering.fb.com/2019/08/15/security/zoncolan/
source_path: raw/engineering-zoncolan-static-analysis-prevent-security-issues.md
source_id: S027
publisher: Engineering at Meta
evidence: vendor-claim
edition: 2019 post (manifest notes an update on 2025-01-28); data from 2018
tags: [static-analysis, taint-analysis, abstract-interpretation, meta, hack]
---

# Zoncolan: Using static analysis to prevent security issues

> Meta's 2019 description of Zoncolan, a source-to-sink static analyzer that checks every code change and reports 1,100+ serious issues found in 2018.

## Summary

Zoncolan tracks untrusted data from sources to sinks by abstract interpretation, across all control paths, in the Hack codebase. It scans the whole codebase in under 30 minutes and runs on thousands of code changes per day before they ship. Security engineers write and tune rules from past bug reports. A rule becomes part of the main list only after a security engineer checks its early results.

Meta reports that in 2018 Zoncolan helped find and triage over 1,100 security issues at "significant" severity or higher. Of those, 46% went straight to code authors, 33% went to the security on-call before landing, and 21% were reported after landing. All numbers are Meta's own, from 2018, with no outside check.

## Key points

- Technique: abstract interpretation with control-flow and call graphs and per-function summaries. Both sides of each branch are analyzed and merged.
- Rule shape: a source and a sink. A warning has a full trace.
- Rule review: a security engineer checks each new rule's results before it runs on every change.
- Rules as documentation: a rule records an issue class and can motivate libraries that remove the class.
- Meta chooses static analysis only for classes that suit it. Other classes go to fuzzing or a separate authorization-rule detector.
- Worked example: URL built by string concatenation led to path traversal in a form action. The fix uses a URI builder.

## Practical takeaways

- Start with your own past bugs. Turn each root cause into a rule (a CodeQL or Semgrep-style query) that runs on every pull request.
- Write rules as source and sink pairs. Include the full trace in the alert so authors can fix without a security engineer.
- Have a security engineer check a new rule's first results before you make it blocking.
- Use a bug bounty or incident report as the seed for each new rule.
- Add a safe wrapper (such as a URL builder) and a rule that flags the unsafe pattern, so a class of bug disappears.
- Measure where findings are fixed: before merge by the author, at triage, or after merge. Aim to move findings earlier.
- Run a full-codebase scan in CI on a schedule, and run changed-files scans on each pull request.

## Entities

[[meta]], [[codeql]]

## Concepts

[[static-analysis]], [[secure-coding]], [[secure-by-design]], [[secure-code-review]], [[fuzzing]]

## Notable claims & data

- Whole codebase analyzed in under 30 minutes from a cold start (Meta's claim, 2019).
- 2018: over 1,100 "significant" or higher issues; 46% / 33% / 21% split.
- "Thousands of potential security issues" prevented (Meta's claim, no count).

## Connections

- [[engineering-ai-transforming-adoption-secure-default-mobile-frameworks]] shows the same idea in 2025: wrap the unsafe API, then migrate call sites.
- [[engineering-catching-bugs-before-they-land-jittesting-s]] adds LLM-made tests on top of rule-based analysis at Meta.
