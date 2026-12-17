---
title: "Aristotle found and fixed memory safety bugs in widely used C projects"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Harmonic
date: 2026-11
source_url: https://www.harmonic.fun/aristotle/case-studies/c-memory-safety/
source_path: raw/harmonic-aristotle-found-fixed-memory-safety-bugs-widely.md
source_id: S384
publisher: Harmonic
evidence: vendor-claim
edition: Aristotle for C, case study (month from manifest; the page shows no date)
tags: [aristotle, harmonic, c, memory-safety, cwe-787, cracklib, libfdt, sysstat, libmbus]
---

# Aristotle found and fixed memory safety bugs in widely used C projects

> Harmonic reports four memory-safety bugs in widely used C projects that its prover Aristotle found while trying to prove the code safe, each with an accepted fix.

## Summary

Harmonic says it ran Aristotle on four C projects: sysstat, libmbus, dtc/libfdt, and cracklib. In each case the proof attempt failed on a real bug. Aristotle returned a compiling C program that triggers the bug, then a fix, then a proof that the fixed code has no undefined behavior or failed assertions. Harmonic reports that each fix was accepted upstream and links the commits. The page names the bug classes (CWE-787, CWE-415, CWE-416, CWE-125) and the affected versions. It does not say which proof system or specification form Aristotle used. Treat it as vendor-reported. The commits are public, so the fixes can be checked.

## Key points

- sysstat 12.8.0: out-of-bounds write in `check_file_actlst()` via `sar -f` (crafted data file).
- libmbus 0.10.4 and earlier: double free plus use-after-free read in `mbus_sendrecv_request()`.
- dtc/libfdt 1.7.1 to 1.8.1: out-of-bounds read and write in overlay application. The crafted overlay passes `fdt_check_full()`.
- cracklib 2.10.0 to 2.10.3: stack overflow in `Mangle()` (512-character word, 1024-byte buffer) and three more undefined-behavior bugs.
- Harmonic's argument: these bugs need rare inputs, so tests and fuzzers miss them. A proof covers all inputs in scope.
- The bugs are fixed upstream per the page: commits ea7744be (sysstat), 13a6f844 (libmbus), 42980898 (libfdt), PRs #129 to #132 (cracklib).

## Practical takeaways

- Update to the fixed versions if you ship or run these libraries: sysstat after commit ea7744be, libmbus after 13a6f844, libfdt after 42980898, cracklib with PRs #129 to #132. Check your distribution's package for the backports.
- Treat files and overlays from other machines as untrusted input. The sysstat bug lives in data files that people copy between servers after an incident.
- For your own C code: run a prover or bounded model checker in addition to a fuzzer on parsers. A claim of "proved no undefined behavior" needs the tool, version, and assumptions; ask the vendor for them.

## Entities

[[aristotle]], [[harmonic]], [[cbmc]], [[frama-c]].

## Concepts

[[ai-assisted-formal-verification]], [[ai-vulnerability-discovery]], [[memory-safety]], [[fuzzing]], [[formal-verification]], [[specification-gap]], [[proof-trust-base]].

## Notable claims & data

- "Found bugs in every one" refers to four projects chosen by Harmonic. The page gives no count of projects tried. A selection effect is likely.
- No CVE IDs appear on the page.
- The page does not say how Aristotle states "memory safe" for C, so the scope of the after-fix proof is unknown.

## Connections

Compare [[arxiv-agent-driven-verification-memory-safety-liblzma-decoder]] (AI agent proofs of a C decoder) and [[harmonic-aristotle-expands-formal-verification-software-hardware-start]]. Related by method to [[arxiv-ai-approach-verified-production-cryptographic-libraries]].
