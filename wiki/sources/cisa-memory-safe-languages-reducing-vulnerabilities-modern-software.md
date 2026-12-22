---
title: "Memory Safe Languages: Reducing Vulnerabilities in Modern Software Development"
type: source
created: 2026-12-21
updated: 2026-12-21
author: NSA and CISA
date: 2025-06-24
source_url: https://www.cisa.gov/resources-tools/resources/memory-safe-languages-reducing-vulnerabilities-modern-software-development
source_path: raw/cisa-memory-safe-languages-reducing-vulnerabilities-modern-software.md
source_id: S045
publisher: CISA (with NSA)
evidence: standard
edition: June 2025, Ver. 1.0 (U/OO/172709-25)
tags: [memory-safety, secure-by-design, government-guidance, rust]
---

# Memory Safe Languages: Reducing Vulnerabilities in Modern Software Development

> US government guidance on when and how to adopt memory safe languages (MSLs), with the limits of the move stated.

## Summary

NSA and CISA say MSLs offer the most comprehensive mitigation against memory safety bugs. They also say MSLs are not a panacea, and that starting adoption is not practical in all circumstances. The guide recommends MSLs for new code first, then targeted rewrites of high-risk parts. It names the hard parts: calls between languages, dependencies, legacy code, training, and young tools. The capture covers all 19 pages.

## Key points

- Example MSLs: Ada, C#, Delphi/Object Pascal, Go, Java, Python, Ruby, Rust, and Swift (p.2).
- Start with new code, because most memory vulnerabilities arise there (p.8). A complete rewrite is often impractical (p.9).
- High-risk parts to rewrite first: network-facing services, file parsers, codecs, and cryptographic operations (p.9).
- For code that stays: bounds checking, no unsafe functions, smart pointers, recommended compiler options, and static and dynamic analysis. These work less well than an MSL (p.7).
- Transpilers may bridge the move, but their output needs further review (p.15-16).

## Practical takeaways

- Use an MSL for each new project or component.
- List your network services, file parsers, codecs, and cryptographic code in C or C++. Rewrite those first.
- Split tightly coupled code into modules with defined APIs before you replace a part.
- Turn on bounds checking and compiler hardening for C and C++ that stays.
- Test the performance of the layer between languages.

## Entities

[[cisa]], [[nist-ssdf]], [[google]], [[microsoft]], [[darpa]], [[openssf]], [[project-zero]].

## Concepts

[[memory-safety]], [[secure-by-design]], [[secure-coding]], [[dependency-management]], [[sbom]].

## Notable claims & data

- Android: memory safety issues fell from 76% of vulnerabilities in 2019 to 24% in 2024 (p.6). The guide cites Google.
- Microsoft: nearly 70% of CVEs in 2016, about 50% in recent years (p.6).
- Cited shares: 66% of iOS 12 CVEs, 71% of macOS Mojave CVEs, 75% of CVEs used in in-the-wild exploits, and 67% of 58 zero-days in 2021 (p.2).
- All figures are other parties' data. The agencies measured nothing themselves.

## Connections

Follows [[cisa-case-memory-safe-roadmaps]], which defines the roadmap this guide asks for. [[google-rust-android-move-fast-fix-things]] gives later Android data. [[cisa-product-security-bad-practices]] sets the related bad practice.
