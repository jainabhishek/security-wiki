---
title: Lean Kernel Arena
type: source
created: 2026-12-16
updated: 2026-12-16
author: Lean FRO
date: undated
source_url: https://arena.lean-lang.org/
source_path: raw/lean-kernel-arena.md
source_id: S332
publisher: Lean FRO
evidence: docs
edition: Round in progress; `official` kernel at Lean v4.35.0
tags: [lean, kernel, independent-checkers, benchmark, soundness-tests]
---

# Lean Kernel Arena

> A live page that tests and benchmarks independent proof checkers for Lean against a suite of valid and invalid proofs.

## Summary

The arena runs each submitted Lean kernel on a test suite. Invalid proofs must be rejected, valid proofs accepted, and corner cases may go either way. Checkers sort first by wrongly accepted invalid proofs, then wrongly rejected valid proofs, then time on the mathlib test. The page lists about 41 checkers on 2026-12-16, with the official kernel at v4.35.0. Top entries reject all 98 invalid tests and accept all 150 valid ones. Several others wrongly accept some invalid proofs. Speed on the mathlib test ranges from 48.8 seconds to about 51 minutes. The test suite is downloadable (140 good and 98 bad tests, excluding files above 10 MB).

## Key points

- Scoring order: wrong accepts, wrong rejects, mathlib time, declined tests.
- Speed is virtual CPU time at 6.0 Ginstr/s, so figures compare across machines.
- Results are comparable only within a round.
- The project wants more tests that should be rejected.
- Data downloads: `lean-arena-tests.tar.gz` (8.4 MB) and `results.json` (11.6 MB).

## Practical takeaways

- If you rely on Lean proofs for a security claim, ask for a check with at least one independent kernel that has no wrong accepts on the arena suite, and record the kernel name and version with the claim.

## Entities

[[lean]], [[lean-fro]]

## Concepts

[[proof-trust-base]], [[formal-verification]], [[ai-red-teaming]]

## Notable claims & data

- The page is live and changes with each round. Counts in this summary are as of the capture on 2026-12-16 and the flattened table text could not be fully aligned, so per-checker numbers are not recorded.
- The tarball lists 140 good tests while the table shows 150 valid proofs accepted; the tarball excludes tests above 10 MB.

## Connections

Trust stack: [[lean-comparator]], [[lean4checker]], [[lean-validating-lean-proof]]. Kernel bug: [[lean-postmortem-kernel-soundness-bug-14576]], [[oss-security-lean-4-kernel-soundness-bug]]. Other kernels named in [[lean-theorem-proving-industry-lean]]. Related research: [[arxiv-much-can-you-trust-lean-4-hardware]].
