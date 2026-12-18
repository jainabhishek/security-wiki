---
title: "Secure by Design: Google's Perspective on Memory Safety"
type: source
created: 2026-12-16
updated: 2026-12-18
author: Alex Rebert, Christoph Kern
date: 2024-03-04
source_url: https://research.google/pubs/secure-by-design-googles-perspective-on-memory-safety/
source_path: raw/google-secure-design-google-s-perspective-memory-safety.md
source_id: S046
publisher: Google Research (Google Security Engineering)
evidence: vendor-measured
edition: Google technical report, 4 March 2024
status:
tags: [google, memory-safety, rust, safe-coding, c++, android]
---

# Secure by Design: Google's Perspective on Memory Safety

> A 13-page Google technical report that explains why Google plans to move to memory-safe languages, with figures on how many severe bugs come from memory errors.

## Summary

Alex Rebert and Christoph Kern argue that high-assurance memory safety needs languages with rigorous memory safety guarantees. Google has hundreds of millions of lines of C++ and sees no realistic path to make C++ rigorously memory-safe, and a full rewrite looks impractical. The report therefore proposes memory-safe languages for new code and at-risk components, safer C++ for the rest, exploit mitigations, and bug finding. It reports that about 70% of severe vulnerabilities in large C and C++ code bases are memory safety bugs. It cites Android, Cloudflare, and Google's web XSS work as evidence that Safe Coding works. The numbers come from Google's own data and public Chrome, Android, Project Zero, and Microsoft figures.

## Key points

- Share of vulnerabilities from memory unsafety: Chrome 70% of high and critical; Android 70% of high and critical (falling); Google servers 16 to 29% (all server workloads, including Go and Java/Kotlin; the 70% figures are for Chrome, Android, and Microsoft CVEs, not Google servers); Project Zero 68% of in-the-wild zero days; Microsoft 70% of CVEs.
- Android 13 added 1.5 million lines of Rust with zero memory safety vulnerabilities (the report's figure).
- Before 2012, Gmail-type front ends had a few dozen XSS bugs per year. After refactoring to Safe Coding the rate fell to near zero. Google Photos web has had no reported XSS.
- Bug finding alone is not enough: the 2023 libwebp 0-day CVE-2023-4863 sat in code with 97.55% fuzzing coverage in the relevant file.
- Bug finding may outpace fixing. Google's `syzkaller` has found over 5,000 Linux kernel bugs, and hundreds are open at once.
- Temporal safety (use after free) has no cheap solution. Rust gives it at compile time. Other options cost runtime overhead. ARM MTE (16 tags) leaves a 6.25% chance that a dangling pointer is not detected.
- Rust is the only mature production language the report names with temporal safety without garbage collection or universal reference counting, for large classes of code.
- Exploit mitigations (sandboxing, CFI, pointer authentication) cost low single-digit percent runtime. Attackers bypass them regularly.
- Unsafe code should sit behind sound, expert-reviewed APIs. Transitive dependencies should be safe-only or expert-reviewed.
- Transition plan: safe languages for new code, interoperability tooling (Rust and C++), and a safer C++ subset as a stepping stone. The report says the transition may take decades.

## Practical takeaways

- Choose a memory-safe language (Rust, Go, Java, Kotlin, Swift) for new components that parse untrusted input, such as file formats, network protocols, and media code.
- Do not rewrite stable C or C++ code in one move. Replace the components that handle untrusted input first, one at a time.
- Compile C and C++ with sanitizers in CI. Use fuzzing in pull request checks (the report calls this "shifting left").
- Turn on compiler hardening flags and sandbox fragile parsing libraries.
- Treat each `unsafe` block as reviewed code: keep them few and require a named expert reviewer.
- List the transitive dependencies written in unsafe languages for each security-critical binary.

## Entities

[[google]], [[project-zero]], [[microsoft]]

## Concepts

[[memory-safety]], [[secure-by-design]], [[secure-coding]], [[fuzzing]], [[static-analysis]], [[agent-sandboxing]]

## Notable claims & data

- The "70%" figures are Google's summary of public reports and its own data. The Google-server range of 16 to 29% reflects uncertain automated severity rating.
- The report states that correlation between Android's fall in memory safety vulnerabilities and its use of Rust is not proof of cause.

## Connections

- [[google-rust-android-move-fast-fix-things]] gives the later Android Rust data.
- The CISA and NSA guide "Memory Safe Languages: Reducing Vulnerabilities in Modern Software Development" (S045, not captured) and [[cisa-product-security-bad-practices]] set government expectations on memory safety.
- [[google-secure-design-google]] is the companion whitepaper from the same authors' team.
- [[mitre-2026-cwe-top-25-most-dangerous-software]] still ranks five memory-safety weaknesses.
