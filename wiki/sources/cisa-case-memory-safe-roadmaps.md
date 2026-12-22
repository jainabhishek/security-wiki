---
title: "The Case for Memory Safe Roadmaps"
type: source
created: 2026-12-16
updated: 2026-12-16
author: CISA, NSA, FBI, ASD's ACSC, CCCS, NCSC-UK, NCSC-NZ, CERT NZ
date: 2023-12-06
source_url: https://www.cisa.gov/resources-tools/resources/case-memory-safe-roadmaps
source_path: raw/cisa-case-memory-safe-roadmaps.md
source_id: S050
publisher: CISA (with NSA, FBI, partners)
evidence: standard
edition: December 2023 (TLP:CLEAR)
tags: [memory-safety, roadmap, secure-by-design, government-guidance]
---

# The Case for Memory Safe Roadmaps

> Joint government guidance that urges software vendors to publish a plan for moving from C and C++ to memory safe languages.

## Summary

CISA and seven partner agencies argue that memory safety bugs remain the most common disclosed vulnerability class. Mitigations such as training, fuzzing, SAST/DAST, ASLR, CFI, sandboxing, and hardened allocators reduce risk but do not remove the class. The guide says memory safe languages (MSLs) are the most promising fix. It gives a transition plan and lists six elements of a public "memory safe roadmap". The guide targets software manufacturers. The landing page only links to the 23-page PDF, which this capture covers.

## Key points

- Figures the guide cites: about 70 percent of Microsoft CVEs (2006-2018) and of Chromium bugs are memory safety bugs. In a Mozilla analysis, 32 of 34 critical or high bugs were memory safety bugs. Project Zero counted 67 percent of 2021 zero-days.
- Mitigations that reduce how often bugs occur: training, code coverage, secure coding guides, fuzzing, SAST/DAST, safer language subsets.
- Mitigations that reduce impact: non-executable memory, CFI, ASLR, compiler hardening, sandboxing, hardened allocators. The guide notes bypasses for each.
- Hardware: CHERI and Arm MTE (Arm estimates 1-2 percent overhead).
- Prioritize: start with new and small projects, replace self-contained components, then security-critical code (untrusted input parsing, secret keys, network, authentication). Use parallel running and wrapper applications.
- Rust `unsafe` can defeat the guarantee, so do not use it to avoid memory safety work.
- Roadmap elements: phases with dates; a date after which new code is MSL-only; training plan; plan for C and C++ dependencies; transparency updates (for example quarterly or semi-annual); CWEs for 100 percent of CVEs.
- A CEO or other business executive should sign the roadmap.

## Practical takeaways

- Write a short internal roadmap: list your C and C++ components, pick one small parsing or network component for a pilot, and set a date after which new code uses an MSL.
- Run the old and new component in parallel and compare outputs before you retire the old one.
- List C and C++ dependencies, including open source, in the roadmap.
- Keep mitigations (fuzzing, SAST, sandboxing, allocator hardening) on code that cannot move yet.
- Review every Rust `unsafe` block.
- Put a CWE on every CVE you publish.

## Entities

[[cisa]], [[nist]] (the guide cites the NIST RMF and SSDF), [[nist-ssdf]], [[project-zero]], [[microsoft]], [[google]].

## Concepts

[[memory-safety]], [[secure-by-design]], [[fuzzing]], [[static-analysis]], [[secure-development-lifecycle]], [[vulnerability-management]] (the guide asks for CWEs on every CVE).

## Notable claims & data

- Guide says about two-thirds of reported vulnerabilities in memory-unsafe languages still relate to memory issues.
- The guide names three Secure by Design principles: take ownership of customer security outcomes, radical transparency, and lead from the top.

## Connections

Confirmed in practice by [[engineering-rust-scale-added-layer-security-whatsapp]], where Meta reports a parallel-run Rust rewrite. Fits with the CISA Secure by Demand guide [[cisa-secure-demand-guide-software-customers-can-drive]], which lets customers ask vendors for such roadmaps.
