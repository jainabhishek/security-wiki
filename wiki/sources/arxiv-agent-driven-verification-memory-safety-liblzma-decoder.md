---
title: Agent-Driven Verification of Memory Safety for liblzma Decoder Components with VST
type: source
created: 2026-12-16
updated: 2026-12-16
author: Prokhor Shlyakhtun, Alexander Gryzlov, Vladimir Kukharenko, Vasilii Nesterov, Nikolai Vasiliev, Kirill Ziborov, Eugene Zolotarev, Alex Pokras (GenProof)
date: 2026-08-30
source_url: https://arxiv.org/abs/2608.29716
source_path: raw/arxiv-agent-driven-verification-memory-safety-liblzma-decoder.md
source_id: S378
publisher: arXiv (GenProof)
evidence: preprint
edition: arXiv v1
tags: [formal-verification, vst, rocq, c, liblzma, xz, memory-safety, agents, experience-report]
---

# Agent-Driven Verification of Memory Safety for liblzma Decoder Components with VST

> An experience report on using AI agents to prove memory safety of existing production C code (the liblzma decoder) in VST and Rocq, with humans controlling every spec.

## Summary

GenProof authors proved 22 liblzma decoder function bodies, plus 5 supporting bodies, in the Verified Software Toolchain (VST) using Claude Code agents. Humans wrote and approved the models and function specs. Agents built the proof scripts. The Rocq kernel checked the proof terms. The largest proof (`lzma_decode`) has 183,268 lines of proof script for a 338-line C function. The work exposed undefined behavior in the raw LZMA1 zero-input path.

## Key points

- Scope: LZMA2 framing state machine, LZMA1 decoding core, outer decoding path, sliding-window dictionary. Excluded: `.xz` container parsing, filter framework, index, all encoders.
- What a closed `semax_body` theorem means here: no stuck execution in CompCert Clight semantics under the funspec precondition and imported contracts, plus model-relative partial functional correctness. It does not mean termination or total correctness.
- Only project-local assumptions: `malloc` and `free` body lemmas declared as Rocq `Parameter`s and the axiom `mem_mgr_rep`. An audit file runs `Print Assumptions` on every theorem.
- Human gate: a proving agent hit an unprovable goal, reported why the state was unreachable, and proposed a stronger invariant without applying it. The spec owner approved it. Agents then fixed nine producer sites.
- Execution grounding: LLDB traces compared against the model found six discrepancies before the body proof.
- Cost data: 1,595 agent sessions over 70 days. The paper has no human-only baseline and no cost figure.
- Proof size comes from C-to-Clight expansion (a macro expands 32 times), not from proof difficulty per statement (about 38 proof lines per Clight node).

## Practical takeaways

- If you let agents write proofs, make the spec and model human-owned. Give the agent a "frozen spec" rule: report a gap, never edit the spec.
- Run `Print Assumptions` (or the tool's equivalent) on every proved theorem in CI. List the allowed axioms.
- Compare the formal model against real executions (traces from a debugger or test run) before you invest in the full proof.
- For C code with unusual pointer arithmetic, expect proofs to need source changes. Record each change, because the result then applies to the changed source and not to upstream.

## Entities

[[genproof]], [[rocq]], [[anthropic]]

## Concepts

[[ai-assisted-formal-verification]], [[formal-verification]], [[memory-safety]], [[proof-trust-base]], [[specification-gap]], [[model-context-protocol]]

## Models and tools

- Claude Code 2.1.218 drove the proofs. The paper does not print the model name. Tools: Coq 8.20.1, a project fork of VST with CompCert, `rocq-lsp`.

## Notable claims & data

- 27 closed body proofs; 22 in decoder scope. Largest proof: 183,268 lines. Source totals: 1,187,329 Rocq lines.
- Scope statement: the result covers the "transformed verified-xz snapshot", not upstream liblzma, until source equivalence is shown.
- The xz backdoor (CVE-2024-3094) is not what this work targets. The paper says the backdoor used build and release machinery.

## Connections

- Same group and toolchain as [[genproof-proofs-cheap-now-specs-next]].
- Compare agent-built proofs in [[arxiv-ai-approach-verified-production-cryptographic-libraries]] (Verus, Rust) and [[arxiv-vero-can-ai-agents-build-formally-verified]] (benchmark).
- The VST toolchain: [[princeton-verified-software-toolchain]].
