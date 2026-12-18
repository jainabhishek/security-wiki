---
title: Secure by design
type: concept
created: 2026-12-16
updated: 2026-12-16
tags: [secure-by-design, safe-defaults, memory-safety, cisa, google]
---

# Secure by design

> Secure by design means the software maker builds the product so that whole classes of bugs cannot occur and the safe setting is the default, instead of asking each developer or customer to avoid the bug.

## Definition

CISA and its partner agencies define two terms. "Secure by design" means the maker takes ownership of customer security outcomes. "Secure by default" means the product resists common exploitation techniques out of the box, at no added charge ([[cisa-secure-design-shifting-balance-cybersecurity-risk-principles]]). CISA gives three principles: take ownership of customer security outcomes, embrace radical transparency and accountability, and lead from the top ([[cisa-secure-design-shifting-balance-cybersecurity-risk-principles]]).

Google uses the words "Safe Coding" and "Safe Deployment". Its idea is that the libraries, frameworks, and platforms enforce security properties, called invariants. Engineers do not have to remember rules ([[google-secure-design-google]]). Four example invariants are TLS for untrusted networks, an authorization policy for every API request, bound parameters for every SQL call, and valid pointers at every dereference ([[google-secure-design-google]]).

Meta describes the same idea for mobile code. It wraps risky OS functions in frameworks that are the easy choice for developers. Meta reports about 15 such frameworks built over 10 or more years (`vendor-claim`) ([[engineering-ai-transforming-adoption-secure-default-mobile-frameworks]]).

The CISA guide is voluntary and dates from 2023-10-25. It applies to AI software and models too ([[cisa-secure-design-shifting-balance-cybersecurity-risk-principles]]).

## Why it matters

Fixing bugs one at a time does not keep up. A small set of root causes produces a large set of vulnerabilities, so CISA says to fix the class ([[cisa-secure-design-shifting-balance-cybersecurity-risk-principles]]). CISA states that most exploited vulnerabilities come from classes of defect that tools can prevent at scale ([[cisa-secure-demand-guide-software-customers-can-drive]]).

Memory safety shows the size of the problem.

- Google reports that about 70% of severe vulnerabilities in large C and C++ code bases are memory safety bugs. It gives 70% for Chrome and Android high and critical bugs, 68% for Project Zero in-the-wild zero days, and 70% for Microsoft CVEs (`vendor-measured`, summarizing public reports) ([[google-secure-design-google-s-perspective-memory-safety]]).
- CISA and seven partner agencies cite the same range. In a Mozilla analysis, 32 of 34 critical or high bugs were memory safety bugs (`standard`) ([[cisa-case-memory-safe-roadmaps]]).
- Bug finding alone did not stop a flaw. The 2023 libwebp zero day (CVE-2023-4863) sat in code with 97.55% fuzzing coverage in the relevant file ([[google-secure-design-google-s-perspective-memory-safety]]).
- Google reports that memory safety vulnerabilities fell below 20% of all Android vulnerabilities in 2025. It estimates Rust code has more than 1000x lower memory safety vulnerability density than its C and C++ code (`vendor-measured`) ([[google-rust-android-move-fast-fix-things]]).
- Meta reports that WhatsApp replaced 160,000 lines of C++ with 90,000 lines of Rust in its media-check library, with tests counted only on the Rust side (`vendor-claim`) ([[engineering-rust-scale-added-layer-security-whatsapp]]).

Injection shows the same pattern. Google reports that it has "all but eliminated" XSS and SQL injection in web applications built on its premier internal frameworks (`vendor-claim`) ([[google-secure-design-google]]). Before 2012, Gmail-type front ends had a few dozen XSS bugs per year. After refactoring, the rate fell to near zero ([[google-secure-design-google-s-perspective-memory-safety]]).

## What to do

This checklist suits a software company of 20 to 200 people. It starts with the changes that remove the most bug classes.

