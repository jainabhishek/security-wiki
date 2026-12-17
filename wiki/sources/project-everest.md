---
title: "Project Everest"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Project Everest team
date: unknown
source_url: https://project-everest.github.io/
source_path: raw/project-everest.md
source_id: S359
publisher: Project Everest (Microsoft Research, Inria, Carnegie Mellon University)
evidence: vendor-claim
edition: project ran 2016 to 2021
tags: [fstar, hacl-star, evercrypt, tls, quic, verified-cryptography, everparse]
---

# Project Everest

> The home page of a 2016-2021 project that built verified HTTPS-stack software (HACL*, EverCrypt, EverParse, QUIC and TLS parts) in F* and deployed it in major products.

## Summary

Project Everest produced proved code for crypto primitives, a TLS record layer, a QUIC record layer, a verified Signal protocol core, and a DICE boot protocol. Most of it is written and proved in F*. The TLS handshake proof in miTLS stayed incomplete. The page lists deployments (Windows kernel, Hyper-V, Linux, Firefox, Python, mbedTLS, Tezos, ElectionGuard, WireGuard). The page is a project summary. It gives no scope or assumptions for each proof, and the deployment list has no per-item references on the page itself, so treat deployment claims as the project's report.

## Key points

- HACL* proves memory safety, functional correctness, and secret independence for each primitive; it ships as standalone C.
- ValeCrypt proves verified assembly for selected primitives, including secret-independent timing and memory access.
- EverCrypt picks the fastest verified implementation for the CPU.
- QUIC: record layer near 2 GB/s; the whole implementation within 21% of an unverified baseline.
- The miTLS handshake proof is incomplete. A pen-and-paper TLS key schedule proof was later machine-checked in the Bert13 context.
- EverParse generates verified parsers from format specs, used in QUIC, DICE, and the Azure networking stack.
- Successors named: Pulse, PulseParse, Hax, Verus, Aeneas.

## Practical takeaways

- Use verified crypto where a library exists. HACL* gives C code that proves memory safety, correctness, and secret independence per primitive. Check which primitives and platforms the release covers.
- For parsers that read untrusted bytes, consider EverParse-generated code instead of hand-written parsers.
- Ask of any "verified" library: which functions, which spec, and which compiler step is trusted (see [[proof-trust-base]]).

## Entities

[[fstar-and-hacl-star]], [[microsoft]], [[lean]].

## Concepts

[[verified-cryptography]], [[formal-verification]], [[protocol-verification]], [[memory-safety]], [[proof-trust-base]].

## Notable claims & data

- Deployment list and QUIC performance figures are the project's reports. The page links papers; this capture does not check them.
- The page records one known gap: the TLS handshake proof in miTLS-fstar was left incomplete.

## Connections

Background for [[hacl-evercrypt-manual]], [[fstar-lang-f]], and [[microsoft-verifying-rust-cryptography-symcrypt-standards-code]]. Its Rust successors appear in [[arxiv-rust-lean-verification-pipeline-ai-provers-experience]].
