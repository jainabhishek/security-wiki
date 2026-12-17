# The Case for Memory Safe Roadmaps — CISA, NSA, FBI and partners (raw capture)

> Source: https://www.cisa.gov/resources-tools/resources/case-memory-safe-roadmaps
> Pages read: https://www.cisa.gov/resources-tools/resources/case-memory-safe-roadmaps (landing page); https://www.cisa.gov/sites/default/files/2023-12/The-Case-for-Memory-Safe-Roadmaps-508c.pdf (the full 23-page guide, all pages read)
> Publisher: CISA with NSA, FBI, ASD's ACSC, Canadian Cyber Centre, NCSC-UK, NCSC-NZ, CERT NZ · Date: 2023-12-06 (publication: December 2023; TLP:CLEAR)
> Captured: 2026-12-16 via `python3 -I tools/fetch_text.py` (landing page and PDF; condensed paraphrase).

The landing page only lists the PDF (972.51 KB) and a Spanish translation. The substance is in the PDF.

## Executive summary (p.2)

- Memory safety vulnerabilities are the most prevalent type of disclosed software vulnerability. They cause vendors to release constant updates and customers to patch constantly.
- Memory safe programming languages (MSLs) can eliminate this class. The agencies say moving to MSLs would likely reduce spending on mitigation. Migration costs pay off in safer products.
- Part of the "Secure by Design" campaign. Agencies urge senior executives to prioritize MSLs, name senior staff to drive a published roadmap, and treat this as a business imperative.

## Introduction (p.4)

- Memory safety bugs (CWE-1399) concern how memory is accessed, written, allocated, or freed in unintended ways. Result can be data theft, data corruption, or arbitrary code execution.
- Figures cited:
  - About 70 percent of Microsoft CVEs are memory safety bugs (2006-2018 CVEs).
  - About 70 percent of Chromium vulnerabilities are memory safety bugs.
  - In a Mozilla analysis, 32 of 34 critical/high bugs were memory safety bugs.
  - Project Zero: 67 percent of 2021 zero-days were memory safety bugs.

## Mitigations (pp.4-8)

Despite years of effort these stay valuable for code that cannot yet move to MSLs.

### Mitigations to reduce prevalence

- Developer training: reduces bugs but cannot remove them; treat as a bridge to technical controls.
- Code coverage: industry encourages 80% and above; cover security-sensitive areas with positive and negative tests.
- Secure coding guidelines: keep language-specific guides updated as new issues appear.
- Fuzzing: non-deterministic, run after the mistake exists; no tool finds everything; keep strategies current.
- SAST/DAST: SAST reads source or binaries; DAST examines a running system or the unit test suite. SAST (less so DAST) produces many false positives. No tool catches all bugs.
- Safer language subsets: Apple's modified C toolchain in iBoot, Microsoft Checked C, Carbon, other C++ efforts. External analysis notes possible performance and memory cost.

### Mitigations to reduce impact

- Non-executable memory: bypassed by return-oriented programming (ROP).
- Control Flow Integrity (CFI): many bypasses found, some exploited in the wild.
- ASLR: bypasses are common because programs can be made to leak addresses.
- Other compiler mitigations (stack canaries, non-writable stacks): bypassed through data leaks and ROP.
- Sandboxing: isolate parts that handle untrusted data. Limits: complexity, practical limit on count (phones), sandbox escapes.
- Hardening memory allocators: makes exploits less reliable; does not remove the bug. Apple reports its kalloc_type makes most memory corruption exploits "inherently unreliable".

### Possible future mitigations: hardware

- CHERI (SRI International and University of Cambridge). UK Digital Security by Design program: GBP 70m government funding plus GBP 117m industry co-investment. Arm shipped its Morello prototype in January 2022. GBP 1.2m RISC-V demonstrator.
- Arm Memory Tagging Extension (MTE): detects use-after-free and out-of-bounds. Arm estimates 1-2 percent overhead. Intel announced memory tagging for future chips.
- FineIBT adds CFI on top of Intel CET.
- Hardware features are still needed in MSL systems, for example around Rust `unsafe` code.

## The case for MSLs (pp.9-10)

- Mitigations have not removed the class. MSLs are the most promising mitigation, because the language is not susceptible to memory safety bugs.
- Benefits listed: more reliability; fewer interruptions for developers (memory bugs are hard to diagnose and pull in senior staff); fewer emergency releases for build, QA, support teams; fewer emergencies and breaches for customers.
- MSLs reduce attack surface and raise attacker cost. They will not stop cybercrime alone.

## Planning the transition (pp.10-14)

Three factors: prioritization, use-case-appropriate MSL, staff capability. Follow NIST RMF and SSDF, because MSLs are not free from other critical vulnerabilities.

Prioritization options:
- Start with new and smaller projects.
- Replace self-contained memory-unsafe components; run old and new in parallel and compare outputs until they match.
- Prioritize security-critical code: user-generated content parsing, secret keys, network connections, authentication and authorization, firmware, crypto components and roots of trust.
- Use instrumentation (example: GWP-ASan in Android finds heap errors that fuzzing misses).
- Evaluate performance and complexity; rewrite when requirements change anyway.
- Find CPU-bound modules; garbage-collected MSLs can add latency variation.
- Ramp up parallel systems: send a small share of work to the new code and increase in steps.
- Wrap applications: write an MSL intermediary for all public interfaces; it must keep inputs within bounds of the child application.

Staff: plan learning time and integration time, build internal champions and communities, hire multi-language developers and use buddy/mentor and boot camp onboarding, build a staffing pipeline with schools.

Implementation challenges:
- Shifting security left: more up-front work in some MSLs.
- Performance: garbage collection adds latency and overhead; the agencies call the impact negligible on modern hardware, but it can matter on constrained devices.
- Existing memory-unsafe libraries: expect a hybrid model for the foreseeable future. Guarantees are qualified across language boundaries (marshalling, error handling, concurrency, debugging, versioning).
- Memory protection exceptions: Rust `unsafe` can defeat guarantees; do not use it to avoid memory safety work.
- Education gap; OT, low-power, and IoT systems need proof of performance, reliability, and real-time guarantees.

## Memory safe roadmaps (pp.14-16)

The agencies strongly encourage vendors to write and publish roadmaps. The CEO or another business executive should sign it. Required elements:
1. Defined phases with dates and outcomes (evaluate MSLs; pilot; threat model to find the most dangerous memory-unsafe code; refactor).
2. A date after which new code is written only in an MSL.
3. Internal developer training and integration plan (language, debugging, tooling, builds, quality control).
4. External dependency plan for C and C++ libraries, including open source.
5. Transparency plan: regular updates (for example quarterly or semi-annual) and public analysis of wins and challenges.
6. CVE support plan: publicly commit to supplying CWEs for 100 percent of CVEs in a timely manner.

Teams that use a maturity model should fold memory safety into it.

## Conclusion (pp.16-17)

- Two-thirds of reported vulnerabilities in memory-unsafe languages still relate to memory issues.
- Standardize on MSLs and migrate security-critical components in existing code.
- Roadmaps signal three Secure by Design principles: take ownership of customer security outcomes, radical transparency, lead from the top.

## Appendix (p.19)

Overview of MSLs: C#, Go, Java, Python, and others (Rust, Swift, and more in the full list), each with a short description. Resources list (p.18) includes the NSA "Software Memory Safety" Cybersecurity Information Sheet (November 2022).
