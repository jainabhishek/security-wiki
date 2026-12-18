---
title: "OpenSSL, formally verified (Axiom project site)"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Axiom Math
date: 2026-12-16
source_url: https://openssl.axiommath.ai
source_path: raw/axiom-openssl-formally-verified.md
source_id: S383
publisher: Axiom Math
evidence: vendor-claim
edition: OpenSSL 4.1.0 TLS 1.3 client; RFC 9846; clang 23.1.1
tags: [lean, openssl, tls, webassembly, axiom, lean-openssl, ai-proofs]
---

# OpenSSL, formally verified (Axiom project site)

> Axiom reports a Lean proof that a WebAssembly build of the OpenSSL 4.1.0 TLS 1.3 client gives the same output as a 14,000-line Lean reference, in a fixed setup.

## Summary

Axiom compiled the OpenSSL TLS 1.3 client to WebAssembly (Wasm) and imported the binary into Lean. It proved that the binary and `lean-openssl` give the same output bytes when the client ends, against an untrusted server. `lean-openssl` is a Lean version of TLS 1.3 built from RFC 9846. The site reports 345k lines of Wasm, over 11 million lines of Lean, and about 25,000 pull requests by Axiom agents. Axiom says the proofs surfaced several issues in OpenSSL and that it is working with the OpenSSL maintainers on fixes before public advisories. This is a vendor announcement dated 2026-12-16. No outside review exists yet in this capture. This page was captured from the site plus Axiom's blog post and technical report.

## Key points

- The theorem covers a Wasm build, not native OpenSSL. The site says "Native builds of OpenSSL are not covered."
- It covers one TLS 1.3 connection in a fixed setup: TLS 1.3 only, X25519MLKEM768 and X25519, RSA certificates, default ciphers, memory BIOs, seven API calls.
- It does not show termination, side-channel resistance, or server-side behavior. If `lean-openssl` runs out of memory or exceeds retry limits, Axiom makes no claim.
- The trusted base includes the Lean kernel (version not stated on the pages), Axiom's Lean model of Wasm semantics, and the reader's judgment that `lean-openssl` is correct TLS 1.3. The compiler (clang 23.1.1) is not trusted for this claim, because the proof is about the Wasm output. Axiom asks readers to audit the 14k-line spec.
- `lean-openssl` records where OpenSSL differs from the RFC, for example wildcard hostnames like `m*.example.com`.
- Extra proof: forging OpenSSL RSA-PSS signatures reduces to standard hardness assumptions; accepting short signatures allows malleability but not new-message forgery.
- Bugs: Axiom reports "several subtle logical issues" with no details yet.

## Practical takeaways

- Do not say "OpenSSL is verified" in a policy or a vendor review. The accurate statement: one TLS 1.3 client build, in Wasm, in a fixed configuration, is proved equal to a Lean spec, as reported by Axiom.
- Keep patching OpenSSL through your normal channel. Watch for the advisories that Axiom says will follow.
- If you build assurance on top of this, read the scope list in the technical report and map your own configuration against it (cipher suites, certificate types, threading, platform).
- Use `lean-openssl` as an executable test oracle: cross-fuzz your TLS client against it (Axiom says it supports this).

## Entities

[[axiom-math]], [[lean]], [[lean-openssl]].

## Concepts

[[ai-assisted-formal-verification]], [[formal-verification]], [[proof-trust-base]], [[specification-gap]], [[verified-cryptography]], [[protocol-verification]], [[coordinated-vulnerability-disclosure]].

## Notable claims & data

- Counts (345k, 11M+, about 25,000, 14k) are Axiom's. Nobody outside Axiom has checked them in this capture.
- "First formal proof of functional correctness for the OpenSSL TLS 1.3 client" is Axiom's claim, made with the OpenSSL Foundation. The report itself cites older partial work: an HMAC proof in Rocq and a handshake state machine analysis.
- The Lean version and checker are not printed on these pages. Any claim built on them needs the Lean version and kernel status; see [[lean-postmortem-kernel-soundness-bug-14576]].

## Connections

Same project as [[axiom-formally-verifying-openssl-mathematical-proofs-internet-infrastr]] (blog), [[axiom-formally-verifying-openssl-technical-report]], and [[axiom-lean-openssl-lean-4-specification-tls-1]] (repo). Earlier OpenSSL work: [[usenix-verified-correctness-security-openssl-hmac]]. Compare [[microsoft-verifying-rust-cryptography-symcrypt-standards-code]] and [[hacl-evercrypt-manual]].
