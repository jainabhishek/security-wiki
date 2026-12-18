---
title: Guidelines on Minimum Standards for Developer Verification of Software (NISTIR 8397)
type: source
created: 2026-12-16
updated: 2026-12-16
author: Paul E. Black, Barbara Guttman, Vadim Okun
date: 2021-10
source_url: https://nvlpubs.nist.gov/nistpubs/ir/2021/NIST.IR.8397.pdf
source_path: raw/nist-guidelines-minimum-standards-developer-verification-software.md
source_id: S325
publisher: NIST (with NSA)
evidence: standard
edition: NISTIR 8397, October 2021
tags: [nist, verification, testing, executive-order-14028, minimum-standard]
---

# Guidelines on Minimum Standards for Developer Verification of Software (NISTIR 8397)

> A NIST report, ordered by Executive Order 14028, that lists eleven minimum verification techniques every software developer should use.

## Summary

NIST lists a minimum set: threat modeling; automated testing; static analysis; a hardcoded-secrets check; built-in language and platform protections; black box tests; code-based tests with at least 80% statement coverage; regression tests; fuzzing; a web scanner for web services; and the same checks on included components. It is a floor, not a best-practice guide. The report says each producer should build its own process and points to the SSDF for the full lifecycle. Part 3 adds background on flags, coverage, fuzzing, SAST limits, human review, test sources, top-bug lists, and software composition analysis. The report excludes formal proof methods and supply chain assurance from its scope.

## Key points

- The minimum standard has eleven techniques (abstract; section 2).
- Coverage floor: at least 80% statement coverage (2.7). Section 3.3 notes statement coverage is the weakest common criterion and very high coverage guarantees little.
- Threat modeling can flag small risky code (typically under 100 lines) for manual review.
- SAST cannot reliably find authentication, access control, or crypto-use problems, and gives false positives (3.6). Run more than one analyzer.
- Fuzzing: use coverage-guided fuzzers such as AFL++, Honggfuzz, libFuzzer, and sanitizers; fuzz before release (3.4).
- Check included components against vulnerability databases such as the NVD, and note that tools miss libraries not in their database (3.10).
- Scope excludes correct-by-construction and model-based methods, supply chain and compilation assurance, and specialized software such as cryptographic software.

## Practical takeaways

- Use the eleven items as a baseline checklist in your CI and release gates: SAST on every pull request, secret scanning, a coverage gate near 80% statements, a regression test for each fixed bug, a fuzzing job for parsers, a DAST job for web services, and SCA on dependencies.
- Add a "threat model updated" step to design review for new features.
- Write down your "must fix" bug classes from the CWE Top 25 and OWASP Top 10, and standardize on named tools.

## Entities

[[nist]], [[nist-ssdf]], [[cwe-top-25]], [[owasp-top-10]], [[mitre]]

## Concepts

[[secure-development-lifecycle]], [[static-analysis]], [[fuzzing]], [[threat-modeling]], [[memory-safety]], [[vulnerability-management]], [[secrets-management]], [[dependency-management]]

## Notable claims & data

- The 2021 report predates AI coding agents and SSDF v1.2 drafts; its list is a floor, not current best practice.
- The report treats formal proof as outside its scope but says that if you can prove a class of errors cannot occur, some testing may be unneeded (2.6).

## Connections

Context for proof-based sources: [[aws-code-level-model-checking-software-development-workflow]] (proofs as another CI check), [[link-continuous-formal-verification-amazon-s2n]]. Fuzzing and static analysis ideas also appear in many other wiki sources.
