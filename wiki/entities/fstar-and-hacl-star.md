---
title: F* and HACL*
type: entity
subtype: product
created: 2026-12-16
updated: 2026-12-16
tags: [formal-verification, fstar, hacl, everest, cryptography]
---

# F* and HACL*

> F* is a proof-oriented language. HACL* is a cryptographic library written in F* and compiled to C. Project Everest built both into shipping products.

## Overview

F* has dependent and refinement types. Proofs erase when F* extracts code to OCaml, F#, or C. Pulse adds mutable memory and separation logic and extracts to plain C ([[fstar-lang-f]], `docs`). HACL* is developed by INRIA Paris, Microsoft Research, and Carnegie Mellon University. EverCrypt joins HACL* with ValeCrypt, verified assembly ([[hacl-evercrypt-manual]], `docs`).

## Key facts

- HACL* proves memory safety, functional correctness, and secret independence for each primitive and ships as standalone C ([[project-everest]], `vendor-claim`).
- Primitives in the manual: ChaCha20-Poly1305, SHA-2, SHA-3, X25519, Ed25519, NaCl Box and SecretBox, HMAC, HKDF, HMAC-DRBG ([[hacl-evercrypt-manual]]).
- Deployments the project lists: Firefox NSS, Linux (WireGuard Curve25519), Python 3.12+ `hashlib`, mbedTLS, Tezos, ElectionGuard. The pages give no dates, versions, or proof statements ([[hacl-evercrypt-manual]], [[fstar-lang-f]]).
- The manual says HACL*, Vale, and EverCrypt "remain ongoing research projects". Talk to the maintainers before production use ([[hacl-evercrypt-manual]]).
- Project Everest ran from 2016 to 2021. The miTLS handshake proof stayed incomplete ([[project-everest]]).
- EverParse generates verified parsers. The project reports use in Hyper-V networking and eBPF for Windows ([[project-everest]], [[fstar-lang-f]]).
- The F* site warns that a proof about a model does not verify the original implementation. Review the specification, not only the green check ([[fstar-lang-f]]).
- The F* site promotes "Proof Copilot", an agent plug-in for Claude Code. It lists agent-built projects such as a TLS 1.3 stack. These are the project's own claims ([[fstar-lang-f]], `vendor-claim`).
- Everest names successors: Pulse, Hax, [[verus]], and [[aeneas]] ([[project-everest]]).

## Relationships

- Peers for crypto proofs: [[saw-and-cryptol]], [[lean-openssl]], [[verus]].
- Concepts: [[verified-cryptography]], [[formal-verification]], [[specification-gap]].
- Org: [[microsoft]].

## Appears in

- [[fstar-lang-f]], [[hacl-evercrypt-manual]], [[project-everest]], [[arxiv-aeneas-rust-verification-functional-translation]], [[arxiv-charon-analysis-framework-rust]]

## Contradictions / open questions

- The F* and HACL* pages show no version numbers. The deployment lists have no per-item references on the page itself, and the capture did not follow the third-party links.
- The HACL* landing page was the only part of the manual captured ([[hacl-evercrypt-manual]]).
