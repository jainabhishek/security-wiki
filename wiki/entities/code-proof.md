---
title: code-proof
type: entity
subtype: product
created: 2026-12-16
updated: 2026-12-16
tags: [formal-verification, lean, agents, meta, bug-finding]
---

# code-proof

> `code-proof` is Meta's coding-agent skill that finds bugs with small Lean models and proves C code free of undefined behavior.

## Overview

The skill installs in Claude Code and other agent harnesses. It has three lanes: breeze, flight, and cert ([[meta-facebookresearch-code-proof]], `docs`). Meta released it with Leanified Hoare Logic (LHL) and ProofCert on 2026-12-14 ([[meta-code-proof-everybody]], `vendor-claim`).

## Key facts

- Breeze: encode a few functions in a small Lean model and replay any counterexample on the real code. It takes minutes. Flight: an LLM writes semantics for 15 languages, and checks multi-function properties. Cert: proves C code in CompCert's `Csem` ([[meta-facebookresearch-code-proof]]).
- Flight's semantics are "bootstrapped examples, not complete language specs" ([[meta-facebookresearch-code-proof]]).
- Cert covers C only on Linux x86_64. It does not cover signed overflow, termination, stack overflow, or unmodelled concurrency ([[meta-facebookresearch-code-proof]]).
- Every report must state the lane, the theorem scope, and what stayed unchecked. `audit.sh` rejects `sorry` and extra axioms ([[meta-facebookresearch-code-proof]]).
- Meta's worked example is the Apache HTTP Server 2.4.51 path normalizer after the patches for CVE-2021-41773 and CVE-2021-42013. The proof is about the path string, not filesystem resolution ([[meta-code-proof-everybody]]).
- ProofCert needs Lean v4.35.0 and replays proofs with `tools/replay.sh` ([[meta-facebookresearch-proofcert]], `docs`).
- LHL paper: four proof methods reach close success rates at full budget. On Textbook-83, `vcgen` reaches 96.4% and `opsem` 89.2%. The authors call the results preliminary ([[arxiv-leanified-hoare-logic]], `preprint`).
- The skill has no sandbox. The README advises a disposable worktree or container for untrusted code ([[meta-facebookresearch-code-proof]]).

## Relationships

- Built on [[lean]] and [[compcert]]. Org: [[meta]]. Related: [[aristotle]], [[alphaproof-code]].
- Concepts: [[ai-assisted-formal-verification]], [[program-logics]], [[specification-gap]], [[coding-agent-security]].

## Appears in

- [[meta-facebookresearch-code-proof]], [[meta-code-proof-everybody]], [[meta-facebookresearch-proofcert]], [[arxiv-leanified-hoare-logic]], [[meta-facebookresearch-leanified-hoare-logic]], [[lean-fro]]

## Contradictions / open questions

- Meta's blog reports bugs found on internal code but names none. The wiki cannot check that claim ([[meta-code-proof-everybody]]).
- The blog and paper name no Lean version. Only ProofCert names v4.35.0.
