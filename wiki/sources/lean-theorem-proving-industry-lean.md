---
title: Theorem Proving in Industry with Lean (Dutch Formal Methods Day slides)
type: source
created: 2026-12-16
updated: 2026-12-16
author: Sebastian Ullrich
date: 2026-06-04
source_url: https://lean-lang.org/presentations/20260604_DFMD
source_path: raw/lean-theorem-proving-industry-lean.md
source_id: S314
publisher: Lean FRO
evidence: vendor-claim
models: ["Opus 4.5/4.6"]
as_of: 2026-06-04
tags: [lean, formal-verification, rust, signal-shot, slides]
---

# Theorem Proving in Industry with Lean (Dutch Formal Methods Day slides)

> Conference slides from the head of engineering at the Lean FRO. They survey industrial uses of Lean and the proof-automation work (`grind`, `SymM`) that the FRO says is needed to scale program verification.

## Summary

Ullrich presents Lean as one language for programs and proofs with a small trusted kernel and several independent kernels. The slides list industrial projects: SampCert at AWS, SymCrypt at Microsoft, Anneal at Google, a Move borrow-checker proof, and the Signal Shot plan to verify the Signal protocol and its Rust code. The Lean FRO reports that general verification has not scaled in proof assistants. It reports that its new `SymM` framework makes a test challenge scale linearly, and that a Velvet port beats Dafny on 24 of 27 benchmarks (preliminary). It also reports that a general-purpose AI converted zlib to Lean and proved a round trip theorem. Every figure here is a Lean FRO claim made in a talk.

## Key points

- SampCert (AWS): 12,000+ lines of Lean proof; the deployed artifact uses a custom code extractor, so the trusted base includes the extractor and not the Lean compiler. The slides report more than 2x speed over diffprivlib for discrete Gaussians.
- SymCrypt (Microsoft): Aeneas translates safe Rust to Lean. The team verifies the Rust as written. Son Ho is quoted: "We are verifying code faster than we can write it."
- Anneal (Google): developers write Lean specs in Rust doc comments (`spec` blocks, `unsafe(axiom)` blocks, type invariants). The slides claim unsafe Rust accounts for about 2/3 of vulnerabilities in the Rust ecosystem.
- Move borrow checker (Ilya Sergey): 39,000 lines of Lean metatheory in 27 working days; the slides credit "Claude (Opus 4.5/4.6)" with proof repair and routine cases, and estimate 5 to 6 months without AI.
- `grind` shipped in Lean 4.22. `SymM` and a new simplifier target the many verification conditions that Aeneas, `mvcgen`, and Velvet produce.
- Multiple independent kernels (C++ reference, `nanoda`, `lean4lean`, `nanobruijn`) are listed at arena.lean-lang.org. The slides claim that disagreement between kernels exposes bugs.
- Conclusion on the last slide: "Generative AI" is not enough; classical automation and scalability matter as much.

## Practical takeaways

None as a direct checklist. The slides support one planning point: if you plan Rust verification with Lean, expect to depend on Aeneas and Charon, and add the Rust compiler and your specs to the trusted base (see [[proof-trust-base]]).

## Entities

[[lean-fro]], [[lean]], [[aeneas]], [[aws]], [[microsoft]], [[google]], [[sel4]], [[anthropic]]

## Concepts

[[formal-verification]], [[ai-assisted-formal-verification]], [[proof-trust-base]], [[rust-verification]], [[verified-cryptography]], [[protocol-verification]]

## Notable claims & data

- Lean usage figures in this talk (June 2026): 250,000+ installs, 9,000+ GitHub repositories. The April 2026 keynote (S315) gives 242,000+ and 8,000+.
- Velvet ported to `SymM`: before, about 3x slower than Dafny; after, faster on 24 of 27 benchmarks (preliminary).

## Connections

Same author group and period as [[lean-scalable-software-verification-lean-4]] and [[lean-when-ai-writes-world-s-software-who]] (the zlib story). Applications also appear in [[lean-sampcert]], [[microsoft-verifying-rust-cryptography-symcrypt-standards-code]], [[google-anneal-formal-verifier-rust-built-lean-4]], and [[beneficial-ai-foundation-svil-2026-fall-software-verification-lean]]. The independent-kernel claim connects to [[lean-kernel-arena]] and [[lean-postmortem-kernel-soundness-bug-14576]].