1. **Pick the bug classes to remove first.** Start from the 2026 CWE Top 25. Cross-site scripting (CWE-79), OS command injection (CWE-78), and SQL injection (CWE-89) are ranks 1 to 3 ([[mitre-2026-cwe-top-25-most-dangerous-software]]). When a bug appears, search the whole codebase for the same class and fix the class with a shared sanitizer or a lint rule ([[cisa-secure-design-shifting-balance-cybersecurity-risk-principles]]).
2. **Ban string-built SQL and OS commands in CI.** Use parameterized queries or an ORM. For OS commands, keep input apart from the command and use restrictive allowlists. Fail the build on violations with CodeQL or Semgrep-style rules ([[cisa-product-security-bad-practices]], [[google-secure-design-google]]).
3. **Use a template framework that escapes output by default.** CISA names web template frameworks with auto-escaping under SSDF task PW.5.1 ([[cisa-secure-design-shifting-balance-cybersecurity-risk-principles]]).
4. **Write key rules as invariants and put the check in shared code.** Example: "every endpoint passes the authorization check". Put authentication and authorization in the framework with a declarative policy. Then you inspect the framework, not every handler ([[google-secure-design-google]]).
5. **Give each risky job one approved library.** Cover HTML output, SQL, file paths, and HTTP clients that call user-supplied URLs. Make the unsafe API hard to import ([[google-secure-design-google]]). Keep the safe API close to the old one, use only public and stable platform APIs, and cover the most users first ([[engineering-ai-transforming-adoption-secure-default-mobile-frameworks]]).
6. **Ship safe settings as the product default.** Allow no default passwords. Turn on MFA for privileged users. Offer single sign-on and audit logs at no extra charge. Replace long hardening guides with safe defaults and "loosening guides" ([[cisa-secure-design-shifting-balance-cybersecurity-risk-principles]]).
7. **Require phishing-resistant MFA for every employee.** CISA says a maker that does not do this cannot claim secure by design products ([[cisa-secure-design-shifting-balance-cybersecurity-risk-principles]]).
8. **Use a memory-safe language for new code that handles untrusted input.** Examples are file formats, network protocols, and media code. Do not rewrite stable C or C++ in one move. Replace components one at a time and run old and new in parallel ([[google-secure-design-google-s-perspective-memory-safety]], [[cisa-case-memory-safe-roadmaps]]).
9. **Write a memory safety roadmap if you ship C or C++.** CISA lists six elements: phases with dates, a date after which new code is memory-safe only, a training plan, a plan for C and C++ dependencies, public updates, and CWEs for all CVEs ([[cisa-case-memory-safe-roadmaps]]). List network-facing and cryptographic code first ([[cisa-product-security-bad-practices]]).
10. **Keep mitigations on the C and C++ code that stays.** Use sanitizers in CI, fuzzing in pull request checks, a hardened allocator, compiler hardening flags, and sandboxing for fragile parsers ([[google-secure-design-google-s-perspective-memory-safety]], [[google-rust-android-move-fast-fix-things]]).
11. **Review each `unsafe` block.** Keep them few. Require a comment that states the safety condition and a reviewer who knows unsafe Rust ([[google-rust-android-move-fast-fix-things]], [[cisa-case-memory-safe-roadmaps]]).
12. **Shrink the code an attacker can reach.** List your configuration options. Check which code runs before authentication in the default configuration. Anthropic reports that this method found 493 issues in 25 open source projects (`vendor-measured`, no outside check of the 493) ([[anthropic-claude-reduce-attack-surface-code]]).
13. **Move old call sites with automated codemods and human review.** Meta describes a loop that sends 10 to 20 lines around a call site to an LLM. Lint, compile, and format checks run with and without the change. Errors go back up to five times. A human reviews each patch ([[engineering-ai-transforming-adoption-secure-default-mobile-frameworks]]).
14. **Send production changes through automation and review.** Google calls this Zero Touch Prod. Keep an audited break-glass path ([[google-secure-design-google]]).
15. **Publish a vulnerability disclosure policy that promises no legal action for good-faith research.** Issue CVEs with a CWE for critical or high bugs (CVSS 7.0 or more). Patch a Known Exploited Vulnerability (KEV) in a component within 30 days of the component patch ([[cisa-product-security-bad-practices]]).
16. **Keep customer-visible logs for six months or more at no extra charge** if you run SaaS ([[cisa-product-security-bad-practices]], [[cisa-secure-demand-guide-software-customers-can-drive]]).
17. **Use the same questions on your vendors.** Ask for an SBOM, a disclosure policy URL, log retention, and SSO terms before you sign ([[cisa-secure-demand-guide-software-customers-can-drive]]).

## Evidence

- `standard`: the CISA guides set principles and a bad-practices list. They report no measured outcomes ([[cisa-secure-design-shifting-balance-cybersecurity-risk-principles]], [[cisa-product-security-bad-practices]]).
- `vendor-measured`: Google's memory safety shares and Android figures show their method. The Rust density figure rests on one near-miss bug, and Google calls it a "conservative estimate" ([[google-rust-android-move-fast-fix-things]]). Both Google reports say the Android and Rust link is correlation, not proof of cause ([[google-secure-design-google-s-perspective-memory-safety]], [[google-rust-android-move-fast-fix-things]]).
- `vendor-claim`: "all but eliminated" XSS and SQL injection at Google has no counts. Meta's framework counts, the WhatsApp line counts, and the Pixel 10 "first" claim have no outside check ([[google-secure-design-google]], [[engineering-rust-scale-added-layer-security-whatsapp]], [[google-bringing-rust-pixel-baseband]]).
- The Pixel baseband post gives code size (371 KB) and no vulnerability counts ([[google-bringing-rust-pixel-baseband]]).
- Google states that Safe Coding needs an upfront investment, from "modest" to "very significant" ([[google-secure-design-google]]).

## Tools and standards

