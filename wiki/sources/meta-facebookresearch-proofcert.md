---
title: facebookresearch/proofcert
type: source
created: 2026-12-16
updated: 2026-12-16
author: Meta (facebookresearch contributors)
date: 2026-12
source_url: https://github.com/facebookresearch/proofcert
source_path: raw/meta-facebookresearch-proofcert.md
source_id: S373
publisher: Meta (GitHub)
evidence: docs
edition: Lean v4.35.0; CompCert 3.17 semantics (Csem)
tags: [proofcert, lean, compcert, csem, undefined-behavior, trusted-base, c]
---

# facebookresearch/proofcert

> The verifier behind code-proof's cert lane. It proves in Lean 4 that a C file has no undefined behavior and meets a spec, against CompCert 3.17's C semantics, and it documents exactly which files you must trust.

## Summary

ProofCert ports CompCert 3.17's C semantics (`Csem`) and memory model to Lean 4. A C exporter turns C files into Lean terms. A weakest-precondition calculus proves the function satisfies its spec and has no undefined behavior. The README requires Lean v4.35.0 and replays the proofs in the Lean kernel with `tools/replay.sh`. A trusted-base document lists the modules a reader must read, with line counts measured on 2026-11-20. Results are stated only in `Csem` terms. Signed overflow wraps in `Csem`, so "no undefined behavior" does not cover it.

## Key points

- Claim: proves "no undefined behaviour" and a functional spec for C, against CompCert 3.17 `Csem` ported to Lean (README).
- Lean version: `leanprover/lean4:v4.35.0`, core only, no external Lean dependencies.
- Two exporters: Rust `csyntax2sexp-rs` (default) and OCaml/Rocq `csyntax2sexp-lgpl` (optional). `check-exporters.sh` cross-checks them.
- Trusted modules include `CsemTCB.lean` (513 lines), `CallRun.lean` (64), `NameIdent.lean` (70), `CsemTCBLibState.lean` (230), `CsemTCBPreCover.lean` (179), `CsemTCBMem.lean` (53), and `CsemTCBAnyWF.lean` (83). They hold definitions and statements.
- `CSem_safe S p`: no reachable stuck `Csem` state, for every evaluation order. `CSem_fun_spec_holds`: partial correctness at every reachable call.
- Non-vacuity and coverage witnesses check that preconditions are reachable. The document marks them "vacuity only" or "coverage only", not soundness.
- Licenses: CompCert-derived files LGPL-2.1-or-later; the rest Apache-2.0.

## Practical takeaways

- To use ProofCert for a security-critical C parser: run `lake build` and `tools/replay.sh -j 8` in CI, and keep the C exporter output in the repository.
- Read `TRUSTED_BASE.md` before you accept a result. Review each spec file for the specification gap: the proof says only what the statements say.
- Remember that signed overflow wraps in `Csem`. Add a separate check if overflow matters to you.
- Remember that a proof about `Csem` is not a proof about a gcc or clang binary. The toolchain overview page, which this capture did not read, addresses what the guarantee means for a binary.

## Entities

[[code-proof]], [[lean]], [[meta]], [[rocq]]

## Concepts

[[formal-verification]], [[proof-trust-base]], [[specification-gap]], [[memory-safety]], [[ai-assisted-formal-verification]]

## Notable claims & data

- Line counts of trusted modules are from 2026-11-20 and may change.
- The README names no list of C programs proved. The proofs in other sources (code-proof) are the use case.
- This capture read the first part of the 22,025-character trusted-base document and skimmed the rest.
- The 2026 Lean kernel bug was fixed after v4.31.0. This repository names v4.35.0, and the replay step runs the kernel on the proof files.

## Connections

- Used by [[meta-facebookresearch-code-proof]] in the cert lane.
- Related to [[princeton-verified-software-toolchain]], which also builds on CompCert C semantics, in Rocq.
- Related to [[lean4checker]] and [[lean-comparator]], independent checkers for Lean proofs, which complement the replay step.
