---
title: "CBMC: Bounded Model Checking for Software"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Daniel Kroening and the CPROVER team (named contact)
date: unknown
source_url: https://www.cprover.org/cbmc/
source_path: raw/cbmc-bounded-model-checking-software.md
source_id: S305
publisher: cprover.org / Diffblue
evidence: docs
edition: CBMC 6.8.0 (current download on the page)
models: []
as_of:
status:
superseded_by: []
tags: [cbmc, model-checking, c, cpp, bounded]
---

# CBMC: Bounded Model Checking for Software

> The CBMC home page: what the C and C++ bounded model checker checks, how it works, and what changed in version 6.

## Summary

CBMC is a bounded model checker for C and C++. It checks memory safety, other undefined behavior, and user assertions. It unwinds loops to a bound and passes the result to a decision procedure: a built-in MiniSat-based solver, or an external SMT solver (Boolector, CVC5, Z3). JBMC handles Java bytecode. The page points Rust users to Kani. CBMC 6 turned on undefined-behavior checks by default.

## Key points

- Method: loop unwinding to a bound, then a decision procedure. A result is a proof only up to that bound unless loop contracts or an unwinding assertion shows the bound is enough.
- CBMC 6 changes: UB checks on by default (`--no-standard-checks` to undo); `malloc` may return `NULL` (`--no-malloc-may-fail`); calls to functions without bodies give a verification error; default verbosity 6.
- Latest download on the page: 6.8.0. Distribution packages lag: Debian trixie and Ubuntu 26.04 give 6.6.0; the Ubuntu 22.04 repository gives 5.12, which the page calls over a decade old.

## Practical takeaways

- Install CBMC 6.8.0 from the project's packages or Homebrew (`brew install cbmc`), not from an old distribution package.
- Run CBMC on C or C++ parsers and memory-handling code in CI, with a stated `--unwind` bound and unwinding assertions.
- After you upgrade from CBMC 5.x, re-run all harnesses: the default checks and `malloc` behavior changed, so old passing results may now fail.

## Entities

[[cbmc]], [[kani]].

## Concepts

[[formal-verification]], [[static-analysis]], [[memory-safety]].

## Notable claims & data

- Docs statements only. The page gives no benchmark data, and no proof-scope details beyond "bounded".
- Edition-scoped: package versions are as of 2026-12-16.
- CBMC is the back end that Kani uses for Rust (see [[arxiv-verifying-rust-standard-library]]). A soundness bug in CBMC would affect those results; the paper says none of the tool chains is itself verified.

## Connections

Back end for [[kani-rust-verifier]]. Used in the Rust standard library campaign: [[arxiv-verifying-rust-standard-library]].
