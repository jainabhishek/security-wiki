---
title: facebookresearch/leanified-hoare-logic
type: source
created: 2026-12-16
updated: 2026-12-16
author: Meta (facebookresearch contributors)
date: 2026-12
source_url: https://github.com/facebookresearch/leanified-hoare-logic
source_path: raw/meta-facebookresearch-leanified-hoare-logic.md
source_id: S372
publisher: Meta (GitHub)
evidence: docs
edition: Lean 4.35 (per README build line); technical report arXiv:2612.19763
tags: [lhl, hoare-logic, lean, benchmarks, llm-provers, concurrency, rely-guarantee]
---

# facebookresearch/leanified-hoare-logic

> The Lean 4 library behind the breeze lane of code-proof: a small imperative language with four proof methods, a benchmark set, and an evaluation protocol for LLM provers.

## Summary

LHL defines a small imperative language in Lean 4, with a big-step semantics where faults are outcomes. Faults are division by zero, out-of-bounds access, failed assertion, and use of a missing return value. It offers four ways to prove programs: operational semantics, Hoare logic, weakest preconditions, and a verification-condition generator. The trusted part is `LHL/Core.lean`, which holds definitions only. The repository also holds 12 example programs, benchmarks, and a protocol to test LLM provers. A separate library `LHLConc` adds concurrency with a rely-guarantee logic proved sound. Build: `lake build` with Lean 4.35 and no dependencies.

## Key points

- Trusted file: `LHL/Core.lean` (syntax, states, evaluation, big-step semantics with faults, `Spec`/`Holds`, `Contract`/`ProcHolds`). Other files are not trusted.
- `Holds spec prog`: `main` exists; no run faults from any entry state the precondition admits; every terminating run ends in a state the postcondition relates to the entry state. Termination is not required (partial correctness).
- Entry state: globals and array contents are arbitrary.
- Bit-vector operations wrap, carry a width, and fault on division by zero.
- `checkProgram p = true ↔ WfProgram p` is proved. Well-formedness is a hygiene check for benchmarks; the semantics does not depend on it.
- `LHLConc`: parallel composition, atomic blocks, `await`, interleaving semantics, rely-guarantee logic proved sound. Proved safe: a recursive parallel quicksort and Dijkstra et al.'s on-the-fly garbage collector.
- Technical report: arXiv:2612.19763.

## Practical takeaways

None for a product team directly. This is a research artifact. Use it as the reference for what the code-proof breeze and flight lanes prove, and as a benchmark source if you evaluate AI provers.

## Entities

[[lean]], [[meta]], [[code-proof]]

## Concepts

[[formal-verification]], [[ai-assisted-formal-verification]], [[proof-trust-base]], [[specification-gap]]

## Notable claims & data

- The README states the definitions of the language and its semantics. It reports no benchmark scores for LLM provers.
- Counts: 12 example programs plus 5 that the well-formedness checker rejects.
- A proof in LHL covers the LHL model of a program. For code in a real language, the match between the model and the code is the user's (or the agent's) job.
- Lean 4.35 is stated for the build. The 2026 Lean kernel bug was fixed after v4.31.0, so 4.35 is after that fix, per the wiki's schema.

## Connections

- Extends [[arxiv-leanified-hoare-logic]], the technical report for this repository.
- Used by [[meta-facebookresearch-code-proof]] in the breeze lane.
- Related to [[arxiv-extending-concurrent-separation-logic-hardware-level-verify]], on concurrent program logics.
