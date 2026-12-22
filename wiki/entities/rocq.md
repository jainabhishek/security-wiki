---
title: Rocq
type: entity
subtype: product
created: 2026-12-16
updated: 2026-12-21
tags: [formal-verification, proof-assistant, rocq, coq, kernel]
---

# Rocq

> Rocq Prover is the new name of Coq. It is a proof assistant with a small OCaml kernel. It underlies the proofs for CompCert, VST, and several 2026 AI proof campaigns.

## Overview

Rocq is based on a dependent type theory called the Polymorphic, Cumulative Calculus of Inductive Constructions. A small kernel written in OCaml checks all proofs. The MetaRocq project formalizes the core theory in Rocq. A reference checker, proved correct against that formalization, can shrink the trusted base ([[rocq-prover]], `docs`).

## Key facts

- Current releases at capture: Rocq Prover 9.3.0, Rocq Platform 2026.07.0, and Platform Starter v1.2.0. The site shows no release dates ([[rocq-prover]]).
- Rocq extracts OCaml, Haskell, or Scheme code. License: LGPL 2.1 ([[rocq-prover]]).
- Flagship projects named on the site: [[compcert]], the Verified Software Toolchain (VST), and Mathematical Components ([[rocq-prover]]).
- VST proved OpenSSL HMAC with SHA-256 correct, joined to a proof that HMAC is a pseudorandom function. The 2015 paper assumes the SHA-256 compression function is a PRF and excludes side channels ([[usenix-verified-correctness-security-openssl-hmac]], `peer-reviewed`).
- Anthropic and Theorem report that Claude proved the absence of crashes on any input under 64 MB for 239 entry points in 123 OSS-Fuzz libraries. The proofs are about RISC-V machine code, are checked by Rocq, and total about 180 million lines ([[anthropic-llms-making-formal-software-verification-feasible-much]], `vendor-measured`). The post names no Rocq version.
- MIT used Claude Code agents to prove the xv6 kernel against a RISC-V hardware model in Rocq. The proof has about 1.6 million lines. The authors report 13 bugs ([[arxiv-extending-concurrent-separation-logic-hardware-level-verify]], `preprint`).
- GenProof proved memory safety of 22 liblzma decoder functions in VST. A closed theorem means no stuck execution in CompCert Clight semantics, not termination ([[arxiv-agent-driven-verification-memory-safety-liblzma-decoder]], `preprint`).
- AWS s2n proofs chain a Coq proof that HMAC is a PRF with SAW proofs of the C code ([[link-continuous-formal-verification-amazon-s2n]], `peer-reviewed`).

## Relationships

- Builds on: [[compcert]] for C semantics. Used by [[genproof]] and by VST ([[program-logics]]).
- Peers: [[lean]], [[isabelle]]. Joined with [[saw-and-cryptol]] in the s2n proofs.
- Concepts: [[formal-verification]], [[proof-trust-base]], [[verified-cryptography]], [[ai-assisted-formal-verification]].

## Appears in

- [[rocq-prover]], [[princeton-verified-software-toolchain]], [[usenix-verified-correctness-security-openssl-hmac]]
- [[anthropic-llms-making-formal-software-verification-feasible-much]], [[arxiv-extending-concurrent-separation-logic-hardware-level-verify]], [[arxiv-agent-driven-verification-memory-safety-liblzma-decoder]]
- [[link-continuous-formal-verification-amazon-s2n]], [[aws-lc-verification-specs-proofs-aws-libcrypto]], [[genproof-proofs-cheap-now-specs-next]]

## Contradictions / open questions

- The Anthropic and MIT results name no Rocq version. The wiki cannot say which checker release validated them.
- The xv6 paper says its proofs were later ported to Lean ([[arxiv-extending-concurrent-separation-logic-hardware-level-verify]]). The Rocq claims apply to the arXiv v3 text only.
