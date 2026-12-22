---
title: Formal verification of the PQXDH Post-Quantum key agreement protocol for end-to-end secure messaging
type: source
created: 2026-12-16
updated: 2026-12-16
author: Karthikeyan Bhargavan, Charlie Jacomme, Franziskus Kiefer, Rolfe Schmidt
date: 2024-08
source_url: https://www.usenix.org/conference/usenixsecurity24/presentation/bhargavan
source_path: raw/usenix-formal-verification-pqxdh-post-quantum-key-agreement.md
source_id: S323
publisher: USENIX Security 2024 (pp. 469-486)
evidence: peer-reviewed
edition: PQXDH version 1 analyzed; version 2 proved
tags: [proverif, cryptoverif, signal, pqxdh, post-quantum, protocol-verification]
---

# Formal verification of the PQXDH Post-Quantum key agreement protocol for end-to-end secure messaging

> A USENIX Security 2024 paper that analyzes Signal's PQXDH key agreement with ProVerif and CryptoVerif, finds flaws in the first specification, and verifies the fixed version.

## Summary

The authors model PQXDH, which adds a Kyber KEM to Signal's X3DH to resist harvest-now-decrypt-later attacks. A CryptoVerif proof of version 1 failed under standard assumptions. That pointed to two design attacks: public key confusion (nothing separates KEM keys from X25519 keys) and KEM re-encapsulation (an IND-CCA KEM allows a ciphertext for the same secret under another key). Signal was not exploitable, because key sizes differ and a one-byte algorithm prefix is used. The team and Signal produced version 2, and each change was checked. The proofs needed a new KEM binding property, which the authors define and prove for Kyber. The proofs hold only for their models.

## Key points

- Both attacks were found by tool in minutes on a laptop with 32 GB RAM.
- Method: CryptoVerif proof failure signals a confusion attack. ProVerif then confirms it once the confusion is modeled, because its built-in primitives already include domain separation.
- Lessons for hybrid post-quantum upgrades: authenticate the added KEM key and ciphertext, separate DH and KEM keys by domain, and separate old and new protocol keys.
- Limits: the long-term identity key is reused for X25519 and XEdDSA and is modeled as two keys; ephemeral key compromise and deniability are not modeled; only PQXDH is covered.
- The authors state this is the first machine-checked analysis of a real-world post-quantum protocol, to their knowledge.

## Practical takeaways

- When you add a post-quantum KEM to an existing protocol, require a type tag or distinct format for each public key, bind the KEM key into the signed or hashed transcript, and give each protocol its own KDF `info` string.
- Run both a symbolic prover and a computational prover if you can, and read a failed proof as a hint to look for an attack.

## Entities

[[proverif]], [[tamarin-prover]]

## Concepts

[[protocol-verification]], [[formal-verification]], [[specification-gap]], [[verified-cryptography]]

## Notable claims & data

- ProVerif and CryptoVerif versions are not printed in the pages read; "standard versions" are said to suffice.
- Signal's libsignal implementation is not proved here; only the protocol models.

## Connections

Another post-quantum messaging proof: [[usenix-formal-analysis-apple-s-imessage-pq3-protocol]]. Signal verification effort: [[beneficialaifoundation-ongoing-quest-provably-secure-messaging]], [[deepmind-alphaproof-code-verifying-signal-s-security-machine]], [[arxiv-specs-apps-verifying-monitoring-models-signal-whatsapp]]. ProVerif: [[proverif]].
