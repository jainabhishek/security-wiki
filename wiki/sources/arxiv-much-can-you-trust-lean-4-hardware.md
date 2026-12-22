---
title: "How Much Can You Trust a Lean 4 Hardware Proof? Trust Boundaries, Ecosystem Audit, and Certificate-Checking Costs"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Yasir Mahmud
date: 2026-12-11
source_url: https://arxiv.org/abs/2612.19369
source_path: raw/arxiv-much-can-you-trust-lean-4-hardware.md
source_id: S309
publisher: arXiv
evidence: preprint
edition: arXiv v1, 2026-12 (landscape as of 2026-12-07)
tags: [lean, proof-trust, hardware-verification, audit, native-decide, certificates, trust-boundary]
---

# How Much Can You Trust a Lean 4 Hardware Proof? Trust Boundaries, Ecosystem Audit, and Certificate-Checking Costs

> An audit of 12 public Lean 4 hardware projects (14,294 theorems) that shows what "verified in Lean" does and does not cover, with a trust profile and an audit tool.

## Summary

The author separates two gaps behind the phrase "verified in Lean". First, a build can pass while a proof uses `sorry`, an unproved axiom, native evaluation, or a disabled kernel. Second, a kernel-checked theorem is about a Lean model, not the Verilog file or chip. The paper defines the Lean Proof Trust Profile (class C0 to C3 for how checked; boundary M, T, or A for what it is about).

The audit replays all counted theorems through the kernel with `leanchecker`. 86.6% are kernel-only. The exceptions are rare and invisible to a green build. No project's headline claim is both kernel-only and about the artifact. Checking certificates inside Lean costs a small factor over external checkers.

## Key points

- 32 Lean 4 hardware works found up to 2026-12-07. 12 audited at pinned commits.
- 14,294 theorems: 86.6% kernel-only, 421 use `bv_decide`, 1,303 use `native_decide`, 174 depend on `sorry`, 20 on proposition axioms.
- Found: Sparkle's `verilog!` macro emits `sorry` while its example says "auto-proved"; a Lean-MLIR axiom proves False; Lean-MLIR CI compiles an empty file; Sparkle's documented build covers 6% of theorems.
- `debug.skipKernelTC` hides from `#print axioms`; `leanchecker` replay catches it. All 1,158 module and toolchain pairs passed.
- Only PacSat states a theorem about the artifact (netlist file bytes), at C2/A. No project reaches C3/A.
- Three headline theorems are narrower than named (a safety-only refinement, a ghost-component loop rewrite, one SHA-512 loop iteration).
- Cost: in-Lean certificate check about 1.5 times (equivalence) and 12.3 times (64-bit multipliers) an external flow. Solver completion and netlist structure limit coverage.

## Practical takeaways

- When a vendor or paper says "verified in Lean", ask for: the Lean version, the `#print axioms` output of each headline theorem, the build and replay command, and the trusted boundary.
- Fail CI on `sorry`, user axioms, and `debug.skipKernelTC`. `lean-trust-audit` has a CI mode for this.
- Replay built modules through the kernel (`leanchecker`) before you rely on a proof.
- Check that CI compiles the module that holds the headline theorem. A green build can check nothing.
- Treat generated Lean (macros, importers) as unverified until its output is checked.
- Prefer certificate checking for hardware claims about a file, and plan for slower checks.

## Entities

[[lean]], [[lean-fro]]

## Concepts

[[proof-trust-base]], [[specification-gap]], [[formal-verification]], [[ai-assisted-formal-verification]], [[verified-cryptography]]

## Notable claims & data

- The paper names the toolchains it pinned per project (its Table 5) rather than one Lean version. A reader must check those before reuse. The page text read does not state a single Lean release.
- The audit counts only theorems in modules that built, and excludes compiler-generated lemmas.
- Preprint, not peer reviewed.

## Connections

- [[arxiv-scaling-verification-cryptographic-software-aeneas-rust-lean]]: Lean-based verification of crypto software, with the same question about what the proof covers.
- [[arxiv-small-harnesses-default-checks-limited-coverage-bounded]]: also finds that checks cover less than their names suggest.
