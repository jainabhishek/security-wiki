---
title: Tamarin prover (site and manual introduction)
type: source
created: 2026-12-16
updated: 2026-12-16
author: Tamarin team
date: 2026
source_url: https://tamarin-prover.com/
source_path: raw/tamarin-prover.md
source_id: S317
publisher: Tamarin team (ETH Zurich, CISPA, Oxford)
evidence: docs
tags: [tamarin, protocol-verification, symbolic-model, docs]
---

# Tamarin prover (site and manual introduction)

> The home page, about page, and manual introduction of Tamarin, an open source tool that proves security protocols correct or finds attacks in the symbolic model.

## Summary

Tamarin takes a protocol model written as multiset rewriting rules, an adversary, and properties in first-order logic over timepoints. It searches for a trace that violates a property. If the search ends, it gives a proof for an unbounded number of sessions or an attack graph. Because the problem is undecidable, the search may not end, so Tamarin has an interactive mode. The site lists case studies: TLS 1.3, 5G-AKA, Noise, EMV, and Apple iMessage PQ3.

## Key points

- Symbolic model: cryptography is idealized. Proofs hold for the model, not for an implementation.
- Two proof modes: automatic search with heuristics, and interactive proof with auxiliary lemmas.
- Property types: trace properties and observational equivalence. Built-in equational theories include Diffie-Hellman and bilinear pairings. Limited induction is supported.
- Core team (about page): David Basin, Cas Cremers, Jannik Dreier, Ralf Sasse. Active since 2012.
- The manual is licensed CC BY-NC-SA 4.0.

## Practical takeaways

If your product has a custom handshake, key exchange, or messaging protocol, model it in Tamarin or ProVerif before you ship. Start with the manual's first example, state secrecy and agreement properties, and model key compromise cases explicitly.

## Entities

[[tamarin-prover]], [[proverif]]

## Concepts

[[protocol-verification]], [[formal-verification]], [[specification-gap]]

## Notable claims & data

- The docs do not state a Tamarin version. The page says "2026" only; the manual text shows copyright 2016-2024.

## Connections

Used in [[usenix-formal-analysis-apple-s-imessage-pq3-protocol]]. Compare ProVerif and CryptoVerif in [[usenix-formal-verification-pqxdh-post-quantum-key-agreement]] and [[proverif]]. TLS 1.3 analysis: [[cispa-comprehensive-symbolic-analysis-tls-1-3]].
