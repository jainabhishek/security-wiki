---
title: A Comprehensive Symbolic Analysis of TLS 1.3
type: source
created: 2026-12-16
updated: 2026-12-16
author: Cas Cremers, Marko Horvat, Jonathan Hoyland, Sam Scott, Thyla van der Merwe
date: 2017-10-30
source_url: https://publications.cispa.saarland/2657/
source_path: raw/cispa-comprehensive-symbolic-analysis-tls-1-3.md
source_id: S294
publisher: ACM CCS 2017 (CISPA / Oxford / MPI-SWS / Royal Holloway)
evidence: peer-reviewed
edition: TLS 1.3 draft 21
models: []
as_of:
status:
superseded_by: []
tags: [tls-1-3, tamarin, protocol-verification, symbolic, ccs]
---

# A Comprehensive Symbolic Analysis of TLS 1.3

> A CCS 2017 paper that models all handshake modes of TLS 1.3 draft 21 in the Tamarin prover and proves most of its stated security goals.

## Summary

Cremers and co-authors build a symbolic model of TLS 1.3 draft 21 in Tamarin. It covers DHE, PSK, PSK-with-DHE, PSK resumption, 0-RTT, and post-handshake mechanisms (key update, client authentication, resumption). They prove session-key secrecy, perfect forward secrecy where it applies, peer authentication, and key compromise impersonation resistance. They also find that post-handshake client authentication gives weaker guarantees than expected. They publish an annotated specification and the models. The proofs assume perfect cryptography.

## Key points

- Edition: draft 21 of TLS 1.3, not the final RFC 8446. The authors say the work fed the IETF process.
- Proof effort: many helper lemmas; some lemmas needed manual guidance in the interactive prover. The model needs over 10 GB of RAM to load and up to 100 GB during proofs.
- Unexpected behavior: after post-handshake client authentication, the client may keep using a session before the server has the authentication message, which weakens authentication in some implementations.
- Artifacts: an annotated specification and Tamarin models (`src/rev21`) on the authors' GitHub site.

## Practical takeaways

- When you choose a TLS stack, use TLS 1.3 and the standard library of your platform. Do not build your own handshake.
- If you use post-handshake client authentication, do not treat data sent before the authentication message as authenticated to that client.
- When you review a protocol design of your own, model it in Tamarin or ProVerif before release; the paper shows this finds interaction bugs between modes.

## Entities

[[tamarin-prover]], [[proverif]], [[mitre]].

## Concepts

[[protocol-verification]], [[formal-verification]], [[specification-gap]].

## Notable claims & data

- Scope of the proof: a symbolic (Dolev-Yao) model of draft 21, with perfect cryptography. It is not a proof about any implementation and not about the final RFC 8446. Tamarin version is not stated in the parts read.
- The Tamarin result depends on the model matching the specification. The authors address this with an annotated specification that shows how each element was modeled.
- Text came from the authors' project site, because the CISPA publication page redirects to the CISPA homepage. The same site's other PDF (`tls13tamarin.pdf`) is the 2016 draft-10 paper, a different work.

## Connections

Fits the protocol-verification line with Signal and WireGuard proofs ([[galois-verifying-wireguard-handshake-recipe-automating-formal-verifica]]). The Lean and Rust verification sources in this batch cover code-level proofs, while this one covers protocol design: [[arxiv-built-cedar-verification-guided-approach]] is the code-level counterpart for authorization.
