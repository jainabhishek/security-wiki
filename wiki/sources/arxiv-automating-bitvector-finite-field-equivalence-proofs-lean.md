---
title: "Automating Bitvector and Finite Field Equivalence Proofs in Lean (BitModEq)"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Elizaveta Pertseva, Valentin Robert, Clark Barrett, James Parker
date: 2026-05-14
source_url: https://arxiv.org/abs/2605.15163
source_path: raw/arxiv-automating-bitvector-finite-field-equivalence-proofs-lean.md
source_id: S353
publisher: arXiv (Stanford University, Galois)
evidence: preprint
edition: arXiv v1; implemented in Lean v4.23.0
tags: [lean, zero-knowledge, smt, bit-vectors, finite-fields, tactic]
---

# Automating Bitvector and Finite Field Equivalence Proofs in Lean (BitModEq)

> A research paper that adds a Lean tactic, `BitModEq`, to prove that zero-knowledge circuit encodings match bit-vector operations, with a smaller trusted base than an SMT solver.

## Summary

Zero-knowledge proof (ZKP) circuits encode machine-integer operations as finite-field polynomials. A mistake in an encoding breaks ZKP soundness. The authors translate field goals back to bit-vectors, using range analysis to drop modulo operations, and then call Lean's `bv_decide` bit-blaster. The kernel checks the result. On their benchmarks it solves more problems than cvc5's finite-field procedures. The paper is research on proof automation; it is not a security audit of any product.

## Key points

- Jolt OR example: `BitModEq` verifies widths up to 32 bits in 5 minutes and 8 GB. cvc5 reaches 9 bits (weak encoding) and 3 bits (full encoding).
- Jolt benchmarks: 24 of 24 Lasso and 12 of 15 Twist-and-Shout (the paper's ablation table shows 24/12 against 24 and 15 benchmarks). cvc5 weak solves 21 and 5.
- CirC benchmarks: 737 of 1318 for `BitModEq`, against 621 for cvc5 and 522 for cvc5-split. The abstract rounds this to "19% more" (737 against 621 is 18.7%).
- Range analysis takes 52% of runtime; kernel checking takes 4%.
- Weak spots: unbounded variables and field-specific operations such as inverses. About 42% of CirC benchmarks have some field-specific behavior (authors' estimate).
- Three Twist-and-Shout instructions were left out because they depend on external assumptions.

## Practical takeaways

- If your team writes ZKP circuits, check each bit-level encoding against the bit-vector operation. Do not rely on tests alone.
- Prefer a proof checked by a small kernel to an SMT answer when a bug would break soundness. The paper's argument: SMT solvers have a larger trusted code base.
- Note the bounds. The proofs hold for fixed bit widths (0 to 32 in the benchmarks), not for all widths.
- Only a small share of companies write ZKP circuits. For most 20-to-200-person teams this source is background.

## Entities

[[lean]], [[galois]].

## Concepts

[[formal-verification]], [[verified-cryptography]], [[proof-trust-base]], [[specification-gap]].

## Notable claims & data

- The abstract says "19% more" benchmarks; the CirC totals in Table 4 give 737 against 621. The authors measured this on their own benchmark set, with the time and memory limits listed above.
- The Lean version is v4.23.0. The paper predates the 2026 Lean kernel fix discussed in [[oss-security-lean-4-kernel-soundness-bug]].

## Connections

Related to [[arxiv-rust-lean-verification-pipeline-ai-provers-experience]], which also targets ZK and zkVM crypto code in Lean. Relies on the Lean kernel trust discussed in [[lean-postmortem-kernel-soundness-bug-14576]].
