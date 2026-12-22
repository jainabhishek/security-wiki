---
title: "Catching Bugs Before They Land: JiTTesting's Human-on-the-Loop Approach at Full Scale"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Sreeja Thummala, Sophie Zeng, Mark Harman, Weini Liu, Eric Liu (Meta)
date: 2026-10-29
source_url: https://engineering.fb.com/2026/10/29/security/catching-bugs-before-they-land-jittestings-human-on-the-loop-approach-at-full-scale/
source_path: raw/engineering-catching-bugs-before-they-land-jittesting-s.md
source_id: S015
publisher: Engineering at Meta
evidence: vendor-claim
tags: [meta, jittests, test-generation, mutation-testing, llm-as-judge, human-on-the-loop]
---

# Catching Bugs Before They Land: JiTTesting's Human-on-the-Loop Approach at Full Scale

> Meta reports that LLM-generated tests that are meant to fail on risky diffs caught 74 serious privacy bugs before release in the first half of 2026.

## Summary

Catching JiTTests generate a test for each risky code change. The test fails when the change alters behavior in a way that looks like a bug. Two workflows make the tests: one infers the intent of the change and builds mutants from its risks, and one treats the whole diff as a mutant. An ensemble of LLM judges and a deterministic rule engine (RubFake) rank the failures. The system contacts a human engineer only for highly ranked failures.

Meta reports 589 engaged engineers, a 60% true-positive rate, 74 serious privacy bugs caught in the first half of 2026, and a 20% drop in privacy SEVs in that period. The blog gives no baseline for the 20% and no method for the 60%. The method is in a paper that this capture did not read.

## Key points

- Tests are generated per diff and run before landing. They are meant to fail.
- Targets: diffs from the previous day judged risky by a Diff Risk Score-like model. Runs overnight on spare capacity.
- Weak catches (possible false positives) are ranked by an LLM-as-Judge ensemble plus RubFake rules.
- Human-on-the-loop: engineers set criteria and review aggregate results.
- Meta says engineers confirm only whether a behavior change was intended.

## Practical takeaways

- Use tests that show a behavior change, not only review comments. A failing test is easier to check than a claim in prose.
- Aim generated tests at risky changes first: auth, privacy, data access, and money paths.
- Filter generated-test failures with a deterministic rule step before any human sees them. Do not rely on an LLM judge alone.
- Measure the true-positive rate by asking engineers to label a sample of alerts. Meta reports 60% from its own engineer feedback.
- Review outcomes in aggregate (for example, weekly), and change the criteria, instead of reading every generated test.
- A 20-to-200-person company can try the idea on a small scale: run an LLM-made mutant test on pull requests that touch security code.

## Entities

[[meta]]

## Concepts

[[secure-code-review]], [[ai-vulnerability-discovery]], [[static-analysis]], [[ai-security-benchmarks]]

## Notable claims & data

- 589 engineers engaged (64% of outreach). 60% true positives (Meta's report).
- 74 serious privacy bugs caught at diff stage in H1 2026. Privacy SEV occurrence down 20% in that period. Meta does not show causation beyond saying the system "played a key role".
- Paper: "Just-in-Time Catching Test Generation at Meta", FSE 2026.

## Connections

- [[anthropic-code-review]] finds bugs by reading code and does not run it. This source generates and runs tests.
- [[engineering-zoncolan-static-analysis-prevent-security-issues]] is Meta's rule-based analysis that runs on each change.
