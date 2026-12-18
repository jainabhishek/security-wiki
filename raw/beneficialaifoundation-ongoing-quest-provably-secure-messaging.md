# The ongoing quest for provably secure messaging — Beneficial AI Foundation (raw capture)

> Source: https://www.beneficialaifoundation.org/blog/signal-shot-milestone
> Publisher: Beneficial AI Foundation (author Mat Azevedo) · Date: 10 November (the page shows no year; the manifest records 2026-11)
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200, whole page read, about 4,800 characters). The post links to the Google DeepMind page (google-deepmind.github.io/code-verification) and a Wired story; those were not read. Condensed paraphrase.

## Context

- In April (year not shown), the Beneficial AI Foundation (BAIF) and the team behind the Lean theorem prover launched SignalShot. It is an open-source community project to make Signal provably secure. Its bet: fast AI progress lets much of the work be automated. The author says the bet is paying off.
- Google DeepMind (GDM) has since taken "a huge step" in the same direction that complements BAIF's work and partly builds on it. GDM assumes BAIF's verification of the Dalek elliptic curve library and BAIF's ongoing work on the SPQR library to be correct.

## Warning against "formal-washing"

- The author names a trend of over-hyping what is proved and downplaying assumptions. GDM wrote that it proved "key security properties of libsignal", but some press stories said less precisely that the Signal protocol was proved secure. The author says such headlines reduce motivation to finish the job. The post lists what is verified, by whom, with what assumptions.

## Status

- A figure (not captured) shows verification goals for the protocols that exchange keys and messages in Signal. Green means completed by BAIF or GDM; brown means in progress. The two efforts mostly cover different protocols. The PQXDH work was done with Galois and is mostly complete. BAIF started with the hardest-looking tasks.

## What is left

- Secure messaging: finish security properties of ML-KEM Braid, SPQR, and SCKA Messaging.
- Anonymous credentials: not formalized by GDM. BAIF is formalizing the newest Signal credential system (muCMZ), proving properties of the protocol and the source code against the formal model.
- AArch64 semantics: created during the project and part of the trusted computing base (differentially tested). About 26 kLOC of Lean code is labeled trusted and needs independent validation.
- Other instruction set architectures: repeat the AArch64 results for x86-64 and for all optimization levels and compiler invocations.
- Rust verification: finish the Lean translations (through Aeneas) of the latest Rust code for PQXDH and SPQR in libsignal.
- Continuous verification: keep Signal verified after each frequent update.
- Open tools: scale the formal tools and agent abilities for the wider community.
