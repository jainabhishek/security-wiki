---
title: "lean-openssl: A Lean 4 specification of the TLS 1.3 client in OpenSSL 4.1.0 and the cryptography it uses"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Axiom Math
date: 2026-12
source_url: https://github.com/AxiomMath/lean-openssl
source_path: raw/axiom-lean-openssl-lean-4-specification-tls-1.md
source_id: S374
publisher: Axiom Math (GitHub)
evidence: docs
edition: OpenSSL 4.1.0 (pinned commit); Lean v4.35.0
tags: [lean-openssl, axiom, tls-1-3, openssl, rsa-pss, lean, specification]
---

# lean-openssl: A Lean 4 specification of the TLS 1.3 client in OpenSSL 4.1.0 and the cryptography it uses

> The Axiom Math repository that holds a Lean specification of what the OpenSSL 4.1.0 TLS 1.3 client must do, an RSA-PSS security proof, and a demo HTTPS client.

## Summary

The repository defines in Lean 4 what a correct TLS 1.3 client is, for OpenSSL 4.1.0 at a pinned commit. It covers the handshake, certificate policy, key schedule, record protection, and the crypto schemes (hashes, MACs and KDFs, AEAD, key exchange including X25519MLKEM768, signatures, curves, ASN.1, random bit generators). It adds an RSA-PSS security proof that includes an unforgeability theorem. An HTTPS example uses a "verified reference implementation"; its sockets and host I/O are not verified. The pages read give no statement that the OpenSSL C code was proved to meet this spec. The title says "specification", and the README names no C-level proof.

## Key points

- Target: the TLS 1.3 client in OpenSSL 4.1.0, pinned to commit `2f4e3a5f...`.
- Lean toolchain: `leanprover/lean4:v4.35.0`.
- `make check` fetches the Mathlib cache, builds, and runs audits. `make tls-app` builds the HTTPS demo.
- RSA-PSS: a security proof with an unforgeability theorem, at `security-proofs/rsa-pss/RsaPss.lean`, line 70.
- Unverified: the sockets and host I/O of the HTTPS example.
- Crypto coverage includes X25519MLKEM768 (X25519 with ML-KEM), ECDSA over prime and binary fields, and certificate validation in `pki/`.
- The object identifier table is generated from pinned OpenSSL source and committed, so the build needs no network.

## Practical takeaways

- Do not read this repository as proof that OpenSSL 4.1.0 is correct. Read it as a precise written spec of the client, plus a reference implementation in Lean.
- Use the `make check` audits as a model for your own Lean proof repositories: build and audit in one CI command.
- If you want to test OpenSSL against the spec, you need a harness (for example differential testing against the Lean reference). The README does not describe one.
- Record the OpenSSL commit and the Lean version in any claim you make from this repository.

## Entities

[[lean-openssl]], [[axiom-math]], [[lean]]

## Concepts

[[verified-cryptography]], [[protocol-verification]], [[formal-verification]], [[specification-gap]], [[proof-trust-base]], [[ai-assisted-formal-verification]]

## Notable claims & data

- The README title and text name a specification and a proof of RSA-PSS unforgeability. They do not claim a proof that the OpenSSL C code meets the spec.
- Scope of "verified reference implementation": the HTTPS example uses it, with unverified I/O.
- This capture did not open the proof files, the audit scripts, or the axiom list, so it does not check what the audits reject.
- Lean v4.35.0 is after the 2026 Lean kernel fix (v4.31.0 and earlier were affected).

## Connections

- Extends [[axiom-formally-verifying-openssl-mathematical-proofs-internet-infrastr]] and [[axiom-formally-verifying-openssl-technical-report]], the Axiom posts about this effort.
- Related to [[usenix-verified-correctness-security-openssl-hmac]], an earlier proof about OpenSSL code (HMAC).
- Related to [[lean-comparator]] and [[lean4checker]], checkers for Lean proofs.
