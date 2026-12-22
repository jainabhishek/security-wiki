# A Rust-to-Lean Verification Pipeline with AI Provers: An Experience Report — arXiv 2605.30106 (raw capture)

> Source: https://arxiv.org/abs/2605.30106 (full text read from https://arxiv.org/html/2605.30106v2)
> Publisher: arXiv (Runtime Verification, Inc.; authors Natalia Klaus, Juan Conejero, Palina Tolmach) · Date: 2026-05-28 (v1); v2 2026-07-02 (author order fixed)
> Captured: 2026-12-16 via `tools/fetch_text.py` on the HTML version (condensed paraphrase). Whole paper read. 14 pages, accepted at the AIMACS workshop at CAV 2026.

## Abstract

- A pipeline takes production Rust crypto code and produces machine-checked proofs in Lean 4.
- Three parts: Charon + Aeneas (or Hax) lift Rust to Lean 4; the ArkLib and CompPoly libraries (Verified zkEVM project) give the math targets; AI provers Aristotle (Harmonic) and Aleph (Logical Intelligence) close proof obligations.
- The Lean kernel checks every proof, so AI output cannot break soundness.
- Applied under the Ethereum Foundation zkEVM Verification Project to Plonky3 (FRI folding, Mersenne31 and KoalaBear field arithmetic, Horner evaluation) and RISC Zero (Merkle inclusion). Aleph wrote proofs for two bounds theorems in `compute_log_arity_for_round` that earlier held `sorry`.

## 1 Introduction

- Review, property tests, and fuzzing each miss some bugs. Proof covers every input but only for the property the engineer wrote down, so spec design is central.
- seL4 and CompCert took many person-years. Rust tools Verus, Prusti, Kani, Creusot lower the entry cost but do not link Rust to abstract crypto specs.
- Extraction tools: Aeneas (safe Rust to pure Lean via LLBC), Hax (Cryspen; F*, Rocq, Lean backends), rocq-of-rust.
- Aristotle reports gold-medal-equivalent IMO 2025 performance. Aleph reports 99.4% on PutnamBench. Both emit Lean proofs the kernel re-checks.
- Claimed first attempt to combine these threads on real zkVM crypto code. Four contributions: pipeline, eight targets, an account of what AI closed, and engineering gaps. Repo: Verified-zkEVM/rust-lean.

## 2 Background

- 2.1 Charon turns safe Rust into LLBC. Aeneas emits Lean functions in a `Result` monad with `ok`, `fail`, `div`. Tactics: `progress`, `scalar_tac`.
- 2.2 Hax hooks the compiler, exports THIR as JSON. The Lean backend is under active development; F* is more mature. An independent analysis found semantic gaps between Hax output and Rust for some patterns; the paper stays in pure, bounded-loop code.
- 2.3 ArkLib (SNARK protocols via Interactive Oracle Reductions: Sum-Check, FRI, WHIR) and CompPoly (computable polynomials and finite fields).
- 2.4 Aristotle: Lean proof search plus informal lemma generation. Aleph: an orchestration layer that plans, proves, and refines.
- 2.5 Plonky3 is a Rust toolkit for STARKs used by RISC Zero and SP1. A bug in field multiply, FRI fold, or Merkle check silently invalidates every proof.

## 3 Pipeline Architecture (four stages)

1. Rust to Lean 4. Aeneas path: run Charon on the crate for an LLBC file, then Aeneas for `Types.lean` and `Funs.lean`. Hax path: annotate with `#[hax::contract]`, run `cargo hax into lean`. Loops become recursive functions with termination obligations. Arithmetic runs in monads (`Result`, `RustM`) so overflow and panic are explicit.
2. Specification. Hand-written pure functions with preconditions (for example p^2 <= 2^64-1), or equivalence to an ArkLib/CompPoly definition (for example `foldNth 2 f β`).
3. Proof. Manual and AI proofs coexist; the kernel does not tell them apart. Tools: `progress`, `scalar_tac`, `omega`, `nlinarith`, `ring`, `simp`, `decide`, plus the AI provers.
4. Re-check. The Lean kernel is the trust boundary.

## 4 Running example: `compute_log_arity_for_round`

- Plonky3 FRI round scheduling in `fri/src/config.rs`. It decides folding arity under three limits: max arity, distance to final height, distance to next input commitment.
- PR #1 (Aleph): proves `arity_respects_max_bound`. Helper lemmas `RustM_bind_eq_ok` and `RustM_ok_ite_decide_lt_le_right`. Aleph noticed that the hypothesis `h_gt` is not needed for this bound.
- PR #3 (merged 2026-02-24): proves `arity_respects_target_distance` with helper `RustM_ok_ite_decide_lt_le_left`. It needs `h_gt` to treat checked `USize64` subtraction like natural-number subtraction.
- The PR descriptions hold readable proof plans.

## 5 AI-driven proof automation: empirical notes

- Data set is small: two Aleph theorems plus informal tries.
- AI closed reliably: control-flow lemmas (monad inversion, `if` bounds, enum case splits); linear arithmetic with a named hypothesis; `simp` boilerplate around extracted code.
- Needed manual work: algebraic identities that need careful Mathlib lemma choice (Aeneas `fold_step` equals ArkLib `foldNth 2 f β` over Z/pZ); loop invariants on recursive extracted functions; obligations that need axioms for an external interface.
- Conclusion: AI is a productivity multiplier on the first group. Spec design, invariant discovery, and choice of abstractions stayed with humans.

## 6 Case studies (table, paraphrased)

- Plonky3 FRI round scheduling (Aeneas + Hax): 6 theorems (bounds, monotonicity, boundary cases); Aleph closed 2.
- Plonky3 arity-2 FRI `fold_step` (Aeneas + ArkLib): Rust matches `foldNth 2 f β`; no overflow across 13 checked operations.
- Plonky3 Mersenne31 field (Aeneas): add and multiply of the Rust model.
- Plonky3 Mersenne31/KoalaBear (Hax): extraction of the field code.
- Plonky3 Horner evaluation (Hax + CompPoly): correct against the polynomial spec.
- Plonky3 one-step FRI fold (Hax): round correctness.
- RISC Zero Merkle inclusion (Hax): root recomputation and inclusion check.
- 32-bit ADC (Hax): addition with carry at bit-vector level.

## 7 Engineering challenges

- Lean version drift: tools were pinned to different Lean releases. After coordination they aligned on Lean 4.26.0 (Hax work) and 4.28.0 (Aeneas work).
- Extraction gaps: a `BitVec.toNat_pow` name clash (fixed in AeneasVerif/aeneas#832); `u128` casts need `nlinarith`; generic functions with trait bounds need monomorphic models; external-crate calls (`byteorder`, `std::io`) cannot be extracted; `while` loops need termination measures.
- Three workarounds, in order: fix upstream; extract a model (a standalone non-generic crate, for example `fold_step` from `fold_matrix`); layer tools for `unsafe` code (cargo-anneal).

## 8 and 9 Related work and conclusion

- Related: Verus, Prusti, Kani, Creusot, LeanDojo, Lean Copilot, AlphaProof, HACL*.
- Next steps: the Beneficial AI Foundation Signal Shot programme; run AI provers in CI on every new `sorry`.
- Funding: Ethereum Foundation zkEVM Verification Project.
