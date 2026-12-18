---
title: "The Lean FRO Year 4 - Part 1 Roadmap (Sep 2026 to Feb 2027)"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Lean FRO
date: 2026-08
source_url: https://lean-lang.org/fro/roadmap/y4-1/
source_path: raw/lean-fro-year-4-part-1-roadmap.md
source_id: S284
publisher: Lean FRO
evidence: vendor-claim
edition: Year 4 Part 1 roadmap, September 2026 to February 2027
models: []
as_of:
status:
superseded_by: []
tags: [lean, roadmap, trust, lake-check, comparator, nanoda]
---

# The Lean FRO Year 4 - Part 1 Roadmap (Sep 2026 to Feb 2027)

> The Lean FRO's six-month plan, with a "Trust" section that makes independent proof re-checking a routine step after the 2026 kernel bug.

## Summary

The FRO moves from yearly to six-month roadmaps. The plan covers user interface tools, trust, scalability, proof automation, the standard library, tooling, three AI projects, and the compiler. For security readers the key part is "Trust": new `lake check` commands, Comparator in the Lean distribution, and more independent kernels. These are plans, not delivered features. The page shows no date; the FRO history page gives August 2026.

## Key points

- Trust plan: `lake check` (re-check with the official kernel and the Comparator prelude checks), `lake check <kernel>` (use another checker such as nanoda), `lake check --paranoid` (use every kernel shipped with Lean, including new independent kernels). Comparator will ship with Lean.
- A mode where `lake build` skips the official kernel checks and only writes `.olean` files, so users run `lake check` for validation. The aim is clear separation of what `lake build` guarantees.
- Follow-up to postmortem for issue 14576: harden kernel invariants, work with AI research teams, support new external kernels.
- Software verification: finish new `do` notation (with intrinsic verification), improve the verification-condition generator, improve `SymM` (used by Velvet and, later, Aeneas).
- Proof automation: `grind` and `bv_decide` used together, fast failure with a reason, documentation usable by AI agents.
- AI projects: Tau Ceti (AI-written mathematics reviewed by AI against open rubrics), Hex (verified computational algebra with human-written specifications and AI-written code and proofs), Palomar (registry of Lean-verified results).
- `lean-beam` becomes a product: how AI agents talk to Lean, distributed with Lean.
- Nerodia: Lean/Python FFI, with Python as the priority.
- No debugger investment; compiler implementation starts in early 2027.

## Practical takeaways

- Plan to add an independent re-check step to any pipeline that uses Lean proofs as evidence: export the development and check it with a second kernel (nanoda) and Comparator. The roadmap says tooling for this (`lake check`) is planned for September 2026 to February 2027, so check which commands exist in your Lean version before you depend on them.
- Do not treat a successful `lake build` as proof of correctness. The roadmap itself separates building from checking.
- Record in your evidence which kernels re-checked the proof, with versions.
- Watch the "spec-driven development" pattern in Hex: humans write specifications, AI writes code and proofs. The proof covers only what the specification states (see [[specification-gap]]).

## Entities

[[lean-fro]], [[lean]], [[aeneas]], [[aws]], [[microsoft]]

## Concepts

[[proof-trust-base]], [[formal-verification]], [[ai-assisted-formal-verification]], [[specification-gap]], [[rust-verification]]

## Notable claims & data

- `vendor-claim`: all items are plans. No delivery dates inside the six months are given.
- The FRO names AI agents as users of `grind`, `bv_decide`, and `lean-beam`, and says AI-generated proofs are a major source of their use.
- Lean claims need a version: this roadmap does not name a Lean version for the planned `lake check` commands.

## Connections

Follows [[lean-postmortem-kernel-soundness-bug-14576]] and [[oss-security-lean-4-kernel-soundness-bug]]. Related Lean trust tools: [[lean-comparator]], [[lean4checker]], [[lean-kernel-arena]]. Background: [[lean-fro]]. Aeneas/Rust: [[arxiv-scaling-verification-cryptographic-software-aeneas-rust-lean]].
