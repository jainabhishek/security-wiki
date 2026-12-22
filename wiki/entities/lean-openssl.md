---
title: lean-openssl
type: entity
subtype: product
created: 2026-12-16
updated: 2026-12-16
tags: [formal-verification, lean, openssl, tls-1-3, axiom]
---

# lean-openssl

> `lean-openssl` is Axiom's Lean 4 specification of the OpenSSL 4.1.0 TLS 1.3 client. It is also the name of the related OpenSSL proof project.

## Overview

[[axiom-math]] reports a proof that a WebAssembly (Wasm) build of the OpenSSL TLS 1.3 client gives the same output bytes as `lean-openssl`. Announced 2026-12-16, with no outside review yet ([[axiom-openssl-formally-verified]], `vendor-claim`).

## Key facts

- Spec: 14,000 lines of Lean 4 based on RFC 9846. Target: OpenSSL 4.1.0 at a pinned commit. Toolchain in the repository: `leanprover/lean4:v4.35.0` ([[axiom-formally-verifying-openssl-technical-report]], [[axiom-lean-openssl-lean-4-specification-tls-1]], `docs`).
- Theorem: for a binary built with clang 23.1.1, the Wasm client and `lean-openssl` give identical output bytes at termination, against an untrusted server ([[axiom-formally-verifying-openssl-technical-report]]).
- Fixed setup: TLS 1.3 only, X25519MLKEM768 and X25519, RSA certificates, default ciphers, memory BIOs, seven API calls, threads and assembly off ([[axiom-formally-verifying-openssl-technical-report]]).
- Not covered: native builds, side channels, termination, server-side behavior ([[axiom-openssl-formally-verified]]).
- Scale reported: 345k lines of Wasm, over 11 million lines of Lean, about 25,000 pull requests by Axiom agents ([[axiom-openssl-formally-verified]]).
- RSA-PSS: forgery reduces to standard hardness assumptions. The repository has an unforgeability theorem ([[axiom-formally-verifying-openssl-mathematical-proofs-internet-infrastr]], [[axiom-lean-openssl-lean-4-specification-tls-1]]).
- Axiom says the proofs found "several subtle logical issues" that fuzzing missed. It names no bug and no CVE ([[axiom-formally-verifying-openssl-mathematical-proofs-internet-infrastr]]).
- The spec documents where OpenSSL differs from the RFC, for example wildcard host names such as `m*.example.com` ([[axiom-formally-verifying-openssl-technical-report]]).

## Relationships

- Org: [[axiom-math]]. Proved in [[lean]]. Earlier OpenSSL proof: HMAC in [[rocq]].
- Concepts: [[verified-cryptography]], [[protocol-verification]], [[specification-gap]], [[proof-trust-base]].

## Appears in

- [[axiom-openssl-formally-verified]], [[axiom-formally-verifying-openssl-technical-report]], [[axiom-lean-openssl-lean-4-specification-tls-1]], [[axiom-formally-verifying-openssl-mathematical-proofs-internet-infrastr]]

## Contradictions / open questions

- Axiom calls this the first formal proof of functional correctness for the OpenSSL TLS 1.3 client. An earlier Rocq proof covers OpenSSL HMAC, so "first" holds only for this executable client ([[usenix-verified-correctness-security-openssl-hmac]]).
- The announcement pages name no Lean version or checker. Only the repository names v4.35.0, and the Lean kernel bug fixed after v4.31.0 is not discussed.
- The repository README names no C-level proof of the spec ([[axiom-lean-openssl-lean-4-specification-tls-1]]).
