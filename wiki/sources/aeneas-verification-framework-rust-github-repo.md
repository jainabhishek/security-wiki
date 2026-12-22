---
title: Aeneas, a Verification Framework for Rust (site and GitHub repo)
type: source
created: 2026-12-16
updated: 2026-12-16
author: AeneasVerif
date: unknown
source_url: https://aeneasverif.github.io/
source_path: raw/aeneas-verification-framework-rust-github-repo.md
source_id: S301
publisher: AeneasVerif
evidence: docs
edition: live README, read 2026-12-16 (backends F*, Coq, HOL4, Lean)
models: []
as_of:
status:
superseded_by: []
tags: [aeneas, rust, lean, charon, tooling]
---

# Aeneas, a Verification Framework for Rust (site and GitHub repo)

> The project page and README for Aeneas: what it translates, the commands to run it, and the limits it lists today.

## Summary

The AeneasVerif organization hosts Aeneas, a toolchain that verifies Rust programs in a proof assistant. Charon compiles a crate to an LLBC file. Aeneas translates that file to a pure functional model for F*, Coq, HOL4, or Lean. Lean is the main backend. The README says Aeneas handles a subset of safe Rust and that separation-logic work will add unsafe code and concurrency.

## Key points

- Workflow: `charon cargo --preset=aeneas` produces an `.llbc` file. Then `./bin/aeneas -backend lean LLBC_FILE` writes Lean files.
- Lean and HOL4 are the most mature backends. They support partial functions and extrinsic termination proofs.
- Models of external functions go in `FunsExternal.lean` (use `-split-files`). These models are trusted assumptions.
- The README says to pin a commit with `rev` in `lakefile.toml`, because updates can break a project.
- Limits today: nested-loop `return`/`break`, generics instantiated with `&mut`, unsafe code, concurrency.

## Practical takeaways

- To try Aeneas, pin both `charon-pin` and the Aeneas `rev` in your lake file, and keep hand-written external models in version control. Review them as part of the proof's trusted base.
- Check your Rust code against the limit list before you plan a proof: unsafe code, concurrency, and some loop forms are out of scope.

## Entities

[[aeneas]], [[lean]], [[fstar-and-hacl-star]], [[rocq]].

## Concepts

[[rust-verification]], [[formal-verification]], [[proof-trust-base]].

## Notable claims & data

- Docs describe behavior as of the live README, with no version number. Re-check before quoting.
- The README names no benchmark or adoption figures. Production use is documented elsewhere ([[microsoft-verifying-rust-cryptography-symcrypt-standards-code]]).

## Connections

Implements the method in [[arxiv-aeneas-rust-verification-functional-translation]] (which had only an F* backend). Compare [[google-anneal-formal-verifier-rust-built-lean-4]] and [[kani-rust-verifier]].
