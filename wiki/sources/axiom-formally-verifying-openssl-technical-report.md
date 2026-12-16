---
title: Formally Verifying OpenSSL - Technical Report
type: source
created: 2026-12-16
updated: 2026-12-16
author: Axiom Math
date: 2026-12-16
source_url: https://axiommath.ai/research/technical-report-openssl
source_path: raw/axiom-formally-verifying-openssl-technical-report.md
source_id: S361
publisher: Axiom Math
evidence: vendor-claim
edition: OpenSSL TLS 1.3 client compiled with clang 23.1.1 to Wasm; specification from RFC 9846; no Lean version stated
status:
superseded_by: []
tags: [openssl, tls-1-3, lean-4, webassembly, rsa-pss, scope-and-assumptions]
---

# Formally Verifying OpenSSL - Technical Report

> The scope, assumptions, and method behind Axiom's proof that a Wasm build of the OpenSSL TLS 1.3 client equals a Lean 4 specification.

## Summary

The report states what Axiom proved and what it did not. The proof target is a WebAssembly (Wasm) binary that clang 23.1.1 builds from the OpenSSL C code. Axiom writes an operational semantics for Wasm in Lean. The specification is `lean-openssl`, 14,000 lines of Lean 4 based on RFC 9846. The theorem says a standalone client that runs the Wasm binary and `lean-openssl` give identical output bytes when they stop, against an untrusted server. A second result is about the RSA-PSS signature check: it is sound, and forgery reduces to standard hardness assumptions. The report lists many limits: one fixed configuration, no threads, no side channels, and no claim about infinite loops.

## Key points

- **Theorem.** The Wasm client and `lean-openssl` produce identical output bytes at termination, with an untrusted server.
- **Fixed configuration.** TLS 1.3 only; key exchange `X25519MLKEM768` and `X25519`; RSA certificates; default cipher suites; standard certificate and hostname checks; memory BIOs, not sockets.
- **API scope.** Seven functions: `SSL_connect`, `SSL_read_ex`, `SSL_write_ex`, `SSL_shutdown`, `SSL_get_error`, `BIO_write`, `BIO_read`. Buffers stay within 1 GiB.
- **Build.** Threads and architecture-specific assembly are off.
- **Certificates.** Server keys: RSA, Ed25519, ECDSA P-384. Every trust anchor has an RSA key. No IP or AS-number extensions.
- **Not covered.** Microarchitectural side channels and timing; infinite loops and unbounded recursion; behavior after out-of-memory in `lean-openssl`.
- **Memory.** Allocation is assumed to succeed up to the Wasm 4 GiB address space.
- **Specification gaps documented.** Where the RFC leaves a choice (ClientHello randomness comes from a three-level AES-256 CTR_DRBG hierarchy), and where OpenSSL deviates. Example: OpenSSL accepts wildcards such as `m*.example.com`, which RFC 9525 does not allow.
- **RSA-PSS.** The proof shows that accepting signatures shorter than k octets breaks strong unforgeability (malleability) but not new-message unforgeability.
- **Testing link.** `lean-openssl` runs, so teams can differential-test it against native OpenSSL.

## Practical takeaways

- Copy this report's structure when you write a proof claim: theorem statement, build flags, configuration, API surface, and an explicit "not covered" list.
- If you deploy OpenSSL with threads, assembly, other cipher suites, or non-RSA anchors, treat the proof as not applying to your build.
- Use `lean-openssl` as a reference for differential tests of your own TLS client wrapper, if your configuration is close to the fixed one.
- Hostname checks: if you rely on OpenSSL's wildcard matching, know that it accepts patterns that RFC 9525 rejects, and add your own check if the difference matters.

## Entities

[[lean-openssl]], [[axiom-math]], [[lean]], [[oss-fuzz]].

## Concepts

[[verified-cryptography]], [[formal-verification]], [[proof-trust-base]], [[specification-gap]], [[protocol-verification]], [[ai-assisted-formal-verification]].

## Notable claims & data

- The report states no Lean version and no name for the checker, so a reader cannot apply the Lean kernel-bug rule in `CLAUDE.md` from this page alone.
- The proof is about the Wasm build, not the C source and not a native build. The report does not say how far the Wasm result carries to a native binary.
- Axiom reports bugs found by the proofs and gives no details.
- The report cites a Rocq proof of OpenSSL's HMAC module as prior work ([[usenix-verified-correctness-security-openssl-hmac]]). So the claim that end-to-end verification "remained elusive" refers to the executable TLS client, not to every OpenSSL module.

## Connections

- Announcement: [[axiom-formally-verifying-openssl-mathematical-proofs-internet-infrastr]].
- Code release: [[axiom-lean-openssl-lean-4-specification-tls-1]]; second page: [[axiom-openssl-formally-verified]].
- Method contrast: [[deepmind-alphaproof-code-verifying-signal-s-security-machine]] and [[anthropic-llms-making-formal-software-verification-feasible-much]] prove properties of compiled machine code (AArch64, RISC-V). Axiom proves equivalence of a Wasm binary to a Lean specification.
- TLS 1.3 analysis at the design level (symbolic model): [[cispa-comprehensive-symbolic-analysis-tls-1-3]].
