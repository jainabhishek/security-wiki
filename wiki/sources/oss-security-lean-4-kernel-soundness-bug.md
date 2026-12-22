---
title: "oss-security: Lean 4 kernel soundness bug, forging proofs via nested inductive projections"
type: source
created: 2026-12-16
updated: 2026-12-21
author: Jonathan Brossard
date: 2026-08-02
source_url: https://www.openwall.com/lists/oss-security/2026/08/02/1
source_path: raw/oss-security-lean-4-kernel-soundness-bug.md
source_id: S282
publisher: oss-security mailing list (Openwall)
evidence: advisory
edition: Lean v4.31.0 and earlier (fixed in nightly-2026-07-29)
models: []
as_of:
status:
superseded_by: []
tags: [lean, kernel, soundness-bug, proof-trust, advisory, supply-chain]
---

# oss-security: Lean 4 kernel soundness bug, forging proofs via nested inductive projections

> A public advisory that a bug in the Lean 4 kernel lets a malicious metaprogram forge an axiom-free proof of `0 = 1`, with a working reproducer.

## Summary

Jonathan Brossard posted this advisory on 2026-08-02. It describes a kernel bug in Lean 4 up to and including v4.31.0 and nightlies through 2026-07-27. The kernel accepted a projection whose structure name did not match the value's type. With a hash collision this produced a proof of `False`. The forged proof ran with `--trust=0`, listed no axioms, and passed the `leanchecker` replay and the independent Nanoda checker. The fix was in `nightly-2026-07-29`. The page carries the `advisory` label: this is a public advisory by a third party, not a paper.

## Key points

- Bug: the kernel does not check that `.proj C 0` in a nested inductive references the right structure. Tracked as `leanprover/lean4` issue 14576; fix is PR 14577.
- Scope: affects Lean 4 up to and including v4.31.0 and nightlies through 2026-07-27. Fixed in `nightly-2026-07-29`. No stable release carried the fix when the advisory was posted.
- Attack needs code execution in the Lean process (a metaprogram), for example from building a project or importing a malicious dependency (such as a Lake dependency).
- The forged proof avoids every known escape hatch: no `sorry`, `unsafeCast`, `debug.skipKernelTC`, `addDeclWithoutChecking`, FFI, or edited `.olean` files.
- Seen in public: a repository claiming a Collatz disproof (CollatzLean, 2026-07-25) passed the Lean kernel and the Nanoda checker. @kiranandcode traced it to the kernel bug on 2026-07-28.
- Score: CVSS 3.1 vector `AV:L/AC:L/PR:N/UI:R/S:C/C:N/I:H/A:N`, 7.1 High. CWE-843 and CWE-20. No CVE had been assigned.
- The advisory quotes Leonardo de Moura saying AI systems are really good at exploiting soundness bugs in kernels.

## Practical takeaways

- If you rely on a Lean proof as evidence, record the Lean version and the checker used. For a proof checked with Lean v4.31.0 or earlier, or with a nightly before `nightly-2026-07-29`, re-check it with `--trust=0` on a kernel with the fix.
- Treat Lean dependencies as code that runs at build time. Do not build or import untrusted Lean projects on a machine that holds secrets or signs proofs.
- Do not count a second checker as full independence if it shares the same design flaw. Nanoda accepted the forged proof.
- Add a `SECURITY.md` and private vulnerability reporting to any project whose output others rely on. The advisory notes that Lean had neither.

## Entities

[[lean]], [[lean-fro]], [[openssf]]

## Concepts

[[proof-trust-base]], [[specification-gap]], [[formal-verification]], [[software-supply-chain-security]], [[coordinated-vulnerability-disclosure]], [[ai-cyber-capability-and-misuse]]

## Notable claims & data

- Third-party claim with a public reproducer. The Lean FRO's own account is [[lean-postmortem-kernel-soundness-bug-14576]]; compare the two for scope and fix details.
- "Scope Changed" in the CVSS vector reflects harm to systems that rely on the proofs, not harm to the Lean process itself.
- The advisory says the independent Nanoda checker also accepted the forged proof. The postmortem should be checked for how it describes independent checkers.
- Version scope: this wiki's rule says Lean claims name the Lean version. Here: affected up to v4.31.0; fixed in nightly-2026-07-29.

## Connections

Maintainer response: [[lean-postmortem-kernel-soundness-bug-14576]]. Roadmap that follows the bug: [[lean-fro-year-4-part-1-roadmap]]. Context: [[lean-fro]]. Proof claims built on Lean, such as [[aws-project-c2-new-aws-technique-spots-rare]], depend on this kernel.
