---
title: Memory safety
type: concept
created: 2026-12-16
updated: 2026-12-21
tags: [memory-safety, rust, c-cpp, secure-by-design, unsafe-code]
---

# Memory safety

> Memory safety means that a program cannot read or write memory it does not own. Memory-safe languages enforce this in the compiler or runtime, which removes whole classes of bugs.

## Definition

Memory errors include out-of-bounds reads and writes, use after free, and double free. C and C++ leave the programmer to prevent them. A memory-safe language blocks them in safe code. CISA says such languages are not susceptible to memory-safety bugs ([[cisa-case-memory-safe-roadmaps]]). Google names Rust, Go, Java, Kotlin, and Swift as choices for new components ([[google-secure-design-google-s-perspective-memory-safety]]).

Google splits the problem in two. Spatial safety (bounds checks) is cheap. Temporal safety (lifetimes) has no cheap option. You prove it at compile time, as the Rust borrow checker does, or you pay a runtime cost ([[google-secure-design-google-s-perspective-memory-safety]]).

Rust has an escape hatch, `unsafe`. Code in `unsafe` blocks is not checked by the compiler. Google's rule is "safe by default, unsafe by exception" ([[google-secure-design-google-s-perspective-memory-safety]]).

## Why it matters

- **Memory errors stay in the CWE Top 25.** The 2026 list keeps five memory-safety weaknesses: CWE-416 (rank 9), CWE-787 (rank 12), CWE-125 (rank 20), CWE-122, and CWE-121 ([[mitre-2026-cwe-top-25-most-dangerous-software]]).
- **They are a large share of severe bugs.** Google reports that about 70% of severe vulnerabilities in large C and C++ code bases are memory-safety bugs. It reports 70% for Chrome and Android high and critical bugs, and 16 to 29% for Google servers ([[google-secure-design-google-s-perspective-memory-safety]]). CISA and partner agencies say about two-thirds of reported vulnerabilities in memory-unsafe languages still relate to memory issues ([[cisa-case-memory-safe-roadmaps]]).
- **Mitigations reduce risk but do not end the class.** CISA lists training, fuzzing, SAST, DAST, ASLR, CFI, sandboxing, and hardened allocators. It calls memory-safe languages the most promising fix ([[cisa-case-memory-safe-roadmaps]]).
- **Heavy testing does not remove them.** The 2023 libwebp 0-day (CVE-2023-4863) sat in heavily fuzzed code ([[google-secure-design-google-s-perspective-memory-safety]]).
- **Android reports a drop that tracks its Rust use.** In 2025, memory-safety bugs fell below 20% of Android vulnerabilities for the first time. Google estimates more than 1000x lower memory-safety bug density in Rust than in its C and C++ code. It also reports a 4x lower rollback rate and about 25% less review time for Rust changes ([[google-rust-android-move-fast-fix-things]]).
- **AI finds these bugs fast.** Anthropic reports that a frontier model found and validated more than 500 high-severity open-source bugs. It focused on memory corruption because a crash or sanitizer report proves it ([[anthropic-llm-discovered-0-days]]). In a Firefox test, Claude scanned nearly 6,000 C++ files, and Mozilla rated 14 of 22 vulnerabilities high severity ([[anthropic-partnering-mozilla-firefox-security]]). A buffer overflow in the EDK II PXE driver dated from April 2008 and was fixed on 2026-10-15 ([[anthropic-finding-fixing-18-year-old-vulnerability-server]]). The more bugs sit in your C and C++ code, the faster outsiders can find them.
- **Regulators now ask for a plan.** CISA's bad-practices list names starting a new product line in a memory-unsafe language, when a memory-safe language is available, as a bad practice. It asks for a published roadmap by the end of 2025 ([[cisa-product-security-bad-practices]]).

## What to do

