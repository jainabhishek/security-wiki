---
title: "Verus: A Practical Foundation for Systems Verification"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Andrea Lattuada, Travis Hance, Jay Bosamiya, Matthias Brun, Chanhee Cho, Hayley LeBlanc, Pranav Srinivasan, Reto Achermann, Tej Chajed, Chris Hawblitzel, Jon Howell, Jacob R. Lorch, Oded Padon, Bryan Parno
date: 2024-11-15
source_url: https://dl.acm.org/doi/10.1145/3694715.3695952
source_path: raw/acm-verus-practical-foundation-systems-verification.md
source_id: S290
publisher: ACM SOSP 2024
evidence: peer-reviewed
edition: SOSP 2024 paper; Verus as evaluated in 2024
models: []
as_of:
status:
superseded_by: []
tags: [verus, rust, smt, systems-verification, sosp]
---

# Verus: A Practical Foundation for Systems Verification

> The SOSP 2024 paper that presents Verus as a verifier for systems code in Rust, with five case studies and speed comparisons with other verifiers.

## Summary

Verus checks Rust code against specifications by sending small queries to the Z3 SMT solver. Rust's ownership types remove most memory reasoning. Verus adds optimized semi-automated proof, a fully automated mode for the EPR fragment, support for bit and nonlinear arithmetic, and VerusSync for multi-threaded code. The authors report 3-61 times faster verification than other tools on millibenchmarks. They verify an OS page table, a persistent-memory log, a memory allocator, a distributed-system component, and a node-replication library: 6.1K lines of implementation and 31K lines of proof. Text was read from an author-hosted PDF; ACM blocks the fetch tool.

## Key points

- Trusted base per the authors: top-level specifications, the Verus verifier, the solvers, and the Rust compiler.
- Page table: 400 lines of code, 5,329 lines of proof (13.3 : 1). Persistent-memory log: verified in 12 seconds, ratio 3.9.
- IronKV port: 95% smaller SMT queries and 10 times faster. Node replication: two orders of magnitude faster verification.
- The verified allocator is about 3.1K lines against about 10K for mimalloc. It runs 8 of 19 benchmarks and is not at parity.
- Verus supports a subset of `unsafe` Rust (raw pointers) and rejects the rest.

## Practical takeaways

- For systems code in Rust where you need functional proofs, plan for proof code that is several times larger than the code (3.9 : 1 to 13.3 : 1 in these cases).
- Run Verus in CI so a broken proof shows up with each change. The authors verify whole projects in seconds to minutes.
- Review the specification and the trusted base (Z3, Verus, rustc) as part of any proof claim.

## Entities

[[verus]], [[microsoft]], [[aws]].

## Concepts

[[rust-verification]], [[formal-verification]], [[proof-trust-base]], [[specification-gap]], [[memory-safety]].

## Notable claims & data

- Evidence is the authors' own measurements on their own case studies. The "3-61 times faster" figure compares small millibenchmarks. Peer reviewed at SOSP 2024.
- A Verus proof covers the Rust source under the Verus and Rust compiler versions used. It does not prove the compiled binary or the solver.
- Source text came from the author-hosted PDF at CMU, not the ACM page.

## Connections

Docs for the same tool: [[verus-tutorial-reference]]. Considered as a fifth tool in [[arxiv-verifying-rust-standard-library]]. Rust alternatives: [[kani-rust-verifier]], [[arxiv-aeneas-rust-verification-functional-translation]]. Listed in [[aws-verify-safety-rust-standard-library]].
