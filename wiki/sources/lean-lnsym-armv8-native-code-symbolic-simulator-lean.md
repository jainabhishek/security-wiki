---
title: "LNSym: Armv8 native-code symbolic simulator in Lean"
type: source
created: 2026-12-16
updated: 2026-12-16
author: LNSym contributors
date: unknown
source_url: https://github.com/leanprover/LNSym
source_path: raw/lean-lnsym-armv8-native-code-symbolic-simulator-lean.md
source_id: S337
publisher: leanprover (GitHub)
evidence: docs
edition: main branch at capture time; Lean version not stated on the page
tags: [lean, arm, aarch64, symbolic-execution, machine-code, cryptography]
---

# LNSym: Armv8 native-code symbolic simulator in Lean

> A Lean 4 library that models the Armv8 AArch64 instruction set and proves properties of Arm machine-code programs. It is the proof route for AArch64 code in the AWS-LC verification repository.

## Summary

LNSym defines the Armv8 AArch64 ISA in Lean (`Arm/`). It holds specifications of algorithms (`Specs/`) and proofs about machine-code programs (`Proofs/`). `make` builds the library with its proofs and runs conformance testing, which compares the model with real hardware behavior on random instructions. Conformance testing runs only on Aarch64 machines. The README is short. It names no verified programs, no Lean version, and no trusted base.

## Key points

- Scope: a symbolic simulator for Armv8 machine code, written in Lean 4 (README, title and first line).
- `make` runs `specs`, `proofs`, `tests`, and `cosim` (conformance testing). Default `NUM_TESTS=20` random tests per instruction class.
- Conformance testing is skipped on non-Aarch64 machines, so on other machines the ISA model is not checked against hardware.
- `awslc_elf` runs ELF loading tests for AWS-LC. `benchmarks` and `profiler` measure the simulator.
- Directories: `Arm` (ISA), `Specs`, `Proofs`, `Tests`.

## Practical takeaways

- If you ship Arm assembly in a crypto library, the repository shows a workflow: specify the algorithm, simulate the machine code symbolically, and prove equivalence.
- Run `make` on an Aarch64 machine if you want the conformance tests. Without one, you get the proofs but not the check of the ISA model against hardware.
- Expect to pin the Lean toolchain yourself. The page does not state a version.

## Entities

[[lean]], [[aws]], [[saw-and-cryptol]]

## Concepts

[[formal-verification]], [[verified-cryptography]], [[proof-trust-base]], [[specification-gap]]

## Notable claims & data

- The link to AWS is not on the page. The manifest and [[aws-lc-verification-specs-proofs-aws-libcrypto]] state it. The AWS-LC repository calls its Arm tool "NSym" and names it as the AArch64 proof route.
- A proof here is only as good as the `Arm/` model. The conformance tests are the check on that model; the README gives no pass rates.

## Connections

- Used by [[aws-lc-verification-specs-proofs-aws-libcrypto]], whose "ArmSpecGap" and "ToolGap" caveats describe limits of NSym proofs.
- Related to [[arxiv-extending-concurrent-separation-logic-hardware-level-verify]] and [[arxiv-automating-bitvector-finite-field-equivalence-proofs-lean]], other Lean work on low-level and crypto code.
