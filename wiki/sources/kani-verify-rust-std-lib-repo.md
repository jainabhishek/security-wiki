---
title: Verify Rust Std Lib (challenge book) and repo
type: source
created: 2026-12-16
updated: 2026-12-16
author: model-checking organization contributors
date: unknown
source_url: https://model-checking.github.io/verify-rust-std/
source_path: raw/kani-verify-rust-std-lib-repo.md
source_id: S340
publisher: model-checking / Rust Foundation hosting
evidence: docs
edition: main branch and book at capture time; challenge statuses change
tags: [rust, kani, verifast, flux, esbmc, kmir, standard-library, challenges]
---

# Verify Rust Std Lib (challenge book) and repo

> The community effort to prove memory safety of the Rust standard library, run as a set of challenges with cash prizes and a rule that proofs run in CI.

## Summary

The repository is a fork of the Rust repository. It holds the standard library in `library/` as the verification target. The effort publishes challenges, each with success criteria and sometimes a reward of 10,000 or 20,000 USD. Contributors submit one pull request per solution. The proof must run in the repository's CI with an approved tool. Approved tools: Flux, ESBMC, Kani, KMIR, VeriFast (README); the book also lists RAPx. At capture, challenges 1, 3, 5, 6, 9, 11, 12, 14, and 15 showed as resolved, and challenges 2, 4, 7, 8, 10, 13, 16, and 17 showed as open.

## Key points

- Goal: automated verification that a standard library implementation is safe. Focus: memory safety and a subset of undefined behavior (book home).
- Obstacles named: no specification, no existing verification mechanism, large size, unknown scaling.
- Rewards: 10,000 USD for most challenges; 20,000 USD for challenge 5 (`linked_list`, VeriFast) and challenge 15 (SIMD intrinsics) (README table).
- Most resolved challenges used Kani. Challenge 5 used VeriFast. Challenge 15 used "testable models".
- Rule: the solution must be automated and pass in PR checks. It must not change the standard library's runtime logic unless the change is also proposed upstream (general rules).
- Review needs approval from at least two committee members. Reviewers check that harnesses include the safety conditions from code comments and the std docs.
- Tool approval can be revoked if the tool stops passing after a library update.
- The README warns that the fork is not an alternative to official Rust releases.

## Practical takeaways

- Use the "proof runs in CI as part of every PR" rule for your own verified code. The book shows how to enforce it with a workflow per tool.
- Use the challenge list to see which std types are covered. If your code calls `NonNull`, `NonZero`, `Duration`, numeric methods, or pointer arithmetic, those have Kani proofs. `String`, `CStr`, slice, and iterator functions were still open at capture time.
- If you write `unsafe` Rust, copy the pattern of contracts plus harnesses (as accepted in this repo) and run Kani in CI.
- Do not read "resolved challenge" as "whole library verified". Each challenge covers one module and one property set.

## Entities

[[kani]], [[aws]]

## Concepts

[[rust-verification]], [[memory-safety]], [[formal-verification]], [[specification-gap]]

## Notable claims & data

- 17 challenges were read in the README table. The table continues past 17; this capture did not read the rest.
- Statuses and rewards are as of 2026-12-16 and change.
- The page does not state the Kani version or the Rust version of the `library/` copy.

## Connections

- Extends [[arxiv-verifying-rust-standard-library]] and [[aws-verify-safety-rust-standard-library]], which describe the same effort.
- Extends [[arxiv-lessons-learned-so-far-community-effort-verify]], a report on lessons from the effort.
- Related to [[kani-rust-verifier]] and [[arxiv-kani-model-checker-rust]], the Kani tool sources.
- Related to [[acm-verus-practical-foundation-systems-verification]], a different Rust verification tool.
