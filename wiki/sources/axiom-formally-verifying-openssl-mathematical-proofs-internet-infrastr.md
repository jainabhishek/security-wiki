---
title: "Formally Verifying OpenSSL: Mathematical Proofs for Internet Infrastructure"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Axiom Math
date: 2026-12-16
source_url: https://axiommath.ai/research/verifying-openssl/
source_path: raw/axiom-formally-verifying-openssl-mathematical-proofs-internet-infrastr.md
source_id: S360
publisher: Axiom Math (with the OpenSSL Foundation)
evidence: vendor-claim
edition: OpenSSL TLS 1.3 client, Wasm build; the post names no OpenSSL or Lean version (see the technical report page)
status:
superseded_by: []
tags: [openssl, tls-1-3, lean-4, webassembly, rsa-pss, ai-verification]
---

# Formally Verifying OpenSSL: Mathematical Proofs for Internet Infrastructure

> Axiom's announcement, with the OpenSSL Foundation, of a proof that a WebAssembly build of the OpenSSL TLS 1.3 client matches a Lean 4 specification.

## Summary

Axiom reports the first formal proof of functional correctness for the OpenSSL TLS 1.3 client. The proof does not use the C source. Axiom compiles OpenSSL to WebAssembly (Wasm) and proves that the Wasm binary and `lean-openssl`, its own Lean 4 TLS 1.3 client, give the same outputs for every input, for supported setups. Axiom says the proof found "several subtle logical issues" in OpenSSL that fuzzing missed. It is fixing these with the OpenSSL maintainers in private. Axiom also reports a proof about RSA-PSS signatures: forging one without the private key is as hard as breaking the underlying assumptions. The post leaves the exact scope and assumptions to the [[axiom-formally-verifying-openssl-technical-report]].

## Key points

- Claim: "first formal proof of functional correctness" for the OpenSSL TLS 1.3 client. This is Axiom's claim; the scope is in the technical report.
- Method: Wasm as the proof target; `lean-openssl` as the specification; equal outputs "for every possible input" in supported setups.
- Bug claim: several subtle logical issues; no bug, CVE, or count is named; disclosure to follow after fixes.
- Crypto claim: RSA-PSS forgery reduces to the underlying hardness assumptions, using Lean-checked computational bounds.
- Quote from Matt Caswell (OpenSSL Foundation Executive Director): Axiom shared findings responsibly and gave time to assess them.
- Code: `github.com/AxiomMath/lean-openssl`.

## Practical takeaways

- Do not write "OpenSSL is verified" in a security document. Write the scope from the technical report: client only, TLS 1.3 only, fixed configuration, Wasm build, no side-channel proof.
- Watch the OpenSSL security advisories for the fixes that this work triggers, and keep your OpenSSL version current.
- If you build a TLS client on OpenSSL with a different configuration (threads, other cipher suites, sockets), assume the proof does not cover it.
- Use the same disclosure habit with your own researchers: report in private, give the maintainer time, publish after the fix.

## Entities

[[lean-openssl]], [[axiom-math]], [[lean]], [[oss-fuzz]].

## Concepts

[[formal-verification]], [[ai-assisted-formal-verification]], [[verified-cryptography]], [[proof-trust-base]], [[specification-gap]], [[fuzzing]], [[coordinated-vulnerability-disclosure]].

## Notable claims & data

- This is a vendor-claim page. The post gives no Lean version, checker name, proof size, or effort figure.
- The claim "fuzzing missed these bugs" is Axiom's. No bug is public yet, so nobody outside Axiom and OpenSSL can check it.
- "Every possible execution path" holds only inside the technical report's assumptions. See the scope list there.

## Connections

- Full scope and assumptions: [[axiom-formally-verifying-openssl-technical-report]].
- The code release: [[axiom-lean-openssl-lean-4-specification-tls-1]]. A second Axiom page: [[axiom-openssl-formally-verified]].
- Related work on the same library: [[usenix-verified-correctness-security-openssl-hmac]], [[aws-lc-verification-specs-proofs-aws-libcrypto]].
- [[anthropic-llms-making-formal-software-verification-feasible-much]] also reports bugs found while attempting proofs.
