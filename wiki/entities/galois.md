---
title: Galois
type: entity
subtype: org
created: 2026-12-16
updated: 2026-12-16
tags: [formal-verification, saw, cryptol, wireguard, crypto]
---

# Galois

> A formal-methods company that makes the Cryptol and SAW proof tools and works with AI teams on proofs of real code.

## Overview

Galois builds Cryptol, a language for writing a crypto algorithm as an executable specification, and SAW, a tool that proves C, Java, or Rust code matches such a specification ([[galois-cryptol]], [[galois-saw-software-analysis-workbench]]). The tool claims on these pages are Galois's own. The pages give no version numbers and no proof statistics ([[galois-cryptol]]).

## Key facts

- SAW runs symbolic execution on the code, then uses SAT and SMT solvers. It suits code with bounded loops ([[galois-saw-software-analysis-workbench]]).
- Galois reports uses on AES, SHA, ECDSA, libgcrypt, Bouncy Castle, and the s2n HMAC with Amazon ([[galois-saw-software-analysis-workbench]]).
- The s2n proofs of HMAC, DRBG, and the TLS handshake run in CI on every push. Between November 2016 and the paper, they ran 956 times and needed three manual updates ([[link-continuous-formal-verification-amazon-s2n]]).
- AWS-LC keeps SAW and Cryptol proofs in CI. Its README says the team moves to `s2n-bignum` (HOL Light) and CBMC for newer code ([[aws-lc-verification-specs-proofs-aws-libcrypto]]).
- WireGuard: Galois and Math Inc ran HighVoltage on about 1,200 lines of the Linux handshake. Galois reports it used Claude and took three months, against 1 to 3 years by manual methods ([[galois-verifying-wireguard-handshake-recipe-automating-formal-verifica]]).
- The team wrote about 60% of the specifications by hand. The AI wrote the rest and all proofs in about 20 hours ([[galois-verifying-wireguard-handshake-recipe-automating-formal-verifica]]).
- Galois says the three months rest on an existing Tamarin model and a funded research team, so do not reuse the figure as an estimate ([[galois-verifying-wireguard-handshake-recipe-automating-formal-verifica]]).
- Galois worked on the PQXDH part of the Signal verification program ([[beneficialaifoundation-ongoing-quest-provably-secure-messaging]]).
- A paper on bit-vector and finite-field proofs in Lean lists Galois as a publisher ([[arxiv-automating-bitvector-finite-field-equivalence-proofs-lean]]).

## Relationships

- Tools: [[saw-and-cryptol]].
- Partners: [[math-inc]], [[aws]], [[lean-fro]] (through [[lean]]).
- Concepts: [[verified-cryptography]], [[protocol-verification]], [[ai-assisted-formal-verification]], [[formal-verification]].
- Related tools: [[tamarin-prover]], [[cbmc]].

## Appears in

- [[galois-cryptol]]
- [[galois-saw-software-analysis-workbench]]
- [[galois-verifying-wireguard-handshake-recipe-automating-formal-verifica]]
- [[link-continuous-formal-verification-amazon-s2n]]
- [[aws-lc-verification-specs-proofs-aws-libcrypto]]
- [[math-inc-brings-ai-driven-formal-verification]]
- [[math-inc-abstraction-considered-helpful]]
- [[arxiv-automating-bitvector-finite-field-equivalence-proofs-lean]]
- [[beneficialaifoundation-ongoing-quest-provably-secure-messaging]]

## Contradictions / open questions

- A capture report notes that "verified with SAW" needs scope, because AWS-LC moved part of its proofs to other tools ([[aws-lc-verification-specs-proofs-aws-libcrypto]]).
- The SAW page lists Rust support. A 2018 SAW paper covers only C, Java, and Cryptol. The difference is a time difference ([[galois-saw-software-analysis-workbench]]).
