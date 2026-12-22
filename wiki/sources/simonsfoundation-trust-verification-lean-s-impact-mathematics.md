---
title: "From Trust to Verification: Lean's Impact on Mathematics (Simons Foundation)"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Yen Duong
date: 2026-06-23
source_url: https://www.simonsfoundation.org/2026/06/23/from-trust-to-verification-leans-impact-on-mathematics/
source_path: raw/simonsfoundation-trust-verification-lean-s-impact-mathematics.md
source_id: S350
publisher: Simons Foundation
evidence: vendor-claim
tags: [lean, formal-verification, history, ai-proofs]
---

# From Trust to Verification: Lean's Impact on Mathematics (Simons Foundation)

> A feature story in the Simons Foundation 2025 Annual Report that tells how Lean grew from a research project into a funded nonprofit, and why a machine-checked proof lets strangers trust each other's work.

## Summary

The story is a general-audience history of the Lean proof assistant. It covers Lean's origin in 2013, the 2021 Scholze episode, and the 2023 start of the Lean Focused Research Organization (FRO). It then describes a 2025 workshop and some AI uses of Lean. The page is journalism with quotes from Leonardo de Moura, Alex Kontorovich, and Sebastian Ullrich. It has no security content and no measurements. The Simons Foundation is also a funder of the Lean FRO, so the story reports on a project the foundation supports.

## Key points

- Lean removes a "trust bottleneck": a formalized result needs no trust in the author or the journal.
- The Lean FRO starts in 2023, lasts five years, and then becomes a nonprofit foundation. Funding includes a $5 million gift from Simons Foundation International.
- Harmonic won IMO gold in 2025 with Lean. The story reports that a 23-year-old used ChatGPT and Lean on Erdős Problem 1196 in early 2026.
- Kontorovich's limit: Lean checks that a statement is true, not that the statement matters.

## Practical takeaways

None. This is background on Lean's community and funding. The one useful idea for a software team: a Lean proof checks the stated theorem only. Someone still has to decide that the theorem is the right one (see [[specification-gap]]).

## Entities

[[lean]], [[lean-fro]], [[harmonic]], [[aristotle]].

## Concepts

[[formal-verification]], [[ai-assisted-formal-verification]], [[specification-gap]].

## Notable claims & data

- The Simons Foundation reports that Lean is more widely used and scalable than other proof assistants. No data supports this in the story.
- The story reports that AI-written lemmas in Lean are safe from hallucination. This holds only for the statement that Lean checks. See [[proof-trust-base]] for what that check depends on.
- The story is dated 2026-06-23 and does not mention the 2026 Lean kernel bug. See [[lean-postmortem-kernel-soundness-bug-14576]].

## Connections

Extends [[lean-fro-year-4-part-1-roadmap]] on the FRO's history. Compare [[lean-postmortem-kernel-soundness-bug-14576]] for the trust limit.
