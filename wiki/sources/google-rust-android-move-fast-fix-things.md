---
title: "Rust in Android: move fast and fix things"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Jeff Vander Stoep
date: 2025-11-13
source_url: https://blog.google/security/rust-in-android-move-fast-fix-things/
source_path: raw/google-rust-android-move-fast-fix-things.md
source_id: S044
publisher: Google (Security Blog)
evidence: vendor-measured
edition: Android data for 2025 (as of November 2025)
status:
tags: [rust, android, memory-safety, dora, unsafe-rust, scudo]
---

# Rust in Android: move fast and fix things

> Google's 2025 data on Rust in Android: memory safety bugs fall below 20% of vulnerabilities, and Rust code is also faster to review and less often rolled back.

## Summary

Jeff Vander Stoep reports Android's 2025 data. Memory safety vulnerabilities fell below 20% of all Android vulnerabilities for the first time. Google estimates Rust code has more than 1000x lower memory safety vulnerability density than its C and C++ code. Using DORA metrics on similar-size changes, Rust changes have a 4x lower rollback rate and spend about 25% less time in code review. The post also describes Google's first near-miss memory safety bug in Rust (CVE-2025-48530), stopped by the Scudo allocator before release. The numbers are Google's own measurements on Android code, and the method is described, but the raw data is not published.

## Key points

- Memory safety vulnerabilities are below 20% of total Android vulnerabilities in 2025, for the first time.
- Density estimate: 0.2 vulnerabilities per million lines for Rust (about 5 million lines, one potential bug found before release) against about 1,000 per million lines historically for C and C++.
- Throughput: Rust changes need about 20% fewer revisions and spend about 25% less time in review.
- Stability: for medium and large changes, the rollback rate is about 4x lower than for C++.
- About 4% of Rust code is in `unsafe{}` blocks. Google says even treating unsafe Rust like C overestimates the risk.
- CVE-2025-48530: a linear buffer overflow in CrabbyAVIF, caught before release. Scudo guard pages made it non-exploitable and turned it into a crash.
- Google adds an unsafe-code module to its Comprehensive Rust training.
- Rust expansion: Linux 6.12 kernel support and a production driver, firmware (Rusted Firmware-A with Arm), Nearby Presence, MLS, and Chromium parsers for PNG, JSON, and web fonts.
- The post gives the 90-day patch window as a reason the 2025 data is close to final.

## Practical takeaways

- Write new code that handles untrusted input in Rust (or another memory-safe language). Do not rewrite stable code first.
- Track your own review time and rollback rate by language before and after you adopt Rust. Use DORA throughput and stability metrics.
- Keep a hardened allocator and sanitizers on for C and C++ code that remains. Make crashes loud, not silent.
- Require comments that state the safety condition for each `unsafe` block, and name a reviewer who knows unsafe Rust.
- Train developers on unsafe Rust before they write it.

## Entities

[[google]]

## Concepts

[[memory-safety]], [[secure-by-design]], [[secure-code-review]], [[rust-verification]]

## Notable claims & data

- The 1000x figure compares an estimate from one near-miss (0.2 per MLOC) with a historical C and C++ density (about 1,000 per MLOC). The Rust figure has a very small sample (one bug) and is a "conservative estimate" in Google's words.
- The author says the 2023 to 2024 review-time gain probably reflects growing Rust expertise, so the effect may partly fade or grow with team experience.
- Correlation caveat: the Android and Rust comparison is not a controlled experiment.

## Connections

- [[google-secure-design-google-s-perspective-memory-safety]] reports the earlier Android figure (1.5 million lines of Rust, no memory safety vulnerabilities) and the strategy behind it.
- [[cisa-product-security-bad-practices]] asks for memory safety roadmaps.
- [[mitre-2026-cwe-top-25-most-dangerous-software]] still lists five memory-safety weaknesses.