- [[cisa]], [[google]], [[meta]], [[microsoft]], [[ncsc-uk]], [[enisa]], [[nist-ssdf]]
- [[cwe-top-25]] to choose bug classes. [[codeql]] to enforce rules. [[saif]] for the AI side.
- Source standards: [[cisa-secure-design-shifting-balance-cybersecurity-risk-principles]], [[cisa-product-security-bad-practices]], [[cisa-case-memory-safe-roadmaps]], [[gov-software-security-code-practice]] (principle 1.4 asks vendors to follow secure by design and secure by default).

## Related concepts

- [[memory-safety]], [[secure-coding]], [[static-analysis]], [[secure-development-lifecycle]]
- [[threat-modeling]], [[sbom]], [[vulnerability-management]], [[coordinated-vulnerability-disclosure]]
- [[ai-patching]], [[formal-verification]]

## Contradictions / open questions

- **Industry rates versus Google's claim.** Google says XSS and SQL injection are "all but eliminated" in its framework-based apps (2024-03-04, `vendor-claim`) ([[google-secure-design-google]]). The 2026 CWE Top 25 still ranks XSS first with 7,945 CVEs and SQL injection third ([[mitre-2026-cwe-top-25-most-dangerous-software]], 2026-12-15). The populations differ, so the two do not conflict. They show that the result depends on adopting the framework.
- **Memory safety shares.** The 2024 Google report gives 70% for Android high and critical bugs and 16% to 29% for Google servers ([[google-secure-design-google-s-perspective-memory-safety]]). The 2025-11-13 Android post gives under 20% ([[google-rust-android-move-fast-fix-things]]). The dates and scopes differ.
- **Review-time gain.** Google's 25% less review time for Rust changes may reflect growing team skill, and the effect may fade or grow ([[google-rust-android-move-fast-fix-things]]).
- **Roadmap deadline passed.** CISA asked for roadmaps by the end of 2025 ([[cisa-product-security-bad-practices]], 2025-01-17). The wiki has no source that reports who met it.
- **Date of the CISA guide.** The manifest says "updated guide, 2025". The source page supports only the 2023-10-25 revision ([[cisa-secure-design-shifting-balance-cybersecurity-risk-principles]]). Report as a source-page note, not a fact.
- **Stale ranks.** Google's papers cite older CWE "Stubborn Weaknesses" ranks. Do not compare them with the 2026 Top 25 ([[google-secure-design-google]]).
- **Old data.** The Zoncolan results (1,100 serious issues in 2018) are from 2019 and Meta's own ([[engineering-zoncolan-static-analysis-prevent-security-issues]]).
- **Gap.** The CISA and NSA memory-safe languages guide was not captured (download blocked). The wiki holds no source that tests secure-by-default frameworks outside the vendors that built them.

## Appears in

- [[anthropic-claude-reduce-attack-surface-code]]
- [[arxiv-built-cedar-verification-guided-approach]]
- [[blogs-evolving-windows-vulnerability-management-meet-speed-ai]]
- [[cisa-case-memory-safe-roadmaps]]
- [[cisa-product-security-bad-practices]]
- [[cisa-secure-demand-guide-software-customers-can-drive]]
- [[cisa-secure-design-shifting-balance-cybersecurity-risk-principles]]
- [[darpa-provers-pipelined-reasoning-verifiers-enabling-robust-systems]]
- [[deepmind-introducing-codemender-ai-agent-code-security]]
- [[engineering-ai-transforming-adoption-secure-default-mobile-frameworks]]
- [[engineering-exploring-ai-assisted-privacy-vulnerability-discovery]]
- [[engineering-patch-me-if-you-can-ai-codemods]]
- [[engineering-protecting-user-data-through-source-code-analysis]]
- [[engineering-rust-scale-added-layer-security-whatsapp]]
- [[engineering-zoncolan-static-analysis-prevent-security-issues]]
- [[enisa-cra-single-reporting-platform-launched]]
- [[enisa-s-view-cybersecurity-frontier-ai-era]]
- [[google-agentic-hacks-real-proofs-inside-google-s]]
- [[google-bringing-rust-pixel-baseband]]
- [[google-re-securing-ai-frontier]]
- [[google-rust-android-move-fast-fix-things]]
- [[google-secure-design-google]]
- [[google-secure-design-google-s-perspective-memory-safety]]
- [[gov-code-practice-cyber-security-ai]]
- [[gov-software-security-code-practice]]
- [[microsoft-evolving-microsoft-security-development-lifecycle-continuous]]
- [[microsoft-securing-future-july-2026-progress-report-microsoft]]
- [[mitre-2026-cwe-top-25-most-dangerous-software]]
- [[ncsc-guidelines-secure-ai-system-development]]
- [[ncsc-retaining-defensive-advantage-age-frontier-ai-cyber]]
- [[ncsc-s-vulnerability-disclosure-toolkit]]
- [[ncsc-vibe-check-ai-may-replace-saas]]
- [[nist-sp-800-204-security-strategies-microservices-based]]
- [[owasp-samm]]
- [[owasp-threat-modeling-cheat-sheet]]
