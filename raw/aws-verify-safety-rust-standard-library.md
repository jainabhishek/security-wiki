# Verify the Safety of the Rust Standard Library — AWS Open Source Blog (raw capture)

> Source: https://aws.amazon.com/blogs/opensource/verify-the-safety-of-the-rust-standard-library/
> Publisher: AWS Open Source Blog (author byline not shown in the fetched text) · Date: 2024-11-20 (manifest date)
> Captured: 2026-12-16 via `tools/fetch_text.py` (condensed). Whole post read.

## Introduction (no heading)

- AWS announces a community-wide effort to verify the Rust standard libraries for safety. It runs as a challenge-based contest. Each challenge sets a verification goal for part of the libraries and carries a financial reward. The Rust Foundation reviewed the plan and agreed to host it.
- Rust's compiler puts the burden of safety on the developer inside `unsafe` code. The core libraries use `unsafe` heavily, and that code is unverified.

## How is Rust unsafe?

- `unsafe` lets developers escape the compiler's guarantees for efficiency, hardware access, and legacy reasons. Safe abstractions wrap the unsafe code. Mistakes can cause undefined behavior (UB).
- Size, per the post: about 35K functions in the standard library, about 7.5K unsafe functions, and 3K safe abstractions. `core` has 21K functions, 7K unsafe, 1.7K safe abstractions.
- In the last 3 years: 57 soundness issues filed and 20 CVEs reported. 28% of the soundness issues were found in 2024. Over 90% of Rust-based products depend on the standard library.

## Verification landscape (tools listed alphabetically)

- Aeneas: translates Rust's intermediate representation to Coq, Lean, F*, and HOL4.
- Creusot: deductive verifier for safe Rust; Pearlite specification language; specs are written by hand.
- Gillian-Rust: separation-logic hybrid tool, automated for safe Rust and semi-automated for unsafe.
- Kani: bounded model checking for memory safety and user assertions; cannot guarantee unbounded verification in all cases.
- Miri: Rust interpreter with UB checks; under-approximating, good with strong test coverage; used by the Rust project.
- Prusti: deductive verification of functional correctness for safe Rust.
- Verus: SMT-based; can handle some unsafe code such as raw pointers and ref cells.
- Why it is hard: no specification, no existing verification mechanism in the ecosystem, large size, unknowns of scalable verification.

## Crowd-sourcing the verification

- Focus: memory safety and a subset of UB. Challenges are open to anyone. The effort is tool-agnostic. Goal: several tools used continuously, not as one-off events.
- AWS works with the Rust language team to add function and loop contracts to mainline Rust. A fork of the standard library repository holds all solutions and artifacts (`verify-rust-std`).
- Challenge types: (1) write contracts for part of the library; (2) specify and verify part of it; (3) add new tools or techniques.
- At announcement time over 20 students, academics, and researchers took part.
- Example challenge: prove memory safety and absence of UB for `std::string::String`. The post shows `insert`, a safe method that calls `unsafe { self.insert_bytes(idx, bits); }` after `assert!(self.is_char_boundary(idx))`.
- An ESBMC pull request adds that tool for Rust. A technical review committee (open to anyone by pull request) reviews all work. A rewards committee disburses rewards.
- Call to action: join as reviewer, prover, or tool author on GitHub.
