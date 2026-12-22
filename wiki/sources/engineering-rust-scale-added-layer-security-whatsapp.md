---
title: "Rust at Scale: An Added Layer of Security for WhatsApp"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Daniel Sommermann, Baojun Wang
date: 2026-01-27
source_url: https://engineering.fb.com/2026/01/27/security/rust-at-scale-security-whatsapp/
source_path: raw/engineering-rust-scale-added-layer-security-whatsapp.md
source_id: S049
publisher: Engineering at Meta
evidence: vendor-claim
tags: [memory-safety, rust, case-study, meta, whatsapp]
---

# Rust at Scale: An Added Layer of Security for WhatsApp

> Meta reports that WhatsApp replaced its C++ media-check library with a Rust version and shipped it to billions of devices.

## Summary

[[meta]] describes how WhatsApp handles untrusted media files. After the 2015 Android "Stagefright" bug, WhatsApp built "wamedia", a C++ library that checks MP4 files so a vulnerable OS library on the receiving phone does not see malformed input. Because wamedia parses untrusted input on every download, Meta rewrote it in Rust. Meta built the Rust version next to the C++ version and used differential fuzzing plus integration and unit tests to check that both behave the same. Meta reports the result replaced 160,000 lines of C++ (excluding tests) with 90,000 lines of Rust (including tests). Rust now ships on Android, iOS, Mac, Web, and wearables.

## Key points

- The post is vendor-reported. Nobody outside Meta can check the size, speed, or memory figures.
- Stagefright (2015) showed that an app cannot patch a bug in OS media libraries. WhatsApp added file checks to protect users who had not updated.
- The Rust rewrite ran in parallel with the C++ code. Differential fuzzing compared the two.
- Two hurdles: the binary-size cost of the Rust standard library, and build-system support for every platform.
- "Kaleidoscope" is the name for the full set of checks: structure checks, risk indicators in PDFs (embedded files, scripts), spoofed extension or MIME type detection, and flags for executables.
- Meta says its three strategies for memory safety are: reduce attack surface by design, add assurance for remaining C and C++, and default to memory-safe languages for new code.
- Meta says most high-severity vulnerabilities it published came from memory safety bugs in C and C++.

## Practical takeaways

- Rewrite the code that parses untrusted files first. Run the old and new versions side by side and compare outputs, as Meta did, before you retire the old one.
- Use differential fuzzing between the old and new parser to check that behavior matches.
- Plan for build and binary-size work on every target platform before you commit to a rewrite.
- For C and C++ code that stays, keep CFI, hardened allocators, safer buffer APIs, security training, automated analysis on every change, and fix-time SLAs.
- Write a default rule: new code uses a memory-safe language unless there is a documented reason.

## Entities

[[meta]], [[google]] (only as the maker of Android, where Stagefright occurred).

## Concepts

[[memory-safety]], [[fuzzing]], [[secure-by-design]], [[static-analysis]], [[coordinated-vulnerability-disclosure]].

## Notable claims & data

- Meta reports 160,000 lines of C++ replaced by 90,000 lines of Rust (tests counted on the Rust side only).
- Meta claims this is the largest global rollout of a Rust library that it knows of, shipped monthly to billions of devices for WhatsApp, Messenger, and Instagram.
- Meta reports Rust performance and runtime memory use beat the C++ version. No numbers are given.
- WhatsApp reports CVEs for important issues even without evidence of exploitation.

## Connections

Extends [[cisa-case-memory-safe-roadmaps]], which urges vendors to pick pilot components and run old and new code in parallel. This post is one example of that approach.
