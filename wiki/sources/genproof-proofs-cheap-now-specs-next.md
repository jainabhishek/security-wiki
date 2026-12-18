---
title: Proofs are cheap now. Specs are next
type: source
created: 2026-12-16
updated: 2026-12-16
author: GenProof
date: 2026-11-02
source_url: https://www.genproof.com/blog/quickproof
source_path: raw/genproof-proofs-cheap-now-specs-next.md
source_id: S376
publisher: GenProof
evidence: vendor-claim
tags: [formal-verification, c, specification, rocq, vst, bug-finding, quickproof]
---

# Proofs are cheap now. Specs are next

> GenProof argues that AI makes proofs cheap but leaves the spec as the hard part, and presents QuickProof, which turns a C test-like spec into a Rocq theorem.

## Summary

GenProof says a proof checker confirms that the stated theorem holds, not that the theorem is the one you meant. An agent that cannot find a proof may weaken the statement. QuickProof fixes the statement first: the user writes a spec as a small C program, `qp assemble` turns it into a Rocq theorem, agents prove it in VST, and `qp verify` rebuilds the proof from a fresh clone and checks that the statement did not change. GenProof reports more than 300 bugs found this way and disputes how much the OSS-Verify proofs say about library behavior.

## Key points

- Spec language: C with `nondet_*`, `qp_assume`, and `qp_assert`.
- The theorem covers every `qp_assert` for every allowed input, plus no undefined behavior (no memory errors, division by zero, bad shifts, signed overflow).
- Agents may change only proof files. `qp verify` checks the statement is unchanged and that only standard axioms are used.
- GenProof reports a Redis listpack bug in versions 8.8 and later that misreads entries written by 8.6 and earlier. Tests and fuzzing missed it because they only round-trip within one version.
- GenProof reports a two-decade-old, remotely exploitable flaw in a Linux kernel component that Anthropic and Theorem had checked. The post gives no CVE ID.
- GenProof reports bugs in all six libraries it tested from the OSS-Verify release. Its reading is that those statements are derived from fuzz targets that discard results.

## Practical takeaways

- Write specs from a source of truth that does not depend on your code, such as a format specification or documented promises. GenProof's Redis spec used the listpack format specification, not Redis's writer.
- Review the spec as carefully as you review code. The spec decides what a proof means.
- In CI, fail when a proof's theorem statement changes or when the proof adds axioms. This is the check that `qp verify` performs.
- Add cross-version tests for stored formats. Round-trip tests inside one version miss bugs that appear on upgrade.

## Entities

[[genproof]], [[anthropic]], [[rocq]], [[lean]]

## Concepts

[[ai-assisted-formal-verification]], [[specification-gap]], [[proof-trust-base]], [[memory-safety]], [[formal-verification]], [[fuzzing]]

## Notable claims & data

- All bug counts and the two named-bug claims are GenProof's own. The bugs are listed at bugs.genproof.com and in upstream issues (redis 16078, zstd 4881).
- The claim about OSS-Verify rests on GenProof's reading of how those statements were derived. It is not a claim that the OSS-Verify proofs are wrong.
- Scope of QuickProof proofs: VST in Rocq, the C source as compiled by a C front end. The post does not state the Rocq or VST versions.

## Connections

- Disputes the strength of the specs in [[anthropic-llms-making-formal-software-verification-feasible-much]].
- Same toolchain as [[arxiv-agent-driven-verification-memory-safety-liblzma-decoder]] (GenProof authors).
- Related: [[harmonic-aristotle-expands-formal-verification-software-hardware-start]].
