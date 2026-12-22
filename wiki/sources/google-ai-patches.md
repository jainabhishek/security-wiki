---
title: "AI patches (beta) — OSS-Fuzz"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Google OSS-Fuzz team
date: unknown
source_url: https://google.github.io/oss-fuzz/ai-patches-beta/
source_path: raw/google-ai-patches.md
source_id: S051
publisher: OSS-Fuzz (Google)
evidence: docs
edition: Beta (page undated; read 2026-12-16)
tags: [oss-fuzz, codemender, ai-patching, memory-safety]
---

# AI patches (beta) — OSS-Fuzz

> OSS-Fuzz documentation for AI-written patches from CodeMender that arrive with fuzzing bug reports for C and C++ projects.

## Summary

For certain bug classes, OSS-Fuzz sends a patch written by CodeMender, a Google DeepMind agent, together with the bug report. OSS-Fuzz gives CodeMender the crash details and source context. The agent makes several patch attempts and promotes the best one. OSS-Fuzz tests that the patch compiles and fixes the crash in an isolated environment. During the beta, Google engineers called patch shepherds review each patch by hand. Projects can opt out. The page states how the feature works. It reports no success rates.

## Key points

- Scope: the project is onboarded to OSS-Fuzz; its submission policy does not forbid AI submissions; the bug is a memory safety bug in C or C++; the vulnerability is reproducible.
- Quality steps: respect project AI policy, build and crash test in isolation, human review by patch shepherds (temporary).
- Opt out by prohibiting AI-generated submissions in the submission policy, or with the `disable_remediation` setting.
- Google recommends reviewing AI patches with the same rigor as any other submission.
- Stated reason: maintainers are overwhelmed by AI-generated submissions, so patches should need little review effort.

## Practical takeaways

- If you maintain an OSS-Fuzz project, decide whether to accept AI patches and set your submission policy to match.
- Treat each AI patch as untrusted: run your full test suite and read the diff before merging.
- Use the crash reproducer from the bug as a regression test along with the patch.
- For your own fuzzing, copy the pattern: reproduce the crash, build the patch, confirm the crash is gone, and then ask for human review.

## Entities

[[oss-fuzz]], [[codemender]], [[google-deepmind]], [[google]].

## Concepts

[[ai-patching]], [[fuzzing]], [[memory-safety]], [[coordinated-vulnerability-disclosure]].

## Notable claims & data

- The page is a feature description. It gives no figures on patch acceptance or correctness.
- The patch shepherd review is stated as temporary for the beta.

## Connections

Covers the memory-safety bug class that [[cisa-case-memory-safe-roadmaps]] and [[engineering-rust-scale-added-layer-security-whatsapp]] discuss.
