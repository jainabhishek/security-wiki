---
title: The ongoing quest for provably secure messaging (SignalShot status)
type: source
created: 2026-12-16
updated: 2026-12-16
author: Mat Azevedo
date: 2026-11-10 (the page shows "10 Nov"; the year is not printed)
source_url: https://www.beneficialaifoundation.org/blog/signal-shot-milestone
source_path: raw/beneficialaifoundation-ongoing-quest-provably-secure-messaging.md
source_id: S311
publisher: Beneficial AI Foundation
evidence: vendor-claim
edition: SignalShot status post, November (year inferred from the manifest)
tags: [signal, signalshot, lean, aeneas, libsignal, formal-verification, formal-washing, google-deepmind]
---

# The ongoing quest for provably secure messaging (SignalShot status)

> A status post from the SignalShot project. It lists which parts of Signal's libsignal are verified, by whom, and what is still open.

## Summary

SignalShot is an open-source project from the Beneficial AI Foundation (BAIF) and the Lean team. It aims to verify Signal with the help of AI automation. This post says BAIF has made good progress and that Google DeepMind (GDM) has verified key properties of other parts of libsignal. The two efforts mostly cover different protocols, and GDM builds on BAIF's results for the Dalek elliptic curve library and the SPQR library.

The author warns about "formal-washing": claims that overstate what was proved. He says a headline such as "Signal is proved secure" is wrong, and lists the work that is not done.

## Key points

- Verified so far (per the post): PQXDH work, mostly complete, with Galois; BAIF checked the Dalek library; GDM covered other protocols. The status figure was not captured, so exact protocol-level status is not here.
- Open: security properties of ML-KEM Braid, SPQR, and SCKA Messaging; anonymous credentials (muCMZ), not covered by GDM.
- Trusted base: about 26 kLOC of Lean code for AArch64 semantics is labeled trusted and was only differentially tested.
- The AArch64 results need replication on x86-64 and across optimization levels and compiler options.
- Rust-to-Lean translation (Aeneas) proofs for PQXDH and SPQR are unfinished.
- A continuous verification process is needed for Signal's frequent updates.

## Practical takeaways

- When you read a "verified" claim, ask for the property proved, the code version, the tool version, and the assumptions. The post asks for the same.
- Keep a list of what is assumed correct, such as hand-written instruction-set semantics. Treat each as trusted until independently checked.
- If you verify code that changes often, plan to re-run the proofs in CI after each change.
- Do not report a partial result as a full proof in your own security statements.

## Entities

[[lean-fro]], [[google-deepmind]], [[galois]], [[aeneas]], [[lean]]

## Concepts

[[protocol-verification]], [[verified-cryptography]], [[ai-assisted-formal-verification]], [[proof-trust-base]], [[specification-gap]], [[rust-verification]], [[formal-verification]]

## Notable claims & data

- All progress statements are the project's own. The status figure and the Google DeepMind page were not read for this capture.
- The 26 kLOC figure is the post's number for trusted Lean code (AArch64 semantics).
- The publication year is not shown on the page.

## Connections

- [[arxiv-scaling-verification-cryptographic-software-aeneas-rust-lean]]: Aeneas, Rust, and Lean verification of crypto code.
- [[arxiv-much-can-you-trust-lean-4-hardware]]: also warns that "verified in Lean" can overstate what is proved.
