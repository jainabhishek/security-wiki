---
title: Leanified Hoare Logic (tech report, arXiv 2612.19763)
type: source
created: 2026-12-16
updated: 2026-12-16
author: David Pichardie, Azalea Raad, Sacha-Élie Ayoun, and 10 co-authors (Meta Superintelligence Labs)
date: 2026-12-12
source_url: https://arxiv.org/abs/2612.19763
source_path: raw/arxiv-leanified-hoare-logic.md
source_id: S363
publisher: Meta (arXiv, cs.PL)
evidence: preprint
edition: arXiv v1, 32 pages, marked "Draft, December 12, 2026"; no Lean version stated in the text that I read
models: [Muse Wonder]
as_of: 2026-12-12
status:
superseded_by: []
tags: [lean, hoare-logic, proof-methods, llm-provers, benchmarks, vcgen]
---

# Leanified Hoare Logic (tech report, arXiv 2612.19763)

> A Meta preprint that embeds Hoare logic in Lean and measures which proof method lets an LLM agent prove programs fastest.

## Summary

Leanified Hoare Logic (LHL) defines a small language (assignment, arrays, loops) and its operational semantics in Lean. A Hoare triple becomes a Lean theorem that the Lean kernel checks. The agent is an untrusted helper. The paper runs the same agent (Muse Wonder) on the same programs under four methods: `opsem` (reason on the semantics), `hoare` (Hoare logic with procedure contracts), `wp` (weakest preconditions), and `vcgen` (verification-condition generation). It uses three benchmarks: Textbook-83, SVD-100, and CLIB-106. Final success rates end close together. The methods differ in speed and cost. The authors call the results preliminary.

## Key points

- **Trust model.** The kernel checks everything against the language semantics. The grader checks, in Lean, that the proof uses no `sorry`, only the three standard Lean axioms, and the exact statement given.
- **Benchmarks.** Textbook-83 (83 hand-written programs; 60 positive, 23 negative). SVD-100 (100 SV-COMP programs; 80 positive, 20 negative; translation ignores casts and wrapping). CLIB-106 (106 tasks from five real C libraries and 6 drivers).
- **Protocol.** "refine@k": one attempt iterates after each Lean check, up to 25 checks (Textbook, SVD) or 50 (CLIB). One sample per task and method. Failures count.
- **Success at full budget.** Textbook-83: `vcgen` 96.4%, `hoare` 95.2%, `wp` 94.0%, `opsem` 89.2%. SVD-100: `wp` 90.0%, `hoare` 89.0%, `vcgen` 85.0%, `opsem` 78.0%. CLIB-106: `wp` and `vcgen` 65.1%, `hoare` 64.2%, `opsem` 58.5%.
- **Speed.** On Textbook-83 at 5 checks, `vcgen` solves 80.7% against 57.8% to 62.7%.
- **Cost.** `opsem` is the most expensive in tokens on Textbook and SVD (largest Textbook programs: 181k tokens against 101k for `vcgen`). `vcgen` proofs are the heaviest for Lean.
- **Concurrency.** With rely-guarantee (`CONC-RG`) the agent needs 41 model steps and 0.10M tokens on `gcCoarse`, against 229 steps and 2.75M tokens for `CONC-OPSEM`. On `parallelQuickSort`: 1.30M against 2.91M tokens.
- **Surprise.** Pure semantic reasoning did well. LLMs re-proved Hoare rules as lemmas.

## Practical takeaways

- If you set up an LLM proof workflow, start with a checker that fails closed: no `sorry`, only standard axioms, and a statement that equals the one you gave. Run the checks in the prover, not by reading text.
- Give the agent a VC generator or a Hoare-style logic for sequential code. The paper reports faster proofs at small budgets than raw semantics. Expect heavier proofs to check.
- Count agent cost in tokens and in prover time. A cheaper agent run can move work into slower proof checking.
- Do not carry these success rates to your own code. The benchmarks are small programs in a toy language, and the paper says results say nothing yet about heap programs.

## Entities

[[meta]], [[lean]], [[code-proof]].

## Concepts

[[ai-assisted-formal-verification]], [[formal-verification]], [[proof-trust-base]], [[specification-gap]], [[ai-security-benchmarks]].

## Notable claims & data

- Model-scoped: all success and cost numbers hold for Muse Wonder in the `lhl-harness` (Textbook, SVD, CLIB) or Muse Code (concurrency). One sample per task; no confidence intervals in the text that I read.
- The paper says translation fidelity (C to LHL) is not checked by the kernel. So a proof of the LHL program is not a proof of the C program.
- CLIB analysis stops at 50 checks because `vcgen` timeouts beyond that would skew the comparison.
- An earlier `gcCoarse` run with `CONC-RG` failed from an infrastructure fault and is excluded from the figure; including it gives 2.2M tokens.

## Connections

- Companion blog: [[meta-code-proof-everybody]]. Repos: [[meta-facebookresearch-leanified-hoare-logic]], [[meta-facebookresearch-code-proof]], [[meta-facebookresearch-proofcert]].
- Same finding that the specification and model are the trusted part: [[deepmind-alphaproof-code-verifying-signal-s-security-machine]] (gatekeeper and `comparator`), [[arxiv-extending-concurrent-separation-logic-hardware-level-verify]].
- Checker tooling referenced elsewhere in the wiki: [[lean-comparator]], [[lean4checker]].
