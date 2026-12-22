---
title: "From Finding to Fixing: Reducing maintainer burden with automated patches"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Alex Kilian, Dustin Ingram
date: 2026-07-29
source_url: https://blog.google/security/from-finding-to-fixing-reducing-maintainer-burden-with-automated-patches/
source_path: raw/google-finding-fixing-reducing-maintainer-burden-automated-patches.md
source_id: S043
publisher: Google (Security Blog)
evidence: vendor-claim
edition: OSS-Fuzz plus CodeMender beta, July 2026
status:
tags: [oss-fuzz, codemender, ai-patching, open-source, maintainers]
---

# From Finding to Fixing: Reducing maintainer burden with automated patches

> Google announces that OSS-Fuzz now attaches AI-written patches from CodeMender to memory safety bug reports in C and C++ projects.

## Summary

OSS-Fuzz finds validated bugs. The new pipeline passes each crash and its source context to CodeMender (Google DeepMind's code security agent). CodeMender looks for the root cause, writes a patch, and checks that the patch builds, fixes the crash, and keeps tests passing. The post says Google engineers review each patch during the beta, and that projects that restrict AI code are not sent patches. Patches are available for C and C++ projects with memory safety bugs. The post gives no numbers on patch acceptance or quality. Everything in it is a Google claim.

## Key points

- OSS-Fuzz started in 2016 and has reported "tens of thousands" of bugs (Google's wording).
- Google claims OSS-Fuzz gives a near-zero false positive rate, and that agentic scanners alone produce many false positives and cost too much to run continuously.
- Pipeline: OSS-Fuzz finding, then CodeMender root-cause analysis and patch, then validation, then a patch attached to the report.
- Validation: tests each fix in an isolation environment for compile, crash fix, and no regression.
- Guardrails: respects project AI-contribution policies; Google engineers review each patch during beta (temporary).
- Scope: C and C++ projects, memory safety vulnerabilities found by OSS-Fuzz.
- Opt-out: through the project's OSS-Fuzz configuration, at any time.
- The post admits that many AI-generated patches have net-negative value after triage and review.

## Practical takeaways

- If you maintain open source C or C++ code, enroll in OSS-Fuzz. Expect AI-written patches on reports, and check each one yourself: build, run the crash testcase, run the full tests.
- Write an AI-contribution policy in your repository (`CONTRIBUTING.md`) that says whether AI patches are welcome and what proof they need.
- For your own AI patch pipeline, copy the controls: fix only bugs with a reproducing testcase, test in isolation, and keep a human reviewer until you have measured quality.

## Entities

[[google]], [[google-deepmind]], [[oss-fuzz]], [[codemender]]

## Concepts

[[ai-patching]], [[fuzzing]], [[memory-safety]], [[coordinated-vulnerability-disclosure]], [[ai-vulnerability-discovery]]

## Notable claims & data

- "Near-zero false positive rate" for OSS-Fuzz is Google's claim, with no data in the post.
- No acceptance rate, time-to-fix, or count of patches is given. The Google-engineer review step means the patches shown to maintainers are not fully automatic.

## Connections

- [[project-zero-fuzzers-ai-comparing-fuzzilli-bigsleep-javascript-engines]] compares fuzzers with an AI bug finder, and supports running both.
- [[microsoft-securing-future-july-2026-progress-report-microsoft]] reports comparable AI scanning at Microsoft.
