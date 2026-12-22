---
title: Lean
type: entity
subtype: product
created: 2026-12-16
updated: 2026-12-22
tags: [formal-verification, proof-assistant, lean-4, kernel, trusted-base]
---

# Lean

> Lean 4 is a programming language and proof assistant. A small kernel checks every proof, and most 2026 AI proof work on real code uses it.

## Overview

Lean lets a team write code and proofs about that code in one language ([[lean-4-homepage]]). Every tactic produces a proof term. The kernel checks that term. A bug in a tactic cannot make Lean accept a false theorem unless the kernel or the logic is wrong ([[lean-language-reference]], `docs`). The Lean FRO maintains Lean ([[lean-fro]]).

Lean now carries most of the AI-written proof work in the wiki. Examples are [[alphaproof-code]], [[lean-openssl]], [[aristotle]], [[code-proof]], [[cedar]], and the SymCrypt work with [[aeneas]]. The wiki rule is that a Lean claim names the Lean version and the checker. Many sources do not.

## Key facts

- Current version: the live Lean manual covers Lean 4.37.0. The page has no release date ([[lean-language-reference]]). The two Lean books in the wiki cover 4.33.0, and the Kernel Arena runs the `official` kernel at v4.35.0 ([[lean-kernel-arena]]).
- Trust checks, in rising strength: build the module, `#print axioms`, `leanchecker --fresh` (the manual uses the old name, `lean4checker`), then `lake comparator --paranoid` with several independent kernels. The manual says no check tells you whether the theorem statement is the one you meant ([[lean-validating-lean-proof]], `docs`).
- Expected axioms are `propext`, `Classical.choice`, and `Quot.sound`. Any `sorryAx`, `_native` axiom, or custom axiom needs review ([[lean-validating-lean-proof]]).
- `bv_decide` calls the CaDiCaL SAT solver and checks an LRAT certificate. It arrived in Lean 4.12.0 on 2024-10-03 and uses the `Lean.ofReduceBool` axiom, so the compiler joins the trusted base ([[lean-4-12-0-release-post]]). The manual says Lean 4.35.0 removed the `Lean.trustCompiler` machinery ([[lean-validating-lean-proof]]).
- `leanchecker` ships in every toolchain from v4.28.0 and replays `.olean` files through the same kernel. It detects environment tampering. It is not an independent verifier ([[lean4checker]]). The `comparator` tool moved into core as `lake comparator` in v4.35.0 ([[lean-comparator]]).
- The Kernel Arena tests about 41 independent checkers. The top rows reject all 98 invalid test proofs and accept all 150 valid ones ([[lean-kernel-arena]]).
- 2026 kernel bug (issue 14576): the kernel accepted a bad projection in a nested inductive type. A malicious metaprogram could forge a proof of `False` with no axioms. It affects Lean up to and including v4.31.0. The fix is in `nightly-2026-07-29` ([[oss-security-lean-4-kernel-soundness-bug]], `advisory`). The Lean FRO postmortem is dated 2026-08-01 ([[lean-postmortem-kernel-soundness-bug-14576]], `vendor-claim`). See [[proof-trust-base]].
- A December 2026 audit of 12 Lean hardware projects counted 14,294 theorems. Of these, 86.6% are kernel-only, 1,303 use `native_decide`, and 174 depend on `sorry` ([[arxiv-much-can-you-trust-lean-4-hardware]], `preprint`).
- Automation: `grind`, `mvcgen` (weakest-precondition tactic for imperative code), and `SymM`. The Lean FRO reports that `SymM` scales linearly on a test challenge where default tactics fail before n=700 ([[lean-scalable-software-verification-lean-4]], `vendor-claim`).

## Relationships

- Maintainer: [[lean-fro]]. Funders and users: [[aws]], [[microsoft]], [[google]], [[meta]], [[harmonic]], [[axiom-math]].
- Tools that target Lean: [[aeneas]] (Rust to Lean), [[aristotle]], [[alphaproof-code]], [[code-proof]], [[lean-openssl]].
- Rust verifiers that use Lean: Anneal ([[google-anneal-formal-verifier-rust-built-lean-4]]). Alternatives: [[rocq]], [[isabelle]], [[verus]].
- Concepts: [[formal-verification]], [[proof-trust-base]], [[specification-gap]], [[ai-assisted-formal-verification]], [[rust-verification]].

## Appears in

- [[lean-4-homepage]], [[lean-language-reference]], [[lean-validating-lean-proof]], [[lean-kernel-arena]], [[lean4checker]], [[lean-comparator]]
- [[oss-security-lean-4-kernel-soundness-bug]], [[lean-postmortem-kernel-soundness-bug-14576]], [[lean-4-12-0-release-post]]
- [[arxiv-much-can-you-trust-lean-4-hardware]], [[lean-scalable-software-verification-lean-4]], [[lean-verifying-imperative-programs-mvcgen]]

## Contradictions / open questions

- The oss-security advisory (2026-08-02) says the forged proof passed Nanoda, and that `leanchecker` also accepted it ([[oss-security-lean-4-kernel-soundness-bug]]). The postmortem (2026-08-01) says only a week-old Nanoda accepted it, because Nanoda had a separate bug, and that independent checking works when checkers are current ([[lean-postmortem-kernel-soundness-bug-14576]]). The two root-cause descriptions also differ.
- The Lean homepage and the Cedar page describe the kernel guarantee without a version or property ([[lean-4-homepage]], [[lean-powers-secure-software-aws-cedar-s]]). The &Truth post says a proof is only as meaningful as the requirements it checks ([[andtruth-blog-ground-truth-what-program-verification]]). The Lean validation page says Lean cannot tell whether a statement is the intended one ([[lean-validating-lean-proof]]). None of these pages mentions the 2026 kernel bug.
- Version claims differ by page: 4.37.0 in the manual, 4.33.0 in the books, 4.35.0 in the Arena and in several repositories. The wiki does not know which version each AI result used.
