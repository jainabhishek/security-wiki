---
title: Verifying the Rust Standard Library
type: source
created: 2026-12-16
updated: 2026-12-16
author: Byron Cook, Remi Delmas, Zyad Hassan, Bart Jacobs, Ranjit Jhala, Rahul Kumar, Felipe R. Monteiro, Thanh Nguyen, Rebecca Rumbul, Michael Tautschnig, Celina Val, Carolyn Zech
date: 2026-06-16
source_url: https://arxiv.org/abs/2606.17374
source_path: raw/arxiv-verifying-rust-standard-library.md
source_id: S287
publisher: arXiv; NASA Formal Methods Symposium (NFM 2026)
evidence: peer-reviewed
edition: nightly-2025-10-08 toolchain snapshot; counts as of March 2026
models: []
as_of:
status:
superseded_by: []
tags: [rust, kani, verifast, flux, esbmc, unsafe, aws]
---

# Verifying the Rust Standard Library

> A peer-reviewed report on an open, crowdsourced campaign that proves the absence of some undefined behavior in the Rust standard library, with exact counts of what is and is not proved.

## Summary

AWS, the Rust Foundation, and university co-authors report a verification campaign on a fork of the Rust standard library (`core`, `alloc`, `std`: 33,955 functions at toolchain `nightly-2025-10-08`). Contributors answer 29 financially rewarded challenges. Four tools run in CI: Kani, ESBMC, VeriFast, and Flux. A Kani compiler pass named Autoharness writes proof harnesses automatically. The paper reports its results with scope limits and lists open problems.

## Key points

- Autoharness produced 16,748 harnesses. Kani verified 11,970 against its supported classes of undefined behavior (UB). 4,778 failed (missing models, timeouts, unsupported features).
- 989 functions are verified against formal function contracts (295 automatic, 694 manual). The authors call this the strongest guarantee of the campaign.
- 622 unsafe functions pass with no contract. The authors treat them as triage candidates, not strong proofs.
- 17,207 functions are skipped. 56% are skipped because they are generic.
- The campaign found no new memory-safety vulnerabilities. It found wrong `SAFETY` comments, missing `unsafe` annotations, and wrong panic documentation. All are fixed upstream.
- The Rust language team accepted contracts as an experimental feature as a result of this work.

## Practical takeaways

- To check `unsafe` code in your own Rust crates, run Kani (see [[kani]]) on harnesses for functions that contain `unsafe`. Treat a pass without a contract as weak evidence.
- Write the safety preconditions of each `unsafe fn` as machine-checked contracts, not only as `SAFETY` comments. The campaign found wrong comments this way.
- Run Miri in CI next to any proof tool. Kani does not check aliasing rules or data races; Miri does, on concrete inputs.
- Re-run proofs on every pull request, as the campaign does, so proofs do not go stale.

## Entities

[[aws]], [[kani]], [[verus]], [[cbmc]].

## Concepts

[[rust-verification]], [[formal-verification]], [[memory-safety]], [[specification-gap]], [[proof-trust-base]].

## Notable claims & data

- Scope limits stated by the authors: Kani does not detect aliasing violations, data races, invalid inline assembly, or all provenance UB. Loops are bounded unless loop contracts exist. Termination is not verified.
- "Verified" here means: Kani (CBMC back end) or the named tool, on the `nightly-2025-10-08` snapshot, for the stated UB classes only, under each harness's assumptions. Rust has no ratified formal spec, so a spec change could invalidate proofs.
- None of the tool chains is itself formally verified.
- Challenge 15 (565 SIMD intrinsics) used randomized testing, not proof. The paper says to read it as high-confidence validation.
- LLM contract synthesis is preliminary, with no precision or recall figures.

## Connections

Extends [[aws-verify-safety-rust-standard-library]] (the 2024 launch post for the same effort). Uses [[kani-rust-verifier]] and [[cbmc-bounded-model-checking-software]]. Compare [[acm-verus-practical-foundation-systems-verification]] (Verus is under review as a fifth tool) and [[google-anneal-formal-verifier-rust-built-lean-4]].
