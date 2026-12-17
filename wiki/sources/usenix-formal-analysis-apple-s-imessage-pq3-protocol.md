---
title: A Formal Analysis of Apple's iMessage PQ3 Protocol
type: source
created: 2026-12-16
updated: 2026-12-16
author: Felix Linker, Ralf Sasse, David Basin
date: 2025-08
source_url: https://www.usenix.org/system/files/conference/usenixsecurity25/sec25cycle1-prepub-595-linker.pdf
source_path: raw/usenix-formal-analysis-apple-s-imessage-pq3-protocol.md
source_id: S318
publisher: USENIX Security 2025
evidence: peer-reviewed
tags: [tamarin, imessage, pq3, post-quantum, protocol-verification]
---

# A Formal Analysis of Apple's iMessage PQ3 Protocol

> A USENIX Security 2025 paper that proves secrecy and authentication properties of Apple's PQ3 messaging protocol with Tamarin.

## Summary

The authors model PQ3 in Tamarin from documents Apple supplied. PQ3 starts a session with a post-quantum key exchange and runs a Signal-style double ratchet that adds ML-KEM in the ratchet itself. The model has 32 lemmas. The main lemma says an adversary learns a sent message only if it compromises at least one of four kinds of key material. The authors prove forward secrecy, post-compromise security, and post-quantum security against a "harvest now, decrypt later" adversary, plus injective agreement. They also show that Tamarin can handle nested, unbounded loops, with a method that uses loop-jump, variable-linking, and adversary-construction lemmas. The work was supported by Apple. It covers the protocol design only, not the implementation.

## Key points

- Threat model: an active network attacker with key-compromise rules and an optional future quantum computer.
- Scope limits: no session handling, no long-term identity or pre-key rollover, and group messaging only as pairwise sessions.
- Open question: whether the protocol guarantees carry over to iMessage as implemented.
- Proof cost: about 2.5 person-months; the injective agreement lemma needs about 7 hours and 20 GB RAM; other lemmas need up to 100 GB.
- Finding for implementers: compromise of the long-term identity key affects every guarantee, so keep it in hardware such as a secure enclave.
- The paper reports no attacks that need responsible disclosure.

## Practical takeaways

- Design protocols as a hybrid of classical and post-quantum primitives, and model each key compromise case in a prover. Budget memory: large Tamarin proofs can need 20 to 100 GB RAM.
- Keep proof claims scoped: write down that the proof covers the design, not the code (see [[specification-gap]]).

## Entities

[[tamarin-prover]]

## Concepts

[[protocol-verification]], [[formal-verification]], [[specification-gap]], [[proof-trust-base]]

## Notable claims & data

- Tamarin version is not stated in the text read. The proof covers PQ3 as documented by Apple, in the symbolic model.
- The paper says PQ3 gives post-compromise security against active classical adversaries, where Signal's post-quantum setup gives it only against passive classical ones.

## Connections

Tool page: [[tamarin-prover]]. Related post-quantum protocol analysis with other tools: [[usenix-formal-verification-pqxdh-post-quantum-key-agreement]]. Signal context: [[beneficialaifoundation-ongoing-quest-provably-secure-messaging]].
