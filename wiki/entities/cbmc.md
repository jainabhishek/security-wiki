---
title: CBMC
type: entity
subtype: product
created: 2026-12-16
updated: 2026-12-16
tags: [formal-verification, model-checking, c, memory-safety, aws]
---

# CBMC

> CBMC is a bounded model checker for C and C++. AWS runs CBMC proofs in CI on its C libraries.

## Overview

CBMC unwinds loops to a bound and passes the result to a SAT or SMT solver. A result is a proof only up to that bound, unless loop contracts or an unwinding assertion show the bound is enough ([[cbmc-bounded-model-checking-software]], `docs`).

## Key facts

- Current version on the home page: CBMC 6.8.0. Distribution packages lag: Debian trixie and Ubuntu 26.04 give 6.6.0, and the Ubuntu 22.04 repository gives 5.12 ([[cbmc-bounded-model-checking-software]]).
- CBMC 6 turned on undefined-behavior checks by default. FreeRTOS uses v5.95.1 and so misses defaults added in v6.0.0 ([[cbmc-bounded-model-checking-software]], [[arxiv-small-harnesses-default-checks-limited-coverage-bounded]]).
- AWS C Common: one engineer and two interns specified 171 entry points in 24 weeks and found 83 issues. Median harness time was 88 seconds. The proofs cover functions behind 98% of Encryption SDK calls into the library ([[aws-code-level-model-checking-software-development-workflow]], `peer-reviewed`).
- The AWS-LC project moves C proofs to CBMC for `mlkem-native` and `mldsa-native` ([[aws-lc-verification-specs-proofs-aws-libcrypto]], `docs`).
- Kani sends Rust to CBMC ([[arxiv-kani-model-checker-rust]]). Harmonic cites CBMC-class tools as open alternatives for C ([[harmonic-aristotle-found-fixed-memory-safety-bugs-widely]]).
- In a study of 2,005 artifacts, 96.9% of CBMC artifacts keep default checks on, and harnesses have a median of 7 lines ([[arxiv-small-harnesses-default-checks-limited-coverage-bounded]], `preprint`).

## Relationships

- Used by [[kani]]. Peers for C: [[frama-c]], [[saw-and-cryptol]].
- Concepts: [[memory-safety]], [[formal-verification]], [[static-analysis]].

## Appears in

- [[cbmc-bounded-model-checking-software]], [[aws-code-level-model-checking-software-development-workflow]], [[aws-lc-verification-specs-proofs-aws-libcrypto]], [[arxiv-kani-model-checker-rust]], [[arxiv-small-harnesses-default-checks-limited-coverage-bounded]], [[kani-rust-verifier]]

## Contradictions / open questions

- The AWS CI paper dates from 2020 (CBMC 5.x era). The wiki has no source on CI cost or proof upkeep with CBMC 6.