1. **Write a memory-safety roadmap.** List your C and C++ components, including open-source dependencies. Pick one small parsing or network component as a pilot. Set a date after which new code uses a memory-safe language. CISA says the roadmap should prioritize network-facing code and sensitive functions such as cryptography ([[cisa-case-memory-safe-roadmaps]], [[cisa-product-security-bad-practices]]).
2. **Make a memory-safe language the default for new components.** Allow an exception only with a written reason ([[engineering-rust-scale-added-layer-security-whatsapp]], [[cisa-product-security-bad-practices]]).
3. **Replace the code that handles untrusted input first.** This means file formats, network protocols, and media code. Do not rewrite stable C or C++ in one move ([[google-secure-design-google-s-perspective-memory-safety]]). WhatsApp rewrote its media-file checker in Rust, and Google replaced the DNS response parser in Pixel 10 modem firmware ([[engineering-rust-scale-added-layer-security-whatsapp]], [[google-bringing-rust-pixel-baseband]]). NSA and CISA name network-facing services, file parsers, codecs, and cryptographic operations as high-risk parts ([[cisa-memory-safe-languages-reducing-vulnerabilities-modern-software]], p.9).
4. **Run old and new code side by side.** Compare outputs, and fuzz old against new, before you retire the old code ([[engineering-rust-scale-added-layer-security-whatsapp]], [[cisa-case-memory-safe-roadmaps]]).
5. **Keep the C function signature at the boundary.** In the Pixel work, callers did not change, and the Rust side checked its inputs and returned an integer error code. Put a safety comment on each `unsafe` block ([[google-bringing-rust-pixel-baseband]]).
6. **Harden the C and C++ that stays.** Build with sanitizers in CI, fuzz in pull-request checks, turn on compiler hardening flags, and sandbox fragile parsing libraries ([[google-secure-design-google-s-perspective-memory-safety]]). Keep a hardened allocator on. Android's Scudo turned a Rust near-miss into a non-exploitable crash ([[google-rust-android-move-fast-fix-things]]). Consider clang `-fbounds-safety`, which an AI agent can add at scale ([[deepmind-introducing-codemender-ai-agent-code-security]]).
7. **Control `unsafe` Rust.** Count your `unsafe` blocks and require a `// SAFETY:` comment on each. Name a reviewer who knows unsafe Rust ([[arxiv-lessons-learned-so-far-community-effort-verify]], [[google-rust-android-move-fast-fix-things]]).
8. **Check `unsafe` code with tools in CI.** Run Kani on functions that contain `unsafe` or parse untrusted input. Run Miri next to it, because Kani does not check aliasing rules or data races. Pin the Kani version, and treat "out of resources" as "not proved" ([[arxiv-verifying-rust-standard-library]], [[kani-rust-verifier]]).
9. **Run a frontier model over your C and C++ with a sanitizer build.** Count only bugs that crash or trip a sanitizer. Ask the model to find incomplete fixes by checking other callers of each past fixed function ([[anthropic-llm-discovered-0-days]]).
10. **Shrink reachable code.** List the options on by default and the code that runs before authentication. Move optional features behind an opt-in. Anthropic reports 493 issues across 25 projects with this method, and OpenSSH 10.6 shipped fixes for one case ([[anthropic-claude-reduce-attack-surface-code]]).
11. **Measure the move.** Track review time and rollback rate by language before and after you adopt Rust ([[google-rust-android-move-fast-fix-things]]).
12. **Plan for build and size work on every target platform before you commit to a rewrite** ([[engineering-rust-scale-added-layer-security-whatsapp]]).
13. **For safe Rust where you need proofs of functional correctness, see [[rust-verification]].** Proofs cost several times the code size. In Verus case studies, proof code was 3.9 to 13.3 times the implementation ([[acm-verus-practical-foundation-systems-verification]]).

## Evidence

- `standard`: CISA, NSA, FBI, and partner agencies' roadmap guide (December 2023), and CISA's bad-practices list (version 2.0, January 2025) ([[cisa-case-memory-safe-roadmaps]], [[cisa-product-security-bad-practices]]). The CWE Top 25 2026 is MITRE's ranking ([[mitre-2026-cwe-top-25-most-dangerous-software]]).
- `vendor-measured`: Google's 2024 report and its 2025 Android post show data and method. The 1000x figure rests on one near-miss bug (0.2 per million lines for Rust against about 1,000 for C and C++). Google calls it conservative. The 2024 report says the link between Android's decline and Rust is a correlation and not proof of cause ([[google-rust-android-move-fast-fix-things]], [[google-secure-design-google-s-perspective-memory-safety]]).
- `vendor-claim`: WhatsApp's figure of 160,000 lines of C++ replaced by 90,000 lines of Rust (tests counted on the Rust side only). Google's Pixel 10 claim of the first memory-safe modem code. Anthropic's counts of AI-found bugs ([[engineering-rust-scale-added-layer-security-whatsapp]], [[google-bringing-rust-pixel-baseband]], [[anthropic-llm-discovered-0-days]]).
- `peer-reviewed`: the Rust standard-library verification paper and the Verus SOSP 2024 paper. The first reports its own scope limits: Kani does not detect aliasing violations or data races ([[arxiv-verifying-rust-standard-library]], [[acm-verus-practical-foundation-systems-verification]]).
- `preprint`: the community-effort paper on Rust standard-library verification, work in progress as of October 2025 ([[arxiv-lessons-learned-so-far-community-effort-verify]]).

