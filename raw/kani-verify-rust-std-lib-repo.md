# Verify Rust Std Lib (challenge book) and repo — model-checking / Rust Foundation (raw capture)

> Source: https://model-checking.github.io/verify-rust-std/
> Publisher: model-checking organization (GitHub), with the Rust Foundation and an AWS initiative · Date: undated
> Captured: 2026-12-16 via `python3 -I tools/fetch_text.py` (condensed paraphrase).
> Pages read: https://model-checking.github.io/verify-rust-std/ · .../challenges.html · .../tools.html · .../general-rules.html · https://github.com/model-checking/verify-rust-std

## Introduction (book home)

- The "Verify Rust Standard Library effort" targets automated verification that a given Rust standard library implementation is safe.
- Reasons it is hard: no specification, no existing verification mechanism in the Rust ecosystem, a very large problem, and unknowns about scalable verification.
- It is meant as a community effort. A contest with a series of challenges focuses on memory safety and a subset of undefined behaviors. Each challenge can carry a financial award, paid on completion.
- Work areas: improve the core verification mechanism, create techniques for scalable verification, and apply techniques to unverified parts.

## Repository README

- The repository is a fork of the official Rust repository, made only to verify the standard library. It "should not be used as an alternative" to official Rust releases.
- The `library/` folder holds the verification target. It is updated periodically to follow upstream Rust.
- Accepted tools: Flux, ESBMC, Kani, KMIR, and VeriFast (the book's tool page also lists RAPx and "VeriFast for Rust").
- Rust Foundation support is noted in the README.
- Challenge table (reward, status at capture time):
  - 1 Verify core transmuting methods: 10,000 USD, resolved, with Kani.
  - 2 Memory safety of core intrinsics using raw pointers: 10,000 USD, open.
  - 3 Raw pointer arithmetic: no reward, resolved, Kani.
  - 4 Memory safety of BTreeMap `btree::node`: 10,000 USD, open.
  - 5 Functions over inductive data type `linked_list`: 20,000 USD, resolved, VeriFast.
  - 6 Safety of `NonNull`: resolved, Kani.
  - 7 Atomic types and intrinsics: 10,000 USD, open.
  - 8 Contracts for SmallSort: 10,000 USD, open.
  - 9 Safe abstractions for `core::time::Duration`: resolved, Kani.
  - 10 Memory safety of `String`: 10,000 USD, open.
  - 11 Numeric primitive types: resolved, Kani.
  - 12 Safety of `NonZero`: 10,000 USD, resolved, Kani.
  - 13 Safety of `CStr`: 10,000 USD, open.
  - 14 Primitive conversions: resolved, Kani.
  - 15 Contracts and tests for SIMD intrinsics: 20,000 USD, resolved, "testable models".
  - 16 Safety of Iterator functions: 10,000 USD, open.
  - 17 Safety of slice functions: 10,000 USD, open.
  - The table continues beyond challenge 17; this capture read only the first 17 rows shown.

## General rules

- Verification target: the `library/` copy of the standard library.
- Each challenge has a tracking issue. A solution is one pull request that runs in CI.
- Minimum requirements: submitted as a PR; the contributor confirms they can license it; the check is automated and passes in PR CI; only approved tools; no impact on standard library runtime logic unless the change is also proposed upstream.
- Tools must first be approved through a "Tool Application" issue. Then a PR adds a workflow that runs the tool on the library and an entry in the "Approved Tools" section. Approval can be revoked if a tool stops passing after a library update.
- Review: a committee, with at least two committee approvals per pull request. Reviewers check that the solution meets the challenge criteria, that contracts and harnesses include the safety conditions from the code comments and std docs, and that the code is of adequate quality.
- Current focus is safety verification. Pre- and post-conditions for functional correctness are accepted if they do not hurt safety verification (no over-constraining of inputs, no excess run time).
