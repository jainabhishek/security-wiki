# Verus Tutorial and Reference — "Verus overview" page (raw capture)

> Source: https://verus-lang.github.io/verus/guide/
> Publisher: Verus project · Date: undated (live guide)
> Captured: 2026-12-16 via `tools/fetch_text.py` (condensed). Only the overview page was captured; the later chapters of the guide were not read.

## Verus overview

- Verus verifies the correctness of Rust code. Main goal: full functional correctness of low-level systems code. It builds on Dafny, Boogie, F*, VCC, Prusti, Creusot, Aeneas, Cogent, Rocq, and Isabelle/HOL.
- Verification is static: Verus adds no run-time checks. It uses computer-aided theorem proving to show that executable Rust code satisfies user-written specifications for all possible executions.
- Aims: a pure mathematical language for specifications; a mathematical language for proofs based on classical logic (like Dafny); a low-level imperative language for executable code (Rust); small, simple verification conditions that an SMT solver such as Z3 can solve.
- Design principles: keep the specification language close to the SMT solver's language (like Boogie); use lightweight linear type checking, not SMT, to reason about memory and aliasing (like Cogent, Creusot, Aeneas, linear Dafny).
- Rust's linear types and borrowing handle much memory and aliasing reasoning, so the rest of the proof can treat the code as if it were purely functional.
- Non-goals today: support all Rust features and libraries (focus on features that users need); verify the verifier itself; verify the Rust or LLVM compilers.

## This guide

- Assumes basic Rust knowledge. There is no separate language for specifications and proofs: they use Rust syntax and are type-checked by the Rust type checker. Macros add `forall`, `exists`, `requires`, `ensures`, and the mathematical types `int` and `nat`.
- The tutorial goes from integer proofs to inductive proofs on data structures, then arrays with `forall` and `exists`, then concurrent code.
- The SMT solver (Z3) proves simple facts alone. Harder proofs need help. SMT solvers usually cannot do induction by themselves; write a recursive function whose `ensures` clause states the induction hypothesis.
