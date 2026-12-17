---
title: Code-level model checking in the software development workflow at Amazon Web Services
type: source
created: 2026-12-16
updated: 2026-12-16
author: Nathan Chong, Byron Cook, Jonathan Eidelman, Konstantinos Kallas, Kareem Khazem, Felipe R. Monteiro, Daniel Schwartz-Narbonne, Serdar Tasiran, Michael Tautschnig, Mark R. Tuttle
date: 2020
source_url: https://cdn.amazon.science/4d/b0/504a2bbf4f3db18d98e37b8580df/code-level-model-checking-in-the-software-development-workflow-at-amazon-web-services.pdf
source_path: raw/aws-code-level-model-checking-software-development-workflow.md
source_id: S326
publisher: Software: Practice and Experience (Wiley), 2021; extended from ICSE-SEIP 2020
evidence: peer-reviewed
edition: Journal version (DOI 10.1002/spe.2949; accepted 2020-10-20)
tags: [cbmc, model-checking, aws, ci, memory-safety, c]
---

# Code-level model checking in the software development workflow at Amazon Web Services

> The journal version of AWS's CBMC work: how a small team proved memory safety of AWS C Common and ran the proofs in CI beside the tests.

## Summary

AWS describes four years of using the CBMC bounded model checker on C code. Four lessons: put specs in the source, write declarative unit-test-like proof harnesses, run proofs in the developer workflow, and send fixes instead of bug reports. With these, one full-time engineer and two interns specified 171 entry points over 9 modules of AWS C Common in 24 weeks and found 83 issues. All 24 pull requests were merged, with a median of 5 days to merge. A serverless CI system runs the proofs and shows a tick or cross for each on the pull request. Median harness time is 88 seconds. The paper lists real CI problems such as force pushes and GitHub rate limits.

## Key points

- 83 issues: 57 null-pointer dereferences, 11 functional, 10 integer overflow, 5 memory safety. Severity: 2 high, 31 medium, 50 low.
- The proofs cover memory safety of functions behind 98% of AWS Encryption SDK for C calls into the library. The other 2% use concurrency, which CBMC could not handle.
- CBMC flags used include `--bounds-check`, `--pointer-check`, `--signed-overflow-check`, `--unsigned-overflow-check`, and `--unwinding-assertions`.
- Developers added 89 contracts to their own code by August 2019.
- Open problem: who keeps proofs in sync after the verification team moves on.
- Loops are bounded and data structures have limited size, so proofs hold within those bounds.

## Practical takeaways

- Add CBMC proof harnesses for your C or C++ parsing and memory-handling code and run them in CI on pull requests.
- Put contracts (pre and post conditions) in the source as assertions so tests also run them.
- Send fixes with the finding. Add a queue between your CI and GitHub to avoid status-update rate limits (5,000 per hour in the paper). Check a commit still exists before alarming on a failed fetch after a force push.

## Entities

[[aws]], [[cbmc]]

## Concepts

[[formal-verification]], [[memory-safety]], [[static-analysis]], [[secure-code-review]], [[ci-cd-security]]

## Notable claims & data

- The manifest names ICSE-SEIP 2020; the PDF is the extended journal version (Software: Practice and Experience, 2021).
- CBMC version is not printed in the parts read.

## Connections

Product page for CBMC: [[cbmc-bounded-model-checking-software]]. Same AWS CI idea with SAW: [[link-continuous-formal-verification-amazon-s2n]]. AWS libcrypto proofs: [[aws-lc-verification-specs-proofs-aws-libcrypto]]. Rust: [[arxiv-kani-model-checker-rust]].
