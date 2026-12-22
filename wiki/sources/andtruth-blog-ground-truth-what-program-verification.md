---
title: "&Truth blog: Ground Truth, Standing on the Shoulders of Giants, What Program Verification Does"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Chris Hsu, Clark Barrett, Ilya Sergey
date: 2026-10-29
source_url: https://andtruth.com/blog/
source_path: raw/andtruth-blog-ground-truth-what-program-verification.md
source_id: S385
publisher: "&Truth PBC"
evidence: vendor-claim
tags: [lean, program-verification, ai-proofs, andtruth, veri-coding, specification]
---

# &Truth blog: Ground Truth, Standing on the Shoulders of Giants, What Program Verification Does

> Three launch posts from a company that sells AI-driven program verification on Lean. The third post is a clear primer on what a proof of a program does and does not say.

## Summary

&Truth PBC published three posts on 2026-10-29. "Ground Truth" (Chris Hsu) argues that AI safety depends on provably correct code and that AI has made proof cheap enough to use. "Standing on the Shoulders of Giants" (Clark Barrett) is a history of provers, SMT solvers, and separation logic. "What Program Verification Does" (Ilya Sergey) works through Turing's 1949 factorial example, with loop invariants and a Lean theorem. The statistics in the first post come from third-party reports that the company cites; this capture did not check them. The posts are marketing for the company's product plus teaching material, so claims about the product are `vendor-claim`.

## Key points

- Testing gives confidence on the cases checked; proof covers every input "under stated assumptions".
- Trust moves to the checker. The company says Lean's checker is small and does not care whether a person or an AI wrote the proof (see [[proof-trust-base]] for the limits).
- "A proof is only as meaningful as the requirements it checks." The company says it builds the formal vocabulary to state requirements for real-world code.
- Primer example: the program's spec holds only if arithmetic is exact; real C `int` has a range, so more assumptions are needed.
- A loop-bound slip (`s <= r` to `s < r`) passes a test at input 1 and fails at input 2. A proof of the invariant catches it.
- The cited figures: 75% of Google's new code AI-generated; 14,959 vulnerabilities published in September 2026; seL4 proof about 20 person-years for about 8,700 lines. All are quoted by &Truth from other sources.

## Practical takeaways

- Use the Sergey post to teach engineers what a "verified" claim needs: a spec, assumptions, and a checker. Ask for all three in any vendor claim.
- Write the exact assumptions next to any proof you commission: integer model, memory model, concurrency, I/O.
- Keep tests. The first post argues proof beats tests. A proof holds only under its stated assumptions, and tests help check those assumptions against real builds.

## Entities

[[lean]], [[lean-fro]], [[sel4]], [[darpa]].

## Concepts

[[formal-verification]], [[ai-assisted-formal-verification]], [[specification-gap]], [[proof-trust-base]], [[ai-generated-code-risks]].

## Notable claims & data

- &Truth says AI formalized the complete proof of Fermat's Last Theorem in Lean in 11 days and that a Lean version of zlib was proved with Claude. These are the company's reports of other people's work.
- The post says cryptographic code with machine-checked proofs secures most encrypted Chrome connections. This is an unverified statement here.
- The posts do not name a Lean version or discuss the 2026 Lean kernel bug.

## Connections

Same field and some of the same authors as [[arxiv-automating-bitvector-finite-field-equivalence-proofs-lean]] (Barrett). Compare vendor claims in [[axiom-openssl-formally-verified]], [[harmonic-aristotle-found-fixed-memory-safety-bugs-widely]], and [[math-inc-abstraction-considered-helpful]]. Mentions the same lineage as [[sel4-formal-verification-os-kernel]] and [[darpa-provers-pipelined-reasoning-verifiers-enabling-robust-systems]].
