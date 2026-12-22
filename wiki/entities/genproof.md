---
title: GenProof
type: entity
subtype: org
created: 2026-12-16
updated: 2026-12-16
tags: [formal-verification, rocq, vst, spec-gap, ai-prover]
---

# GenProof

> A company that uses AI agents to prove C code in Rocq and the Verified Software Toolchain, and that argues the specification is now the hard part.

## Overview

GenProof publishes a tool, QuickProof, and a paper on proving liblzma decoder code. Its main argument: a proof checker confirms the stated theorem, not that the theorem says what you meant ([[genproof-proofs-cheap-now-specs-next]]). The bug counts are `vendor-claim`.

## Key facts

- QuickProof: the user writes a spec as a small C program. `qp assemble` makes a Rocq theorem. Agents prove it in VST. `qp verify` rebuilds the proof from a fresh clone and checks that the statement did not change ([[genproof-proofs-cheap-now-specs-next]]).
- Agents may edit only proof files. `qp verify` also checks that only standard axioms are used ([[genproof-proofs-cheap-now-specs-next]]).
- GenProof reports more than 300 bugs from trying to prove specs for dozens of C projects ([[genproof-proofs-cheap-now-specs-next]]).
- It reports a Redis listpack bug in versions 8.8 and later that misreads entries written by 8.6 and earlier ([[genproof-proofs-cheap-now-specs-next]]).
- liblzma: authors from GenProof closed 22 decoder bodies and 5 supporting bodies, using Claude Code agents ([[arxiv-agent-driven-verification-memory-safety-liblzma-decoder]]).
- The largest proof, `lzma_decode`, has 183,268 lines of proof script for a 338-line C function. Proof work took 1,595 agent sessions over 70 days ([[arxiv-agent-driven-verification-memory-safety-liblzma-decoder]]).
- A closed theorem means no stuck execution in CompCert Clight semantics under the stated specs. It does not mean termination ([[arxiv-agent-driven-verification-memory-safety-liblzma-decoder]]).
- The paper has no human-only baseline and no cost figure ([[arxiv-agent-driven-verification-memory-safety-liblzma-decoder]]).

## Relationships

- Concepts: [[specification-gap]], [[ai-assisted-formal-verification]], [[formal-verification]], [[proof-trust-base]].
- Tools: [[rocq]], [[code-proof]]. Proof base: [[compcert]].
- Disputes the scope of the Anthropic and Theorem OSS-Verify proofs: [[anthropic]].
- Peers: [[axiom-math]], [[harmonic]], [[math-inc]].

## Appears in

- [[genproof-proofs-cheap-now-specs-next]]
- [[arxiv-agent-driven-verification-memory-safety-liblzma-decoder]]

## Contradictions / open questions

- GenProof says the OSS-Verify specs derive from fuzz targets that discard results, so they rule out crashes only. Anthropic and Theorem present the same proofs as verification of the libraries ([[genproof-proofs-cheap-now-specs-next]]). The OSS-Verify claim is on [[anthropic-llms-making-formal-software-verification-feasible-much]] (summarised there as the Anthropic and Theorem OSS-Verify result).
- GenProof reports a two-decade-old Linux kernel flaw in a component that Anthropic and Theorem had checked. It gives no CVE ID ([[genproof-proofs-cheap-now-specs-next]]).
