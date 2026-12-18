# facebookresearch/proofcert — Meta (raw capture)

> Source: https://github.com/facebookresearch/proofcert
> Publisher: Meta (GitHub) · Date: 2026-12 (repository; no exact date on page)
> Captured: 2026-12-16 via `python3 -I tools/fetch_text.py` (condensed paraphrase).
> Pages read: the repository page; the README (raw.githubusercontent.com/.../README.md); `verifier/docs/toolchain/TRUSTED_BASE.md` (first part of 22,025 characters; the rest was skimmed).

## README

- ProofCert proves in Lean 4 that a C program has no undefined behavior and meets its functional specification, against CompCert 3.17's formal C semantics (`Csem`) ported to Lean.
- C files reach Lean through the default Rust exporter `csyntax2sexp-rs`, or an optional OCaml/Rocq exporter `csyntax2sexp-lgpl`.
- Needs Lean `leanprover/lean4:v4.35.0`, Lean core only. Quick start: `cd verifier && LEAN_NUM_THREADS=4 lake build`, then `tools/replay.sh -j 8` (kernel replay). A script `verifier/tools/check-exporters.sh` cross-checks the two exporters on a C file.
- Layout: `compcert-port/` (Lean port of `Csem`, memory model, s-expression loader, Rust exporter), `verifier/` (trusted statement vocabulary, weakest-precondition calculus in `CsemDirect/`, provenance and non-vacuity checkers, scaffolding), `exporter/`, `tools/`.
- Docs: "Proving a C function", "Well-formedness guide", "Toolchain overview", "Trusted computing base".
- Licenses: CompCert-derived files are LGPL-2.1-or-later; the rest is Apache-2.0. No file falls under CompCert's INRIA non-commercial license.
- Related: facebookresearch/code-proof (the agent skill that uses ProofCert in its cert lane) and lean-compcert (full Lean 4 port of CompCert 3.17).

## Trusted base document (TRUSTED_BASE.md)

- Rule: a per-program C-level result is stated only in `Csem` terms. Trusted files contain definitions and statements only, with no internal toolchain notions (the weakest-precondition judgement, `SpecOK`, memory injections).
- Trusted modules (line counts measured 2026-11-20):
  - `CsemTCB.lean` (513 lines): `CSem_eval_call`, `CSem_call_returns`, `CSem_spec_holds`, `CSem_fun_spec_holds`, `CSem_safe`, `CSem_call_safe`, `CSem_fun_safe`, plus any-client vocabulary (`CFunDef`, `CGlobDef`, `CLib`, `Isolated`, `ContainsC`).
  - `CallRun.lean` (64): `RunUntil`. `NameIdent.lean` (70): the identifier of a C name under CompCert's `-canonical-idents`. The properties of that encoding are proved (injective on ASCII names), not trusted.
  - `CsemTCBNonVacuity.lean` (50) and `CsemTCBReturns.lean` (73): non-vacuity and may-terminate statements; they matter for vacuity only.
  - `CsemTCBLibState.lean` (230): contracts for library APIs with internal state. `CsemTCBPreCover.lean` (179) and `CsemTCBMem.lean` (53): coverage and memory predicates (`ArrayAt`, `ArrayRO`, `Modifies`, `WritableAt`).
  - `CsemTCBAnyWF.lean` (83): any-client forms, with scope premise `SafeCAcceptedWF`. The premise decides only which clients are covered.
- Meaning of the main statements: `CSem_safe S p` means no reachable stuck `Csem` state (no undefined behavior relative to `S`, every evaluation order). `CSem_fun_spec_holds` is partial correctness for the named function at every reachable call. "Undefined behavior" is relative to CompCert C; signed overflow wraps in `Csem`.
- A pre-condition coverage witness (`PreCovers`) shows the precondition is not vacuous: coverage, not soundness.
