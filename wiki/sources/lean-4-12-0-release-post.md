---
title: Lean 4.12.0 release post (introduces bv_decide)
type: source
created: 2026-12-16
updated: 2026-12-16
author: Kim Morrison
date: 2024-10-03
source_url: https://lean-lang.org/blog/2024-10-3-lean-4120
source_path: raw/lean-4-12-0-release-post.md
source_id: S322
publisher: Lean FRO
evidence: docs
edition: Lean v4.12.0
tags: [lean, bv-decide, sat, bitvector, release-notes]
---

# Lean 4.12.0 release post (introduces bv_decide)

> The release post for Lean 4.12.0. It introduces `bv_decide`, a bitvector tactic that calls a SAT solver and checks the result inside Lean.

## Summary

Lean 4.12.0 adds `bv_decide`. The tactic turns a goal about `BitVec` and `Bool` into a SAT problem and refutes it with the CaDiCaL solver, which Lean now ships. The solver returns an LRAT proof that Lean checks with verified algorithms. If the problem is satisfiable, the tactic prints a counterexample. The post says proofs from this tactic use the `Lean.ofReduceBool` axiom, so the Lean compiler joins the trusted base for those proofs. AWS uses it in LNSym, which verifies ARM assembly for cryptographic primitives. The release also unifies equational lemmas, speeds up elaboration by up to 30% in some functions, expands the library, and adds package versioning to Lake. The post lists breaking changes.

## Key points

- `bv_decide` reduces bitvector goals to SAT, then checks an LRAT certificate in Lean.
- Trust note: the axiom `Lean.ofReduceBool` is used, so the compiler is in the trusted code base for those proofs.
- Breaking changes: LibUV needed to build from source; `reduceCtorEq` is optional in `simp`; `Membership.mem` arguments swapped; `Parsec` moved to `Std.Internal.Parsec`.
- Lake package versions: first release `1.0.0`; Reservoir reads tags that start with `v` plus a digit.

## Practical takeaways

If you use `bv_decide` in security proofs (for example bit-level crypto code), record that its proofs depend on the compiler through `Lean.ofReduceBool`. Run `#print axioms` and decide whether you accept that axiom. Pin the Lean version in `lean-toolchain`.

## Entities

[[lean]], [[lean-fro]], [[aws]]

## Concepts

[[proof-trust-base]], [[formal-verification]], [[verified-cryptography]]

## Notable claims & data

- The capture came from a Wayback Machine copy of the post (the fetch tool followed it); the date 2024-10-03 is on the page.
- This is Lean v4.12.0. Later versions may have changed `bv_decide` and its axioms; the post does not cover them.

## Connections

Contrasts with the claim in [[lean-scalable-software-verification-lean-4]] that the compiler is outside the trusted base for proofs. LNSym: [[lean-lnsym-armv8-native-code-symbolic-simulator-lean]]. Trust tooling: [[lean-validating-lean-proof]].
