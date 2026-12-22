# Anneal: formal verifier for Rust (including unsafe) built on Lean 4 — google/anneal README (raw capture)

> Source: https://github.com/google/anneal
> Publisher: Google (google/anneal on GitHub; site anneal.rs) · Date: undated (live README; 1,213 commits, about 4.7k stars on 2026-12-16)
> Captured: 2026-12-16 via `tools/fetch_text.py` (condensed). The README was read in full; linked docs (PRINCIPLES.md, THREAT_MODEL.md) were not fetched.

## Status warning (README)

- Anneal is alpha software in rapid development. It is "not yet a trustworthy oracle for program correctness". The README says it is a useful oracle for program bugginess.

## What it is

- A formal verifier for Rust. It extends the idea "if it compiles, it works" to unsafe Rust and to properties beyond memory safety.
- You supply three things: your program, a specification of intended behavior, and a proof that the program conforms. Anneal checks them against each other and writes a human-readable receipt of what is proved, what is assumed, and what is not correct.
- Why safe Rust is not enough for unsafe code: a safe function must be memory safe for every input value. An unsafe function such as `usize::unchecked_div_exact` has a type that allows illegal values (`rhs == 0` or `self % rhs != 0`), so some type-correct values trigger undefined behavior (UB).
- Comparison table: Rust uses `cargo check`; Anneal uses `cargo anneal verify`. Contract surface: Rust types plus formal specifications. Guarantee: verified code is UB-free and obeys its stated specifications. Boundary: code outside the Rust Abstract Machine (FFI, inline assembly) is unchecked and must be axiomatized. Human review surface: specifications plus a TCB audit log.
- Alpha detail: specifications live out-of-line in Lean modules. An untrusted lowering tool in `tools/anneal-spec/` accepts Rust-style syntax. Inline Rust spec syntax is roadmap work.
- Conditional promise (footnote 3): if the code in the TCB audit log is correct, its assumptions are valid, and Anneal emits no errors in an uncompromised environment, then the verified code is UB-free and meets its specifications.

## How Anneal earns trust (three principles)

1. Keep the trusted computing base (TCB) simple, small, and auditable. Anneal separates finding a proof from checking it. Obligations are stated in Lean 4, whose small kernel checks proof terms. Untrusted tactics and proof scripts run in isolation, so a buggy or hostile proof can fail verification but cannot get a false theorem past the kernel. The TCB lives under `trusted/` and has four parts: compiler-to-MIR capture (translates rustc MIR and records compilation flags, target layout, scope); boundary and specification auditing (blocks Lean macros, elaborators, namespaces, or compiler overrides that bypass the kernel); orchestration and receipt integrity (binds sources, compiler configuration, specifications, and results into a receipt; complete review-surface reporting is still in progress); a mechanized Rust MIR semantics in Lean.
2. Ground semantics in existing authorities. Blocking CI on `main` proves refinement and fault-equivalence theorems against a pinned `lean-miri` reference model, plus correspondence proofs against a pinned `MiniRust` spec. Differential tests and fuzzing compare real `rustc` (`-O0` and `-O2`), Miri (Tree Borrows), and Anneal's MIR semantics.
3. Check continuously that the model means something. An agent-driven red-teaming harness mutates `trusted/` guards and semantic rules and attacks the capture, sandbox, and audit boundaries, to confirm that bad inputs fail closed. Structural containment: dependency boundaries that match the TCB, OS sandboxes (`bwrap` or Landlock plus seccomp on Linux) around Lean elaboration, default-deny syntactic pre-flight checks, proofs checked across independent kernels, and structural lints.

## Footnote details (state of the checks)

- On `main` today, universal `lean-miri` refinement proofs cover only the default pointer-free scalar profile (Profile v1). The experimental Profile v2 (borrowed slices, arrays, raw pointers, no pointer aliasing model) is not yet universally bridged.
- Differential harnesses (`tests/differential`, `tests/itree_diff`) compare scalar return values, observable call and branch traces, panics, aborts, divergence, and coarse UB verdicts.
- In blocking CI, `anneal-audit` enforces a Cargo workspace zone boundary (`trusted/` must not depend on `tests/` or `tools/`), default-deny pre-flight checks, proof replay through Lean's standalone kernel, and pin lints.
- Replay of proofs across independent external kernels (`nanoda` and `con-ron`) works on `main` for newer Lean toolchains (`v4.35.0+`), as an opt-in flag `--allow-unpinned-lean`.

## Agent skills

- `cargo anneal skill` prints the bundled `cargo-anneal` `SKILL.md`. `cargo anneal skill list` lists skills. With GitHub CLI's experimental `gh skill install google/anneal ... --pin` a project can install the skill; the README says to set `ANNEAL_REV` to a release tag or commit. Companion skills: spec-authoring, proof-scaling, boundary-audit.

## Other

- Licenses: BSD-2-Clause OR Apache-2.0 OR MIT. Contributions need Google's CLA. Security reports go through `SECURITY.md`.