## Tools and standards

- Languages and tools: Rust, [[kani]], [[verus]], [[aeneas]], [[cbmc]], [[frama-c]]
- Organizations: [[cisa]], [[google]], [[meta]], [[aws]], [[anthropic]]
- Standards and lists: [[cwe-top-25]], [[secure-by-design]] guidance from CISA, [[nist-ssdf]]
- Related programs: [[project-glasswing]]

## Related concepts

- [[secure-by-design]] — CISA treats memory safety as a Secure by Design item ([[cisa-secure-design-shifting-balance-cybersecurity-risk-principles]]).
- [[fuzzing]] and [[static-analysis]] — the checks that remain for code that cannot move.
- [[rust-verification]] — proving `unsafe` Rust and Rust libraries.
- [[formal-verification]] — what a proof of memory safety covers.
- [[ai-vulnerability-discovery]] — AI scanners aimed at memory bugs.
- [[vulnerability-management]] — patch speed matters while old C and C++ remains.
- [[secure-coding]] — other weakness classes that remain in memory-safe code.

## Contradictions / open questions

- **How much to rewrite.** CISA and partner agencies urge a roadmap toward memory-safe languages (2023-12-06, [[cisa-case-memory-safe-roadmaps]]). Google says it has hundreds of millions of lines of C++, sees no realistic path to make C++ rigorously memory-safe, and calls a full rewrite impractical (2024-03-04, [[google-secure-design-google-s-perspective-memory-safety]]). Chrome's 2026 plan keeps hardening C++ (MiraclePtr, spanification) and adds Rust for bug-dense code such as parsers and image codecs ([[google-stronger-every-update-re-making-chrome-web]], 2026-07-30). The sources differ in emphasis. They do not agree on a split.
- **Size of the Rust effect.** Google's 2025 post says more than 1000x lower density, from one near-miss bug. Its 2024 report says correlation is not proof. The author of the 2025 post says the review-time gain probably reflects growing Rust expertise ([[google-rust-android-move-fast-fix-things]]).
- **Rust standard-library bug counts.** AWS's 2024-11-20 post counts 57 soundness issues and 20 CVEs in three years ([[aws-verify-safety-rust-standard-library]]). The 2026 paper counts over 74 soundness bugs and 18 CVEs as of March 2026 ([[arxiv-verifying-rust-standard-library]]). The periods differ. The raw capture of the paper confirms the 74 and 18.
- **Kani harness counts.** The standard-library paper says Autoharness produced 16,748 harnesses, of which 11,970 verified and 4,778 failed. The Kani ASE '26 paper says the campaign "verifies 16,748 harnesses" ([[arxiv-verifying-rust-standard-library]], [[arxiv-kani-model-checker-rust]]). Use the first paper's split.
- **Memory safety is not all.** Android's share of memory bugs is below 20%, so most Android bugs lie elsewhere ([[google-rust-android-move-fast-fix-things]]). Anthropic's Frontier Red Team argues that logic bugs need other methods ([[anthropic-finding-logic-bugs-without-general-purpose-bug]]).
- **When to start.** CISA's bad-practices list says not to start a new product line in a memory-unsafe language when a safe one exists ([[cisa-product-security-bad-practices]]). The NSA and CISA guide of June 2025 says starting adoption is not currently practical in all circumstances ([[cisa-memory-safe-languages-reducing-vulnerabilities-modern-software]]). The first text covers new product lines, and the second covers adoption in general.

## Appears in

