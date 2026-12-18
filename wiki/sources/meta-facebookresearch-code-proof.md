---
title: facebookresearch/code-proof (agentic skill, Lean 4 bug finding and C proofs)
type: source
created: 2026-12-16
updated: 2026-12-16
author: Meta (facebookresearch contributors)
date: 2026-12
source_url: https://github.com/facebookresearch/code-proof
source_path: raw/meta-facebookresearch-code-proof.md
source_id: S371
publisher: Meta (GitHub)
evidence: docs
edition: repository at capture time; CompCert 3.17 port; Lean toolchain pinned in skills/code-proof/semantics/lean-toolchain (version not read)
tags: [code-proof, agent-skill, lean, compcert, bug-finding, claude-code, hoare-logic]
---

# facebookresearch/code-proof (agentic skill, Lean 4 bug finding and C proofs)

> A coding-agent skill with three lanes: breeze and flight find bugs with Lean models, and cert proves C code has no undefined behavior in CompCert's C semantics.

## Summary

The skill installs in Claude Code and other agent harnesses. The agent runs one of three lanes. Breeze encodes a few functions in a small Lean model and replays any counterexample on the real code. Flight translates code in 15 languages into Lean semantics and checks multi-function properties. Cert extracts C into CompCert's `Csem` and proves absence of undefined behavior and a spec in Lean. The README says every report must state the lane, the theorem's scope, and what stayed unchecked. A counterexample proves a bug. A proof holds only as far as the model matches the code. The skill has no sandbox of its own.

## Key points

- Lanes: breeze (minutes, any language), flight (days to weeks, 15 bootstrapped semantics), cert (days to weeks, C only, Linux x86_64).
- Cert trusted base: the Lean port of `Csem`, libc specs, the C front end, the theorem statement, and any SafeC edits.
- Cert does not cover signed overflow (wraps in `Csem`), termination, stack overflow, unmodelled concurrency, or compiler binaries.
- Flight's semantics for the 15 languages are "bootstrapped examples, not complete language specs". The agent extends them and checks them against each language's pinned compiler or interpreter.
- Checker: `audit.sh` and `breeze_check.py` reject `sorry`, extra axioms, and shortcuts. Cert's `./check.sh` re-runs `lake build`, the `sorry` and axiom checks, kernel replay, and re-extraction.
- Install in Claude Code: `/plugin marketplace add facebookresearch/code-proof`, then `/plugin install code-proof@code-proof`. Other agents: `npx skills add facebookresearch/code-proof`.
- Example breeze result: a `retry_count` function returned `max_attempts + 1`; 67 of 67 native inputs agreed with Python; termination not covered.
- Local execution: Lean runs code at compile time and the lanes compile and run the checked code. No sandbox. The README advises Bash permission prompts and a disposable worktree or container for untrusted code.

## Practical takeaways

- Run the skill only in a disposable worktree or container when the target code is untrusted. Lean macros and local drivers run code.
- Start with the breeze lane on one function with a clear docstring. It takes minutes and a counterexample is a real bug.
- Keep each `.code-proof/<lane>/` report in the PR. It states the scope and the unchecked parts.
- Do not accept "proved" in a report that lacks the lane, scope, and unchecked list. The skill's own rule requires them.
- For a cert result, read `C_MODIFICATIONS.md` for edits to your C and the stated assumptions before you trust it.
- Pin the skill commit (`PINS.toml`) and the Lean toolchain in CI.

## Entities

[[code-proof]], [[meta]], [[lean]], [[claude-code]], [[codex]], [[gemini-cli]]

## Concepts

[[ai-assisted-formal-verification]], [[formal-verification]], [[proof-trust-base]], [[specification-gap]], [[ai-vulnerability-discovery]], [[agent-sandboxing]], [[coding-agent-security]]

## Notable claims & data

- The README gives time estimates ("minutes", "days to weeks"). It gives no measured bug counts or benchmark results.
- The 15 flight languages are starting points, not full specifications. A flight proof for a language holds as far as that semantics matches the compiler.
- The README says the skill "does not modify the checked source" and has no telemetry.
- The Lean version is not named on the README. Proofcert (same source family) names Lean v4.35.0.

## Connections

- Bundles [[meta-facebookresearch-leanified-hoare-logic]] (breeze) and [[meta-facebookresearch-proofcert]] (cert).
- Related to [[arxiv-leanified-hoare-logic]], the technical report for LHL.
- Related to [[anthropic-llms-making-formal-software-verification-feasible-much]], on agents that write proofs.
- Related to [[anthropic-bash-sandboxing-overview]] for sandboxing the host that runs the skill.
