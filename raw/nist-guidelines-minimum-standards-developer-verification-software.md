# Guidelines on Minimum Standards for Developer Verification of Software (NISTIR 8397) — NIST (raw capture)

> Source: https://nvlpubs.nist.gov/nistpubs/ir/2021/NIST.IR.8397.pdf
> Publisher: NIST (Paul E. Black, Barbara Guttman, Vadim Okun), written with the NSA · Date: 2021-10
> Captured: 2026-12-16 via `tools/fetch_text.py` (PDF, 33 pages). Read: abstract, sections 1 to 4 in full. Skimmed: references, glossary. Condensed paraphrase.

## Purpose

- Response to Executive Order 14028 (12 May 2021), Sec. 4(r): guidelines recommending minimum standards for vendors' testing of their source code. NIST developed it with the NSA and input from a June 2021 workshop.
- It recommends minimum techniques, not best practice. It sets a lower bar and a base for later mandates. It tells software producers to build their own processes. It points to the SSDF for the wider lifecycle.
- Scope: executable software, including libraries and packages, for all developers, including open source. It excludes configuration files, hardware, and specialized domains (real-time, firmware, ML code, mobile, safety-critical, cryptographic software). It uses the term "verification" (ISO/IEC/IEEE 12207) for any technique applied to the software, including static analysis and review.
- Errata: in October 2021 NIST fixed grammar, corrected IAST text, and updated an example tool name.

## The recommended minimum (section 2)

Eleven techniques (abstract), grouped as in section 2:

1. Threat modeling (2.1): run it early and repeat it for new capabilities. It finds design-level issues and focuses tests. It may flag small, risky code (typically under 100 lines) for manual review ("does the software require authorization when it should?", "do interfaces validate input?").
2. Automated testing (2.2): rerun static analysis and tests on every commit; ensure static analysis reports no new weaknesses; check results accurately; reduce human effort.
3. Static (code-based) analysis (2.3): use a scanner for top bugs and the organization's coding standards. Use a race-capable scanner for multi-threaded code. Run it as soon as code is written.
4. Hardcoded secrets (2.4): use heuristic tools to find hardcoded passwords and private keys. Dynamic testing rarely finds them.
5. Language-provided checks (2.5): enable built-in compiler, language, hardware, and OS protections in development and in shipped software. Use memory-safe techniques where the language is not memory safe.
6. "Black box" test cases (2.6): from specs, negative tests, boundary analysis, input combinations, denial of service, and threat modeling.
7. Code-based test cases (2.7): include structural cases (for example 99, 100, 101 items around a 100-item switch). Reach at least 80% statement coverage.
8. Historical test cases (2.8): keep regression tests for earlier bugs. Production inputs can seed tests. A better option is a design choice that precludes the bug.
9. Fuzzing (2.9): run a fuzzer.
10. Web application scanning (2.10): if the software provides a web service, run a DAST or IAST tool.
11. Included components (2.11): give libraries, packages, and services the same assurance as your own code. Monitor them against known-vulnerability databases. Use SCA or origin analyzer tools. A CII Best Practices badge may count as partial self-certified evidence.
- Also: correct "must fix" bugs and improve the process to prevent similar bugs (SSDF RV.3).

## Supplemental material (section 3, informative)

- 3.1: `gcc` flags for buffer-overflow detection, bounds checking, ASLR, stack protector, control-flow integrity, format-string rejection; Visual Studio `/sdl`; Perl taint mode (`-T`); JavaScript `use strict`; hardware CFI such as Intel CET and ARM Pointer Authentication.
- 3.2: use memory-safe languages where practical; limit disabling safety checks.
- 3.3: statement coverage is the weakest widely used criterion; branch, data flow, and mutation testing are stronger. Low coverage shows inadequate testing; very high coverage guarantees little. Source built for coverage must match what ships.
- 3.4: fuzzing. Continuous fuzzing on changing code. Needs a harness. Mutation-based and generation-based approaches, coverage-guided fuzzers (AFL++, Honggfuzz, libFuzzer), and instrumentation such as AddressSanitizer or Valgrind. Pre-release fuzzing denies attackers the same tool.
- 3.5: DAST and IAST tools; penetration testing defined.
- 3.6: SAST scales but misses authentication, access-control, and crypto-use problems, and gives false positives. Standardize on tools, define "must fix" lists, run more than one analyzer, write custom rules.
- 3.7: human review properties: bounds checks, initialization, authorization, login-attempt limits, session locking, encryption in transit and at rest, standard APIs, secure default configuration, a small documented interface.
- 3.8: test case sources include threat modeling, negative tests, combinatorial testing, stress tests, and algorithmic attacks.
- 3.9: top-bug lists: CWE/SANS Top 25, CWE Weaknesses on the Cusp, OWASP Top 10.
- 3.10: SCA tools match libraries against vulnerability databases such as the NVD, and miss libraries not in the database. Some tools can block downloads of components with known problems.
- Section 4: beyond verification (good development practices, installation and operation, extra assurance technology); section 5 lists documents examined.
