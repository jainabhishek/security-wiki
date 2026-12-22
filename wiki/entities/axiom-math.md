---
title: Axiom Math
type: entity
subtype: org
created: 2026-12-16
updated: 2026-12-16
tags: [formal-verification, lean, openssl, ai-prover, vendor]
---

# Axiom Math

> A company that uses AI agents to write Lean proofs of real software; its main security result is a proof about an OpenSSL TLS 1.3 client built to WebAssembly.

## Overview

Axiom compiled the OpenSSL TLS 1.3 client to WebAssembly (Wasm), imported the binary into Lean, and proved it equal to a Lean specification called `lean-openssl` ([[axiom-openssl-formally-verified]]). The announcement is dated 2026-12-16. The claims are `vendor-claim`: outside parties could not yet check them when the page was read ([[axiom-openssl-formally-verified]]).

## Key facts

- Theorem: the Wasm client and `lean-openssl` produce identical output bytes when the client stops, against an untrusted server ([[axiom-formally-verifying-openssl-technical-report]]).
- Proof target: a Wasm binary that clang 23.1.1 builds from the OpenSSL C code. Axiom writes its own Lean semantics for Wasm ([[axiom-formally-verifying-openssl-technical-report]]).
- Specification: `lean-openssl`, about 14,000 lines of Lean 4, written from RFC 9846. It targets OpenSSL 4.1.0 at a pinned commit and uses toolchain `leanprover/lean4:v4.35.0` ([[axiom-lean-openssl-lean-4-specification-tls-1]]).
- Scale reported on the site: 345k lines of Wasm, over 11 million lines of Lean, and about 25,000 pull requests by Axiom agents ([[axiom-openssl-formally-verified]]).
- Fixed configuration: TLS 1.3 only, `X25519MLKEM768` and `X25519`, RSA certificates, default cipher suites, memory BIOs, and seven API functions ([[axiom-formally-verifying-openssl-technical-report]]).
- Not covered: native OpenSSL builds, side channels and timing, termination, and server-side behavior ([[axiom-openssl-formally-verified]], [[axiom-formally-verifying-openssl-technical-report]]).
- Extra result: forging an OpenSSL RSA-PSS signature reduces to standard hardness assumptions. Accepting short signatures allows malleability but not new-message forgery ([[axiom-formally-verifying-openssl-technical-report]]).
- Axiom reports "several subtle logical issues" in OpenSSL. It gives no details and says it works with the maintainers on fixes before advisories ([[axiom-openssl-formally-verified]]).
- The Lean kernel version is not named on the pages read, so the claim lacks the Lean version and checker that the wiki rule requires ([[axiom-openssl-formally-verified]]).

## Relationships

- Builds its proofs in [[lean]]. The trust questions are in [[proof-trust-base]].
- The scope of the proof is a case study for [[specification-gap]] and [[formal-verification]].
- Part of the wider trend in [[ai-assisted-formal-verification]] and [[verified-cryptography]].
- Compared with [[harmonic]], [[math-inc]], and [[genproof]], which also sell or publish AI-written proofs.
- Appears in the Lean FRO timeline: [[lean-fro]].

## Appears in

- [[axiom-openssl-formally-verified]]
- [[axiom-formally-verifying-openssl-technical-report]]
- [[axiom-formally-verifying-openssl-mathematical-proofs-internet-infrastr]]
- [[axiom-lean-openssl-lean-4-specification-tls-1]]
- [[lean-4-homepage]]
- [[lean-fro]]

## Contradictions / open questions

- "First" claim: Axiom calls the result the first of its kind. The capture reports say it holds only for the executable TLS 1.3 client. An earlier Rocq proof covers OpenSSL HMAC ([[usenix-verified-correctness-security-openssl-hmac]]).
- The bug claims name no bug and no CVE. Treat them as unchecked.
