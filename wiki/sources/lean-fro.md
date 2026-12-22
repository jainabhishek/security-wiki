---
title: "Lean FRO: About (mission, funders, timeline)"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Lean FRO
date: unknown
source_url: https://lean-lang.org/fro/about/
source_path: raw/lean-fro.md
source_id: S281
publisher: Lean FRO
evidence: vendor-claim
edition: page as of 2026-12-16 (history list runs to December 2026)
models: []
as_of:
status:
superseded_by: []
tags: [lean, lean-fro, funding, timeline, formal-verification]
---

# Lean FRO: About (mission, funders, timeline)

> The Lean Focused Research Organization describes its mission, leaders, funders, and a dated history of Lean that includes AI math results and software verification projects.

## Summary

The Lean FRO is a non-profit under Convergent Research, founded in July 2023 by Leonardo de Moura and Sebastian Ullrich. It works on Lean's scalability, usability, documentation, and proof automation. The page lists funders and a month-by-month history from 2013 to December 2026. The history is self-reported and mixes mathematics, AI, and software verification. The manifest says the timeline runs to September 2026. The captured page runs to December 2026.

## Key points

- Mission: make formal verification more accessible in mathematics, software and hardware verification, and AI-assisted theorem proving.
- Leadership: Leonardo de Moura (Chief Architect; also a vice president and distinguished scientist in the AWS Automated Reasoning Group) and Sebastian Ullrich (Head of Engineering).
- Funders named: Alex Gerko, Alfred P. Sloan Foundation, Richard Merkin Foundation, Simons Foundation International, Convergent Research. The history adds a $10MM gift from Gerko (July 2025), Harmonic's first donation (February 2026), XTX Markets (September 2026), and the "single largest donation" from Amazon Automated Reasoning (July 2026).
- Trust tooling in the history: Comparator (a sandboxed judge that exports and independently re-checks a Lean proof, June 2026) and `con-leche` (an external Lean checker proven consistent in Lean, September 2026).
- Software verification entries: AWS Cedar policy verification (April 2024), SampCert in AWS Clean Rooms (June 2025), Aeneas-based verification of SymCrypt cryptography (July 2026), Velvet (October 2025), Bob DyLean (July 2026), AWS Project C2 (December 2026), the Beneficial AI Foundation's Signal verification program, which the foundation says is 80% complete (November 2026; the Lean FRO page reports this and does not list open items).
- Releases: Lean 4.0 in September 2023; `grind` tactic and a new compiler with Lean v4.22.0 in August 2025.
- Startup funding listed: $27M (Khosla Ventures) and $70M seed (&Truth) for Lean-based verification.

## Practical takeaways

- None as a direct step. Use this page to date events and to find the names of the trust tools (Comparator, `con-leche`) before you rely on a Lean proof.
- When a vendor says "verified in Lean", ask for the Lean version and the checker used. The wiki rule in CLAUDE.md requires this, because the 2026 kernel bug ([[lean-postmortem-kernel-soundness-bug-14576]]) was fixed after Lean v4.31.0.

## Entities

[[lean-fro]], [[lean]], [[aws]], [[microsoft]], [[google-deepmind]], [[anthropic]], [[openai]], [[axiom-math]], [[harmonic]], [[math-inc]], [[cedar]], [[aeneas]], [[sel4]], [[code-proof]]

## Concepts

[[formal-verification]], [[ai-assisted-formal-verification]], [[proof-trust-base]], [[verified-cryptography]], [[rust-verification]], [[specification-gap]]

## Notable claims & data

- `vendor-claim`: all history entries are the Lean FRO's own list. Claims such as proof results and funding totals come from third parties that the page links, not from this page.
- The page links mathematics claims (for example a Riemann Hypothesis proof) that this wiki does not assess.
- Funding figures named: $10MM (Gerko, July 2025), $27M and $70M startup rounds (2026). Amazon's gift has no stated amount on this page.

## Connections

Roadmap: [[lean-fro-year-4-part-1-roadmap]]. Kernel bug: [[oss-security-lean-4-kernel-soundness-bug]] and [[lean-postmortem-kernel-soundness-bug-14576]]. AWS side: [[aws-amazon-investing-lean-focused-research-organization]], [[aws-project-c2-new-aws-technique-spots-rare]], [[lean-powers-secure-software-aws-cedar-s]].
