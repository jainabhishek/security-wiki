# Memory Safe Languages: Reducing Vulnerabilities in Modern Software Development — NSA and CISA (raw capture)

> Source: https://www.cisa.gov/resources-tools/resources/memory-safe-languages-reducing-vulnerabilities-modern-software-development
> Pages read: https://www.govinfo.gov/content/pkg/GOVPUB-D-PURL-gpo248056/pdf/GOVPUB-D-PURL-gpo248056.pdf (the full 19-page guide, all pages read). This is the US Government Publishing Office copy, because media.defense.gov refuses automated requests.
> Publisher: NSA and CISA · Date: June 2025, Ver. 1.0 (U/OO/172709-25, PP-25-2574); CISA page dated 2025-06-24
> Captured: 2026-12-21 via `python3 -I tools/fetch_text.py` (PDF text; condensed paraphrase).

MSL = memory safe language.

## Executive summary and introduction (p.1-3)

- NSA and CISA aim for a balanced view: when MSLs fit, how to adopt them, and where non-MSLs stay necessary. Starting MSL adoption is not currently practical in all circumstances.
- Secure coding standards and analysis tools reduce risk in non-MSLs but cannot fully remove memory safety bugs.
- Incidents: Heartbleed affected over 800,000 of the most visited websites. BadAlloc affected over 195 million vehicles, plus embedded and industrial systems.
- Example MSLs: Ada, C#, Delphi/Object Pascal, Go, Java, Python, Ruby, Rust, Swift.
- Cited shares: 66% of iOS 12 CVEs and 71% of macOS Mojave CVEs came from memory safety issues (2019 study). 75% of CVEs used in in-the-wild exploits (Google Project Zero review). 67% of the 58 in-the-wild zero-days found in 2021.
- MSLs are not a panacea. The move is hard for large or mission-critical codebases.

## Memory bugs and language features (p.3-5)

- Bug types: buffer overflow, use-after-free, data races, uninitialized memory.
- Features: bounds checking (some languages use type safety), memory management (garbage collection in Go and Java; ownership and borrowing in Rust), data race prevention by default.

## Memory safety in practice (p.5-7)

- MSLs prevent bugs by design; fuzzing and exploit mitigations act after the code is written. The guide compares this with secure-by-design APIs for XSS and SQL injection.
- Microsoft CVEs, 2016-2023: nearly 70% memory safety in 2016, about 50% in recent years.
- Android: 76% of vulnerabilities were memory safety issues in 2019, and 24% by 2024. The team used Rust and Java for new code and did not attempt a full rewrite.
- Reliability: whole bug classes disappear unless a developer overrides the default settings; runtime checks give clearer errors.
- For code that stays in a non-MSL: enable bounds checking, avoid unsafe functions, use smart pointers, use recommended compiler options, run static and dynamic analysis. These are less effective than an MSL.

## Adoption (p.7-11)

- Start with new code or projects, because most memory vulnerabilities arise in new code.
- Use MSLs next to other practices such as the NIST SSDF. CISA urges manufacturers to publish a memory safety roadmap.
- Existing code: a complete rewrite is often impractical. Write new components in an MSL, split tightly coupled code into modules with defined APIs, and rewrite high-risk parts first: network-facing services, file parsers, codecs, cryptographic operations.
- Choosing a language: low-level access and efficiency, concurrency, ease of learning, integration with existing code, tools and community. Do not pick a language only because it is in vogue.
- Dependencies may not be memory safe. Use strict version control and dependency review.
- Calls between languages can cost performance. Design the interoperability layer and test it.
- Training: C and C++ developers may start with an MSL that has manual memory control; others may start with a garbage-collected MSL.

## Roles (p.11-14)

- Academia: security courses are often electives and rarely teach prevention by design.
- US Government programs: NSF Safe-OSE; DARPA TRACTOR (C to Rust), V-SPELLS (generated parsers), SafeDocs (2018).
- Industry: ask for MSL skills in job posts. Prossimo (ISRG) and OpenSSF promote MSLs.

## Open questions (p.14-16)

- Which MSL fits which need; how to order legacy work; constrained and embedded systems; safety for code that cannot move (for example Memory Tagging Extension and compiler controls); training and tool gaps; complacency about non-memory bugs; SBOM and supply chain tools for MSLs.
- Transpilers: a possible bridge. The output runs at once but needs further review. The guide keeps industry reports about them out of the body because they may be niche or change fast.
