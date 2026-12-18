---
title: "Custom Code Review rules for Codex"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Hari Srikanth
date: 2026-07-20
source_url: https://developers.openai.com/blog/custom-code-review-rules-for-codex
source_path: raw/openai-codex-code-review-rules.md
source_id: H13
publisher: OpenAI (Developers blog)
evidence: vendor-measured
edition: Codex Code Review with repository rules in AGENTS.md, July 2026
models: []
as_of:
status:
superseded_by: []
tags: [code-review, agents-md, codex, review-rules, breaking-changes]
---

# Custom Code Review rules for Codex

> OpenAI shows how short, scoped rules in `AGENTS.md` make Codex Code Review find repository-specific problems, with an internal eval that reports 98% recovery of required findings.

## Summary

Some review comments repeat: keep an old API contract, keep customer data out of logs, do not rename a field that another service reads. This context often sits with a few reviewers. Codex Code Review now reads custom rules from `AGENTS.md`, applies the rules relevant to a change, and cites the rule in the finding.

OpenAI says weekly PR volume at OpenAI more than doubled since Q4, so review is the bottleneck. This post is about correctness and compatibility, not security alone. It is relevant here because the same mechanism can carry data-boundary rules.

## Key points

- Rules are concise guidance placed in the root `AGENTS.md` (repository-wide) or a nested `AGENTS.md` (one service). Code Review applies guidance that covers the changed files.
- Worked example: the Codex app-server emits an experimental notification `rawResponseItem/completed` that Codex Cloud consumes. The repository's rule, under `## Code Review Rules` then `### Breaking changes`, tells the reviewer to search external integration surfaces, naming `rawResponseItem/*` even while experimental. A one-line rename to `rawResponseItem/done` compiles but breaks listeners. The review finding cites the rule (openai/codex PR #29086).
- Eval: on the primary suite, rule-guided variants recovered 98% of required custom findings against 58.3% for the baseline control. Four evaluation questions: coverage, restraint, retention, actionability.
- OpenAI says broad instructions create noise. Small, scoped rule sets with an explicit safe path worked best.
- Deterministic checks belong in tests and linters. Rules hold judgment that is hard to encode. Good first targets are compatibility requirements and data boundaries.
- Code Review is an additional reviewer. Tests, branch protections, and required approvals remain the hard enforcement.

## Practical takeaways

- Add two or three rules to `AGENTS.md` and open a representative PR. Request a review with `@codex review`.
- Start with one consequential rule that reviewers keep explaining, such as "do not log customer data" or "keep the old API contract".
- State the invariant and the safe path the author should take.
- Scope rules: root `AGENTS.md` for repository-wide, nested `AGENTS.md` for a service.
- Test each rule with three changes: one that should trigger it, one safe counterexample, and one unrelated change.
- Describe outcomes, not function names. Review rule updates. Delete rules that create noise.
- Keep branch protections and required approvals. A review agent does not replace them.

## Entities

[[openai]], [[codex]], [[github]]

## Concepts

[[secure-code-review]], [[coding-agent-security]], [[repository-access-control]]

## Notable claims & data

- The 98% versus 58.3% result is OpenAI's own eval on its own suite. The post reports the method in outline (known violations and safe counterexamples) but not the suite.
- Rules written in `AGENTS.md` are also read by coding agents, so a poisoned `AGENTS.md` could steer both: see [[agent-configuration-attacks]] for that risk class.

## Connections

- Security-focused sibling: [[openai-codex-security-review-sdlc]].
- Anthropic's equivalent of rules in `CLAUDE.md` and shadow-mode reviewers: [[anthropic-securing-ai-native-sdlc]].
