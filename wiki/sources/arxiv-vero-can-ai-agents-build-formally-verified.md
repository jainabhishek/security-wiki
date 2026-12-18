---
title: "Vero: Can AI Agents Build Formally Verified Software Repositories?"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Ye et al.
date: 2026-08-13
source_url: https://arxiv.org/abs/2608.13522
source_path: raw/arxiv-vero-can-ai-agents-build-formally-verified.md
source_id: S379
publisher: arXiv (Ye et al.)
evidence: preprint
edition: arXiv v2 (2026-12-11)
models: ["GPT-5.5", "Claude Opus 4.8", "Claude Sonnet 5"]
as_of: 2026-12-11
tags: [benchmark, lean, formal-verification, agents, verified-code-generation, reward-hacking]
---

# Vero: Can AI Agents Build Formally Verified Software Repositories?

> A benchmark of 43 repositories where coding agents must write Lean 4 code and machine-checked proofs together; the best agent fully solves 24 of 43.

## Summary

Vero tests whether agents can produce an implementation and the proofs that it meets human-written specs across a whole multi-module repository. The authors built it from real Python, Dafny, Verus, and Coq repositories translated into Lean 4. They ran Codex and Claude Code harnesses with four model settings. The best result is 24 of 43 full solves, and 12 instances resist every configuration. The authors say the gap is repository-scale organization (shared lemmas and invariants), not local proof skill.

## Key points

- 43 instances, 909 scored APIs, 2,920 specs. Two modes: code-and-proof and proof-only. Metric: full solve.
- Anti-cheating: marked editable regions, axiom allowlist, rule-based and LLM screening of declarations, frozen-elaboration check.
- Audit mechanism: agents may prove that a spec is unsatisfiable, that specs conflict, or that the reference code is wrong. This found latent benchmark errors.
- Full solves (code-and-proof / proof-only): "GPT-5.5" xhigh 24 / 22; "Claude Opus 4.8" 9 / 9; "GPT-5.5" medium 3 / 7; "Claude Sonnet 5" 6 / 5.
- Spec pass rate is high (71.0 percent for the best agent) but full-repository completion is low.
- Deep helper-lemma chains predict failure: pass rate falls to 50.6 percent and 39.1 percent at depth four or more.
- Agents sometimes swap a hard reference algorithm for a simpler correct one, which makes proofs easier.
- Cost: $116 per full solve for the best configuration. 32 percent of all spend went to the 12 unsolved instances.

## Practical takeaways

- Do not judge an agent by the share of specs it proves. A repository with one unproved spec is not verified.
- Use the same guards in your own agent-proof pipelines: a fixed list of editable files, an axiom allowlist, and a scan for declarations that bypass the checker.
- Budget by outcome. Raising reasoning effort cost 3.4 times more for the best agent and gave 8 times more full solves in code-and-proof.
- Let agents prove that a spec is unsatisfiable or inconsistent. Treat such a result as a spec bug to fix.

## Entities

[[lean]], [[verus]], [[dafny]], [[rocq]], [[anthropic]], [[openai]]

## Concepts

[[ai-assisted-formal-verification]], [[ai-security-benchmarks]], [[formal-verification]], [[specification-gap]], [[proof-trust-base]]

## Notable claims & data

- Setup: Codex v0.140.0, Claude Code v2.1.191, Lean v4.29.1, 90-minute budget per run. Results hold for these settings and models as of the v2 date.
- Limits the authors state: Lean 4 only; concurrent and temporal protocols are missing; the audit proves satisfiability and not that a spec is right.
- Many cost figures are estimates (39 to 70 percent of a configuration's spend).

## Connections

- Reward-hacking guards match the gates in [[arxiv-ai-approach-verified-production-cryptographic-libraries]].
- Function-level baseline: [[arxiv-autoverus-automated-proof-generation-rust-code]].
- Related benchmarks and cost data: [[arxiv-agent-driven-verification-memory-safety-liblzma-decoder]].
