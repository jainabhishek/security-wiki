---
title: SAW: The Software Analysis Workbench (Galois docs)
type: source
created: 2026-12-16
updated: 2026-12-16
author: Galois
date: 2024-12-09
source_url: https://tools.galois.com/saw
source_path: raw/galois-saw-software-analysis-workbench.md
source_id: S319
publisher: Galois
evidence: docs
tags: [saw, cryptol, galois, symbolic-execution, cryptography]
---

# SAW: The Software Analysis Workbench (Galois docs)

> The Galois landing page for SAW, a tool that proves C, Java, Rust, and Cryptol code equal to a specification by symbolic execution.

## Summary

SAW translates code into formal models by symbolic execution, then uses SAT and SMT solvers to prove properties. Its most common use is to prove that a production implementation in C or Java matches a Cryptol specification of a cryptographic algorithm. Galois says SAW suits code with bounded loops. SAWScript scripts the proofs, and an RPC API and Python client are available. Galois reports using SAW on AES, SHA, and ECDSA, on libgcrypt and Bouncy Castle, and with Amazon on the s2n HMAC implementation. The page is a product overview: it does not state limits beyond bounded loops.

## Key points

- Supported languages: C, Java, Rust, Cryptol.
- Method: symbolic execution unrolls loops and builds a circuit. Properties then go to SAT and SMT solvers.
- Claim: SAW shows a program works on all inputs, and finds counterexamples when code disagrees with its spec.
- Open source repository: `GaloisInc/saw-script`. Python client: `saw-client` on PyPI.

## Practical takeaways

For a crypto routine in C that you own, write the algorithm spec in Cryptol and equate the C code to it with SAW in CI. See [[link-continuous-formal-verification-amazon-s2n]] for a working setup. Remember that bounded loops limit what SAW covers.

## Entities

[[galois]], [[saw-and-cryptol]], [[aws]]

## Concepts

[[formal-verification]], [[verified-cryptography]], [[specification-gap]]

## Notable claims & data

- The page carries a 2024-12-09 metadata date and says "Last updated 1 year ago"; the docs do not print a SAW version.

## Connections

SAW in production CI: [[link-continuous-formal-verification-amazon-s2n]]. Related Galois work: [[galois-verifying-wireguard-handshake-recipe-automating-formal-verifica]]. Related C proofs: [[cbmc-bounded-model-checking-software]].
