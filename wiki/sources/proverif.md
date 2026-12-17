---
title: ProVerif (site)
type: source
created: 2026-12-16
updated: 2026-12-16
author: Bruno Blanchet and Vincent Cheval
date: unknown
source_url: https://bblanche.gitlabpages.inria.fr/proverif/
source_path: raw/proverif.md
source_id: S347
publisher: Inria (Bruno Blanchet)
evidence: docs
edition: home page at capture time; no version number shown
tags: [proverif, protocol-verification, dolev-yao, symbolic, signal, tls]
---

# ProVerif (site)

> The home page of ProVerif, a tool that checks cryptographic protocol designs against an attacker who controls the network.

## Summary

ProVerif takes a protocol model, written with processes and crypto functions, and a query such as `attacker(s)`. It tries to show that the attacker can or cannot learn the secret `s`. It works in the Dolev-Yao model: the attacker reads, blocks, and forges messages, but cannot break the crypto. The page says it has been used on Signal, TLS, avionic protocols, and internet voting. It checks reachability and equivalence properties with a Horn-clause resolution algorithm. The page's second example finds a person-in-the-middle attack in a signed key-exchange handshake automatically.

## Key points

- Model: Dolev-Yao, symbolic. It checks the protocol design, not an implementation.
- Properties: reachability (can the attacker learn a secret?) and equivalence.
- Page claim: "proven sound, stable, and extensively documented".
- Modeling: `fun` and `reduc` declare crypto functions and equations; names marked `[private]` start unknown to the attacker; `query attacker(x)` asks if the attacker can learn `x`.
- Used on: Signal (proscript-messaging), TLS (reftls), ARINC 823 avionics, internet voting (page links).
- Tool people: Bruno Blanchet, Vincent Cheval. An online demo and a manual exist; this capture did not read the manual.

## Practical takeaways

- Model your custom authentication or key-exchange protocol in ProVerif before you code it. Ask for secrecy (`attacker(secret)`) and for authentication properties.
- Treat a "no attack found" result as a result about the model only. Keep the model next to the code and review that it matches the implementation.
- Prefer a published, analyzed protocol (TLS 1.3, Noise) to a custom one. The page shows ProVerif finds flaws in a short custom handshake.

## Entities

[[proverif]]

## Concepts

[[protocol-verification]], [[formal-verification]], [[specification-gap]]

## Notable claims & data

- The page's soundness claim covers the tool within the symbolic model. It does not cover computational attackers, and it does not cover implementation bugs.
- The page does not give a ProVerif version. Results depend on the release used.

## Connections

- Related to [[arxiv-specs-apps-verifying-monitoring-models-signal-whatsapp]] and [[usenix-formal-verification-pqxdh-post-quantum-key-agreement]], which verify messaging protocols.
- Related to [[deepmind-alphaproof-code-verifying-signal-s-security-machine]], which proves Signal code rather than the protocol design.
