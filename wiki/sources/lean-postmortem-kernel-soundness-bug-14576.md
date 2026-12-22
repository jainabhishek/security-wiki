---
title: "Postmortem for Kernel Soundness Bug #14576"
type: source
created: 2026-12-16
updated: 2026-12-21
author: Leonardo de Moura
date: 2026-08-01
source_url: https://leodemoura.github.io/blog/2026-8-1-postmortem-for-kernel-soundness-bug-14576/
source_path: raw/lean-postmortem-kernel-soundness-bug-14576.md
source_id: S283
publisher: Leonardo de Moura (Lean FRO)
evidence: vendor-claim
edition: Lean kernel bug 14576 (affects Lean up to v4.31.0; fixed in patch releases)
models: []
as_of:
status:
superseded_by: []
tags: [lean, kernel, soundness-bug, nanoda, postmortem, ai-found-bug]
---

# Postmortem for Kernel Soundness Bug #14576

> The Lean FRO's chief architect explains how a Collatz "disproof" exposed a kernel bug, why an independent checker also missed it, and what the FRO changed.

## Summary

De Moura describes the Lean kernel bug from the maintainer's side. A repository by Ramana Kumar (with AI help) posted a `sorry`-free "disproof" of Collatz on 2026-07-25. Kiran Gopinathan reduced it to a proof of `False` on 2026-07-28. The team fixed the kernel an hour after the report. The post says the bug is an implementation error, reachable only through metaprogramming, and not a hole in Lean's meta-theory. It explains that the independent checker nanoda had a separate, different bug that was fixed a week earlier. The post is the Lean team's own account, so the label is `vendor-claim`.

## Key points

- Root cause as the maintainer states it: phantom parameters of a nested occurrence under an inductive type `T` vanish from the auxiliary type, so they skip type checking. An ill-typed argument there can give a proof of `False`.
- Reach: only by sending the inductive declaration straight to the kernel through metaprogramming. The frontend catches the bad term.
- Nanoda (independent Rust kernel) accepted the first Collatz repository only in a week-old version. It had its own bug (it did not check the type name in a projection node), reported by Jeremy Chen and fixed a week before. It took two bugs in two kernels to hide the forgery.
- `lean4lean` has the same bug because it ports the reference inductive code. Its consistency proof does not yet cover inductive types.
- Fixes: PR 14577 (the first fix), PR 14582 (parameters must behave as parameters), PRs 14607, 14608, 14609, 14613, 14615, 14616 (more kernel mistakes found with an AI specialized in cybersecurity, assisted by Daniel Selsam of OpenAI; nanoda caught all of them), PRs 14621, 14631, 14632 (invariants hardened).
- Regression tests live in the Kernel Arena. Comparator now runs nanoda by default, and nanoda is tracked daily.
- De Moura rejects removing metaprogramming: the elaborator is untrusted by design, and an attacker can write `.olean` files directly.

## Practical takeaways

- Keep two things current when you rely on Lean proofs: the Lean toolchain and any independent checker (such as nanoda). One current checker is not enough if the other is stale.
- Re-run Comparator-style external checks on proof artifacts created before the fix.
- Treat proof-checking as a security boundary. Build proofs from untrusted sources in a sandbox, because metaprograms run code.
- For any "verified in Lean" claim, record the Lean version, the checker and its version, the property proved, and the assumptions. A Lean claim made before the fix is unsound for kernel-level attacks from untrusted metaprograms.

## Entities

[[lean]], [[lean-fro]], [[openai]], [[aws]]

## Concepts

[[proof-trust-base]], [[formal-verification]], [[ai-assisted-formal-verification]], [[specification-gap]], [[ai-cyber-capability-and-misuse]]

## Notable claims & data

- The maintainer says all of the extra kernel bugs found with AI were caught by nanoda. This claim comes from the FRO.
- The advisory and the postmortem differ: see "Connections" and the contradiction note below.

## Contradictions / open questions

- Independent checking: the oss-security advisory ([[oss-security-lean-4-kernel-soundness-bug]]) says the forged proof also passed Nanoda and that an independent recheck of the Lean declarations was not enough. The postmortem says only a week-old Nanoda accepted it because of a separate bug, and independent checking still works with current versions of both.
- Root cause: the advisory describes an unchecked `.proj` structure name plus an engineered expression-hash collision. The postmortem describes phantom parameters skipping type checking in nested inductive elimination. The pages do not say whether the two descriptions cover one defect or two aspects of it.
- Release status: the advisory (2026-08-02) says no stable release held the fix; the postmortem (2026-08-01) says new patch releases are out.

## Connections

Responds to [[oss-security-lean-4-kernel-soundness-bug]]. Context: [[lean-fro]], [[lean-fro-year-4-part-1-roadmap]] (the roadmap that follows), [[lean-kernel-arena]], [[lean-comparator]], [[lean4checker]].
