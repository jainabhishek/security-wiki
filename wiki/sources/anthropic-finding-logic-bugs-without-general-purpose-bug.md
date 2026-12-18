---
title: "Finding logic bugs without general-purpose bug oracles"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Marius Fleischer, Alex Matrosov, Nicholas Carlini, Milad Nasr (Anthropic Frontier Red Team)
date: 2026-12-02
source_url: https://www.anthropic.com/research/finding-logic-bugs
source_path: raw/anthropic-finding-logic-bugs-without-general-purpose-bug.md
source_id: S234
publisher: Anthropic Frontier Red Team
evidence: vendor-measured
models: ["Claude Mythos 5", "Claude Mythos 5.2", "Claude Mythos Preview", "Claude Opus 5", "Claude Sonnet 5", "Claude Opus 4.5", "Claude Sonnet 4.5"]
as_of: 2026-12-16
tags: [ai-vulnerability-discovery, logic-bugs, benchmark, fuzzing, symbolic-execution, anthropic]
---

# Finding logic bugs without general-purpose bug oracles

> Anthropic measures four ways to use an LLM to find logic bugs. Simple agentic code review beats fuzzing and symbolic execution.

## Summary

Anthropic's Frontier Red Team defines a logic bug as behavior that breaks an implicit program rule (an invariant). Tools such as sanitizers find memory bugs without knowing program intent. They cannot find logic bugs. The team tests four LLM methods on 21 historical logic bugs in SQLite, zstd, brotli, and image-png. Agentic code review and "informal correctness proofs" (a natural-language proof used only to surface bugs) win. LLM-written fuzzing asserts and LLM-driven symbolic execution find nothing when the model gets no hint. The team then reports 0-day logic bugs in Caliptra, macOS, the Rust compiler, and the Linux eBPF verifier.

## Key points

- Benchmark: 21 bugs, 3 runs per bug, up to 1,000 submitted inputs per run, no feedback during a run. A bug counts as found when the input behaves differently on the unpatched and patched commits.
- Blind setting (source only) versus informed setting (the violated invariant is also given).
- With Claude Mythos 5, blind: agentic code review rediscovered 11 of 21 bugs. Fuzzing oracles and symbolic execution rediscovered 0.
- Informed setting: symbolic execution finds 13 and fuzzing finds 15 of 21, but the LLM found each bug by reading the source and then forced the tool to reach it.
- Informed setting overall: 20 to 21 of 21 bugs found. The hard step is forming the invariant, not testing it.
- Blind rediscovery by model: Sonnet 4.5, 1; Opus 4.5, 5; newer Opus, 9 to 13; Claude Mythos, 11 to 15.
- Memorization check: Opus 5 and later remember 8 to 10 of the 10 bugs public in 2016 to 2024. For the 9 bugs no model remembers, Opus 5 and later still find 2 to 5; Claude 4.5 models and Sonnet 5 find 0 to 1.
- Outside the benchmark, Claude Mythos 5.2 found 241 bugs, 216 of them logic bugs. Claude Mythos Preview found 118, 95 of them logic bugs. Claude 4.5 models found 17 to 18.
- 316 unique bugs in total. 189 were fixed or known. Anthropic reports the other 127 to maintainers.
- 0-days: Caliptra CVE-2026-11835 (time-of-check-to-time-of-use in the ROM firmware update), macOS CVE-2026-43783 (root helper trusts any sandboxed caller), a Rust compiler type-safety hole (rust-lang/rust issue 160525), and eBPF verifier CVE-2026-98041 (32-bit comparison treated like a 64-bit null check). The eBPF work found over a hundred verifier soundness bugs.

## Practical takeaways

- Start with plain agentic code review of your own repository, with source access and the ability to run inputs. Do this before you buy or build fuzzing-plus-LLM or symbolic-execution tooling. Anthropic reports this order gave the best results.
- Ask the agent to name the invariants of each component and to try to break them. The informed setting shows that the agent tests an invariant well once it has one.
- Give the agent a way to run the code and submit a concrete failing input. A bug report with a triggering input is easy to grade and to triage.
- Aim review at privilege boundaries: root helpers, firmware update paths, and verifiers. Three of the four 0-days sit there.
- Check for time-of-check-to-time-of-use patterns where code reads one buffer twice (verify, then load).
- Plan for the volume. The team found 316 bugs on old versions and needed an LLM judge to deduplicate. Budget triage time.
- Memory-safe language choice does not remove logic bugs. Caliptra is Rust and still had a high-impact flaw.

## Entities

[[anthropic]], [[claude-code]], [[project-zero]]

## Concepts

[[ai-vulnerability-discovery]], [[fuzzing]], [[static-analysis]], [[secure-code-review]], [[memory-safety]], [[ai-security-benchmarks]], [[formal-verification]], [[coordinated-vulnerability-disclosure]]

## Notable claims & data

- Anthropic reports that the simple method beat the complex ones. All numbers come from Anthropic's own benchmark of 21 bugs in four projects, so the benchmark is small and the vendor ran it.
- The grader does not check the model's reasoning. It checks only that the input changes behavior between commits.
- Models named in the post are named by printed name only. The post prints no API model IDs.
- CVE-2026-11835 (Caliptra), CVE-2026-43783 (macOS `DesktopServicesHelper`), and CVE-2026-98041 (eBPF) are cited as fixed or in progress by their maintainers.
- The "informal correctness proof" has no formal guarantee. Anthropic uses it only to surface bugs. It is not a proof in the sense of [[formal-verification]].

## Connections

- Extends the earlier Anthropic claim, cited in the post, that pointing Claude Code at a codebase finds memory safety bugs.
- Same team and similar workflow as [[anthropic-finding-fixing-18-year-old-vulnerability-server]] and [[anthropic-defending-code-reference-harness]].
- Compare [[arxiv-cybergym-e2e-scalable-real-world-benchmark-ai]] and [[arxiv-patchbench-evaluating-ai-agents-vulnerability-patching]], which benchmark agents on real bugs.
