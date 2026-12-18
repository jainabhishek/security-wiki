# oss-security: Lean 4 kernel soundness bug, forging proofs via nested inductive projections — Openwall oss-security list (raw capture)

> Source: https://www.openwall.com/lists/oss-security/2026/08/02/1
> Publisher: oss-security mailing list (Openwall); author Jonathan Brossard · Date: 2026-08-02
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200; whole advisory body read; the manifest said the body was only summarized through search, but the full text was available). Condensed paraphrase.

## Summary of the advisory

- Subject: a soundness bug in the Lean 4 theorem prover kernel. A malicious metaprogram can make the kernel accept proofs of false statements, including `False` and `0 = 1`, with no axioms and with full kernel checking.
- Cause: the kernel does not check that projection expressions in nested inductive type declarations refer to the right structure. A malicious metaprogram in the Lean process registers an ill-typed inductive whose constructor applies `.proj C 0` to a value of type W where W is not C. With an engineered expression hash collision this gives type confusion and a proof of `False`.
- Reach: through the checked `addDecl` kernel path. It needs a metaprogram to run inside the Lean process, for example while building a project or importing a dependency.
- Links given: bug report `leanprover/lean4` issue 14576; fix pull request 14577.
- Affected: all Lean 4 versions up to and including v4.31.0, and nightlies through 2026-07-27. Fixed in `nightly-2026-07-29`. At the time of the advisory no stable release held the fix.

## Context in the advisory

- The author notes that Common Criteria (ISO/IEC 15408) EAL5 to EAL7, DO-178C with DO-333, and ISO 26262 can rely on formal proofs. If Lean were used for such evidence, this bug would invalidate the trust assumptions until the proofs are re-checked on a patched kernel.
- A repository (CollatzLean, published 2026-07-25) claimed a Lean disproof of the Collatz conjecture. The forged proof passed the Lean kernel, printed zero axiom dependencies, and also passed the independently implemented Nanoda checker. The author says this shows that re-checking with that independent checker was not enough against this flaw.

## Impact listed

- The forged proof uses only the checked `addDecl` path, runs with `--trust=0`, shows no axiom dependencies in `#print axioms`, and uses none of `sorry`, `unsafeCast`, `debug.skipKernelTC`, `addDeclWithoutChecking`, FFI, or edited `.olean` files.
- If downstream systems use Lean-verified artifacts built with untrusted metaprograms (for example a malicious Lake dependency), they may inherit unsound results. The author compares this to a software supply chain compromise.

## Public demonstration and timeline

- 2026-07-25: CollatzLean repository published.
- 2026-07-28: user @kiranandcode identifies the kernel bug, files issue 14576, and publishes a minimal reproducer. Leonardo de Moura submits fix PR 14577.
- 2026-07-29: fix available in nightly builds.
- 2026-08-02: this advisory.
- Quote attributed to de Moura (about 15 words): AIs are "really good at exploiting soundness bugs in the kernels".
- Credit: discovery and minimal PoC by @kiranandcode; CollatzLean exploit by Ramana Kumar; fix by Leonardo de Moura; an independent Docker PoC for `0 = 1` by the advisory author.

## Proof of concept (author's)

- A Docker PoC shows `zero_eq_one : 0 = 1` with no axioms on Lean 4.31.0 using `--trust=0`. The `leanchecker` replay also accepts the proof. Repository: `endrazine/lean-cve-poc`.

## Scoring and weakness types

- CVSS:3.1/AV:L/AC:L/PR:N/UI:R/S:C/C:N/I:H/A:N, 7.1 High. Scope Changed because systems that rely on the proofs are affected.
- CWE-843 (type confusion) and CWE-20 (improper input validation).

## CVE and mitigation

- No CVE assigned. The author notes that the Lean project has no `SECURITY.md` and has not enabled GitHub private vulnerability reporting, and requests a CVE.
- Mitigation: upgrade to `nightly-2026-07-29` or later. Organizations that use Lean for security-critical verification should re-check existing proof artifacts with `--trust=0` on the patched kernel.