- [[acm-verus-practical-foundation-systems-verification]]
- [[aeneas-charon]]
- [[anthropic-claude-mythos-preview-s-cybersecurity-capabilities]]
- [[anthropic-claude-reduce-attack-surface-code]]
- [[anthropic-discovering-exploiting-vulnerabilities-critical-real-world-s]]
- [[anthropic-expanding-project-glasswing]]
- [[anthropic-finding-fixing-18-year-old-vulnerability-server]]
- [[anthropic-finding-logic-bugs-without-general-purpose-bug]]
- [[anthropic-glm-5-3-spread-advanced-cyber-capabilities]]
- [[anthropic-llm-discovered-0-days]]
- [[anthropic-llms-making-formal-software-verification-feasible-much]]
- [[anthropic-measuring-llms-ability-develop-exploits]]
- [[anthropic-measuring-llms-impact-n-day-exploits]]
- [[anthropic-partnering-mozilla-firefox-security]]
- [[anthropic-project-glasswing-initial-update]]
- [[arxiv-aeneas-rust-verification-functional-translation]]
- [[arxiv-agent-driven-verification-memory-safety-liblzma-decoder]]
- [[arxiv-atlantis-ai-driven-threat-localization-analysis-triage]]
- [[arxiv-charon-analysis-framework-rust]]
- [[arxiv-cybergym-e2e-scalable-real-world-benchmark-ai]]
- [[arxiv-cybergym-evaluating-ai-agents-real-world-cybersecurity]]
- [[arxiv-extending-concurrent-separation-logic-hardware-level-verify]]
- [[arxiv-kani-model-checker-rust]]
- [[arxiv-lessons-learned-so-far-community-effort-verify]]
- [[arxiv-patchbench-evaluating-ai-agents-vulnerability-patching]]
- [[arxiv-scaling-verification-cryptographic-software-aeneas-rust-lean]]
- [[arxiv-sec-bench-automated-benchmarking-llm-agents-real]]
- [[arxiv-small-harnesses-default-checks-limited-coverage-bounded]]
- [[arxiv-verifying-rust-standard-library]]
- [[aws-code-level-model-checking-software-development-workflow]]
- [[aws-verify-safety-rust-standard-library]]
- [[cbmc-bounded-model-checking-software]]
- [[chromium-chrome-security-2026-q3-update]]
- [[cisa-case-memory-safe-roadmaps]]
- [[cisa-memory-safe-languages-reducing-vulnerabilities-modern-software]]
- [[cisa-product-security-bad-practices]]
- [[cisa-secure-demand-guide-software-customers-can-drive]]
- [[cisa-secure-design-shifting-balance-cybersecurity-risk-principles]]
- [[cs-verifying-dynamic-trait-objects-rust]]
- [[deepmind-introducing-codemender-ai-agent-code-security]]
- [[engineering-introducing-autopatchbench-benchmark-ai-powered-security-f]]
- [[engineering-rust-scale-added-layer-security-whatsapp]]
- [[frama-c-documentation]]
- [[genproof-proofs-cheap-now-specs-next]]
- [[google-ai-patches]]
- [[google-bringing-rust-pixel-baseband]]
- [[google-finding-fixing-reducing-maintainer-burden-automated-patches]]
- [[google-rust-android-move-fast-fix-things]]
- [[google-secure-design-google-s-perspective-memory-safety]]
- [[google-secure-design-google]]
- [[google-stronger-every-update-re-making-chrome-web]]
- [[harmonic-aristotle-expands-formal-verification-software-hardware-start]]
- [[harmonic-aristotle-expands-rust]]
- [[harmonic-aristotle-found-fixed-memory-safety-bugs-widely]]
- [[kani-rust-verifier]]
- [[kani-verify-rust-std-lib-repo]]
- [[math-inc-abstraction-considered-helpful]]
- [[math-inc-brings-ai-driven-formal-verification]]
- [[meta-facebookresearch-proofcert]]
- [[microsoft-defense-ai-speed-microsoft-s-new-multi]]
- [[microsoft-evolving-microsoft-security-development-lifecycle-continuous]]
- [[mitre-2026-cwe-top-25-key-insights]]
- [[mitre-2026-cwe-top-25-most-dangerous-software]]
- [[ncsc-vibe-check-ai-may-replace-saas]]
- [[nist-guidelines-minimum-standards-developer-verification-software]]
- [[openai-thousand-fewer-paths-root]]
- [[openssf-concise-guide-developing-more-secure-software]]
- [[openssf-finding-fixing-software-vulnerabilities-ai-guide-developers]]
- [[owasp-secure-code-review-cheat-sheet]]
- [[project-everest]]
- [[project-zero-effectiveness-mutational-grammar-fuzzing]]
- [[project-zero-fuzzers-ai-comparing-fuzzilli-bigsleep-javascript-engines]]
- [[project-zero-naptime-big-sleep-large-language-models-catch]]
- [[sel4-microkernel-whitepaper]]
- [[sel4-proofs]]
