# The Lean FRO Year 4 - Part 1 Roadmap (Sep 2026 to Feb 2027) — Lean FRO (raw capture)

> Source: https://lean-lang.org/fro/roadmap/y4-1/
> Publisher: Lean FRO · Date: 2026-08 (the page shows no date; the FRO history page lists its publication in August 2026)
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200; whole page read). Condensed paraphrase.

## Introduction (no heading)

- The roadmap covers September 2026 to February 2027. The FRO switches from yearly to six-month roadmaps because the field changes too fast.

## UX: Workbench, Verso, and Verso Blueprints

- Move prototypes to mature tools. Verso makes PDFs and interactive web pages from one source; Verso Blueprints adds dependency-graph project views; the Workbench (zero-install web environment) is in beta with outside users. Success measures: active users and published documents.

## Trust

- Goal: external checking becomes a routine step for every Lean user, not an expert-only step.
- New Lake commands: `lake check` exports a development and re-checks it with the official kernel, including the Comparator prelude checks. `lake check <kernel>` does this with another checker such as nanoda. `lake check --paranoid` re-checks with all kernels shipped with Lean, including new independently developed kernels. Comparator will ship in the Lean distribution.
- A new mode where `lake build` skips the official kernel checks and only builds `.olean` files. Users then run `lake check` with their chosen checker. This separation shows what `lake build` does and does not guarantee.
- Continue the actions from the postmortem for issue 14576: harden kernel invariants, work with AI research teams that have next-generation models, support new external kernels.

## Scalability: Mathlib and software verification

- Speed up typeclass inference and other elaboration through granular caching (a prototype shows gains on all of Mathlib).
- Software verification: finish the new `do` notation with first-class support for intrinsic verification; improve the verification-condition generator; keep improving `SymM`, the tactic framework behind the verification-condition generator, Velvet, and (later) Aeneas.

## Proof automation

- Invest in `grind` and `bv_decide`: robustness, using them together, fast failure with a reason, interactive modes (`grind =>`, `sym =>`), and documentation that AI agents can use. The FRO says AI-generated proofs are becoming a major source of their use.

## Standard library completion

- Remove long-standing issues in basic types and move modules toward stabilization. Add linters, quantitative quality metrics, and use the QA tool Grove for global consistency checks.

## Tooling

- Ship a code formatter. Build a Python FFI on Nerodia (Python modules written in Lean, built with Lake). Python is the priority because the AI ecosystem is Python-based. Continue downstream regression testing.
- `lean-beam` is how AI agents interact with Lean. The FRO will stabilize it, distribute it with Lean, and use it daily.

## AI projects

- Tau Ceti: AI-written Lean mathematics from a human-owned roadmap, with AI reviewers judging every pull request against open rubrics.
- Hex: verified computational algebra libraries made with spec-driven development (humans write the specifications; AI agents write the code and the proofs).
- Palomar: a registry of Lean-verified mathematical results. It records claims from fixed versions of source files, checks the proofs with Lean, and publishes the exact statement, dependencies, and review comments.

## Compiler

- Design work only in this period; implementation starts in early 2027: performance, stack-allocated objects, recursive join points, uniqueness annotations, array support. No investment in debugger infrastructure, because AI agents are changing how people debug.
