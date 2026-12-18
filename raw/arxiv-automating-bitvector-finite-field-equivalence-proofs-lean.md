# Automating Bitvector and Finite Field Equivalence Proofs in Lean (BitModEq) — arXiv 2605.15163 (raw capture)

> Source: https://arxiv.org/abs/2605.15163 (full text read from https://arxiv.org/pdf/2605.15163, 26 pages)
> Publisher: arXiv (Pertseva, Robert, Barrett, Parker; Stanford and Galois) · Date: 2026-05-14
> Captured: 2026-12-16 via `tools/fetch_text.py` on the PDF (condensed paraphrase). Abstract, introduction, background, method, evaluation read; appendices skimmed.

## Abstract

- Zero-knowledge proof (ZKP) circuits mix finite-field and bit-vector operations. Existing checks are manual or use SMT solvers, which scale badly here.
- The paper presents a Lean tactic `BitModEq`. It uses range lemmas and case analysis to translate finite-field goals into bit-vector goals, then bit-blasts them.
- It solves 19% more ZKP arithmetization benchmarks than state-of-the-art SMT solvers and produces kernel-checked proofs.

## 1 Introduction

- ZKP statements use finite fields (arithmetic modulo a prime). Real systems use machine integers (modulo 2^n). Arithmetizations encode bit-vector operations as field operations; mistakes break ZKP soundness.
- Manual approach: embed whole systems in proof assistants (SP1 Hypercube, Cairo). High effort, and arithmetizations change often.
- Automatic approach: SMT queries. Two problems: conversion operators between theories hurt solver speed, and SMT solvers have a much bigger trusted code base than a proof assistant kernel.
- Insight 1: most arithmetizations do not need field-specific behavior (inverses, division). They simulate bit operations in the field. So translate back to bit-vectors.
- Insight 2: success depends on range analysis. Tighter bounds remove modulo operations and give narrower bit-vectors.
- Contributions: the `BitModEq` tactic; bounded verification of two real ZKP encodings at larger bounds than before; a Lean range-analysis tactic.

## 2 Motivating example

- The Jolt zkVM encodes bitwise OR as the field polynomial sum of 2^i (x_i + y_i - x_i*y_i). A predicate `ff2bv(bv, e)` links a bit-vector to a field element and includes a range check.
- SMT encoding of `ff2bv` needs bit splitting and a range-check polynomial of degree 2^N, which is slow. A "weak" encoding drops the range check and assumes no overflow.
- With `BitModEq` plus bit-blasting, the Jolt OR example verifies for widths up to 32 bits within five minutes and 8 GB. cvc5 reaches 9 bits (weak encoding) and 3 bits (full encoding) under the same limits.

## 3 and 4 Background and method

- Implemented in Lean v4.23.0. Uses `bv_decide` for bit-blasting and Mathlib lemmas. The authors prove extra lemmas (names such as `distNatIte`, `distNatSubOvrflw`, `addBds`, `sqrBds`, `injBVLeqHyp`, `distBVIte`, `distBVSub`, `distBVMod`, `leqSub`, `ineqXOR`).
- Translation distributes `toNat` and `toBV` over field and natural-number operators, using range analysis. Formulas are first normalized with `simp`, `split_ifs`, `split_ands`.
- Range analysis tries `ineqCases`, `ineqXOR`, `ineqHyp`, `ineqConst` first; `geNat` only if nothing else applies.

## 5 Evaluation

- Benchmarks: Jolt lookup tables (Lasso) and Twist-and-Shout (T&S) instructions; CirC arithmetization passes (0 to 6 arguments, bit widths 0 to 32). Baselines: cvc5 full Groebner-basis and split Groebner-basis finite-field procedures (v1.3.2).
- Jolt: 20-minute timeout, 16 GB. BitModEq solves 24 (Lasso) and 12 (T&S). cvc5 weak: 21 and 5. cvc5-split weak: 10 and 2. cvc5 strong: 4 and 0. The strong SMT encoding times out in generation for 24 benchmarks (constants of 2^32).
- CirC: 5-minute timeout, 8 GB. Totals over 1318 benchmarks: BitModEq 737, cvc5 621, cvc5-split 522. cvc5 wins at low widths; BitModEq wins at 13 of 17 widths and scales better.
- Ablation (Jolt / T&S / CirC): full range analysis 24 / 12 / 737; without case splits 21 / 8 / 720; Lean built-in tactics only 7 / 4 / 434.
- Runtime split on solved Jolt benchmarks: range analysis 52%, translation 23%, `bv_decide` 21%, kernel checking 4%.
- Limits: weak on unbounded variables and field-specific operations (inverses, negation). About 42% of CirC benchmarks contain some field-specific behavior. cvc5 does better there.
