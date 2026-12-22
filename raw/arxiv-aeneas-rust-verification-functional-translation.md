# Aeneas: Rust Verification by Functional Translation — Ho and Protzenko (raw capture)

> Source: https://arxiv.org/abs/2206.07185 (PDF read: https://arxiv.org/pdf/2206.07185, version v2, 28 Sep 2022)
> Publisher: arXiv (cs.PL); ICFP 2022 (Proc. ACM Program. Lang.) · Date: 2022-06-14 (first submission)
> Captured: 2026-12-16 via `tools/fetch_text.py` on the arXiv PDF, pages 1-43 of 43. Read: abstract, introduction, section 2 start, section 5 (implementation), section 6 (case studies). Sections 3-4 (formal semantics, region abstractions) skimmed. (condensed).

Authors: Son Ho (Inria, France) and Jonathan Protzenko (Microsoft Research).

## Abstract (paraphrase)

Aeneas is a verification toolchain for Rust that uses a lightweight functional translation. It uses Rust's ownership and borrow rules to remove memory reasoning for a large class of programs that use neither interior mutability nor `unsafe` code. Two contributions: (1) a pure, value-based semantics for LLBC, the Low-Level Borrow Calculus, with no memory or addresses; borrow soundness comes from a semantic criterion based on loans, not from a syntactic lifetime discipline; (2) a translation from LLBC to a pure lambda-calculus, using "backward functions" to end borrows. The case study is a resizing hash table with a proof of functional correctness, which the authors say is the first such result in Rust.

## 1 Introduction

- Memory safety is too weak a property for deep correctness. Verification engineers lose time on memory obligations (separation logic, modifies-clauses).
- Related tools named: Prusti, Creusot (Why), RustHorn (prophecy variables), Verus (SMT, after-clauses), Viper-based tools.
- Design choice: Aeneas covers safe Rust that follows static ownership. It leaves `unsafe` blocks to frameworks such as RustBelt. It leaves interior mutability for future work.
- Key observation: for most programs, references exist for performance or memory layout, not for meaning. Rust's linear discipline means such programs have a pure functional equivalent.
- The translation handles shared, mutable, two-phase, and re-borrows. It adds no annotation language to the Rust code. Verification is done in a prover of the user's choice.
- Implementation: Rust (about 10,000 lines) and OCaml (about 14,000 lines). Only an F* backend existed at the time; a Coq backend was in progress. (Later work added Lean, see S301 and S286.)
- The semantics aims to match future borrow checkers such as Polonius, not only the current one.

## 2 Aeneas by example

- Example `ref_incr(x: &mut i32)` becomes a pure function. A `&mut` argument becomes a function that returns the new value. Functions return `result`, so panics and arithmetic overflow are explicit `Fail` cases.
- "Backward functions" model the end of a borrow: they pass new values back to the lender.
- The paper uses "region" for the semantic view of ownership and "lifetime" for the compiler's syntactic notion.

## 5 Implementation

- Two tools: Charon (Rust plugin that extracts the compiler's internal AST) and Aeneas (OCaml). Aeneas totals about 13.5k lines: 6k for interpreters, 4k for translation and extraction, the rest library functions, plus 6k lines of comments.
- The implementation is trusted. After every rule, Aeneas checks many invariants (well-typed environment, consistent borrows, no mutable loan inside shared values). Turning checks off makes a run near-instant instead of a few seconds per file.
- Recursive functions get an F* `decreases` annotation that points to a lemma the user writes. Termination is the user's proof.
- "Opaque" modules: functions appear only as interface declarations (assumed). The user supplies lemmas about them. Aeneas can also add an external-world state to a state-error monad to model I/O.

## 6 Case study

- Resizing hash table with `insert`, `get`, `get_mut`, `remove`; buckets are linked lists; keys are `usize`. The theorem: the table behaves like a map. `insert_no_resize` is proved to set the inserted key and keep all other bindings; `try_resize` is proved to be functionally the identity.
- The proof uses two invariants: keys in each slot are pairwise disjoint, and all keys in a slot have the right hash. A lemma shows `insert` fails only if the key is new and the entry counter would overflow `usize_max`.
- Effort: 4 person-days of proof for a 201-line implementation (no blanks or comments), using extrinsic proofs in F* with the Z3 solver. For comparison, the authors report expert estimates of about 3 days for a non-resizing C hash table in VST and about a week in CFML (OCaml), and several weeks of full-time work for an imperative map in Low*.
- Another example: a B-epsilon tree is in progress. Aeneas accepts a program that the current Rust borrow checker rejects (`get_suffix_at_x`), because it checks borrows semantically.

## 7 Limitations (summary)

- No `unsafe` code, no interior mutability, no concurrency. The translation tool is in the trusted base. F* generates proof obligations for Z3, so interactive proving is awkward; the authors expect Coq-style backends to suit extrinsic proofs better.
