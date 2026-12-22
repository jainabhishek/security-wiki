---
title: Fuzzing
type: concept
created: 2026-12-16
updated: 2026-12-22
tags: [fuzzing, testing, oss-fuzz, sanitizers, differential-testing]
---

# Fuzzing

> Fuzzing runs a program on large numbers of generated inputs and watches for crashes, sanitizer reports, or failed assertions.

## Definition

A fuzzer feeds the target many inputs and records those that crash it or break a check. The sources describe four styles.

- **Coverage-guided fuzzing.** The fuzzer keeps inputs that reach new code. AFL and libFuzzer work this way. AWS's Cedar team uses `cargo-fuzz`, which builds on libFuzzer ([[arxiv-built-cedar-verification-guided-approach]]).
- **Grammar and generative fuzzing.** The fuzzer builds inputs from a grammar. Project Zero's Jackalope and Fuzzilli (a JavaScript engine fuzzer) are examples ([[project-zero-effectiveness-mutational-grammar-fuzzing]], [[project-zero-fuzzers-ai-comparing-fuzzilli-bigsleep-javascript-engines]]).
- **Differential fuzzing.** The fuzzer sends the same input to two implementations and compares the outputs. WhatsApp used it to check a Rust rewrite against the C++ original ([[engineering-rust-scale-added-layer-security-whatsapp]]).
- **Continuous fuzzing as a service.** OSS-Fuzz runs fuzzers for open-source projects and reports validated bugs. Google says its false positive rate is "near-zero" and gives no data ([[google-finding-fixing-reducing-maintainer-burden-automated-patches]]).

A fuzzer needs a harness (the function it calls) and usually a sanitizer build, so that a memory error becomes a visible crash. AI agents now work on both sides: they write harnesses, read new commits for bugs, and patch fuzzer crashes ([[arxiv-atlantis-ai-driven-threat-localization-analysis-triage]], [[deepmind-introducing-codemender-ai-agent-code-security]]).

## Why it matters

- **NIST names fuzzing as a minimum.** The NISTIR 8397 list of developer verification activities includes fuzzing next to static analysis and a coverage gate ([[nist-guidelines-minimum-standards-developer-verification-software]]).
- **Fuzzing finds what review misses, and the reverse.** In April to September 2026, Big Sleep (an LLM agent) had 45 actionable V8 vulnerabilities and Fuzzilli had 37. About 25% of the bugs overlapped in production (20 of 81), and about 60% in a controlled experiment. The authors conclude the methods are complementary ([[project-zero-fuzzers-ai-comparing-fuzzilli-bigsleep-javascript-engines]]).
- **Coverage does not equal safety.** Google's memory-safety report notes that the 2023 libwebp 0-day (CVE-2023-4863) sat in heavily fuzzed code, with 97.55% coverage of the relevant file ([[google-secure-design-google-s-perspective-memory-safety]]).
- **A fuzzer needs the right setup.** In 2024, Project Zero's Big Sleep found a stack buffer underflow in SQLite. AFL ran 150 CPU-hours on the same target and found nothing, because the OSS-Fuzz harness did not enable the affected extension ([[project-zero-naptime-big-sleep-large-language-models-catch]]).
- **Fuzzing is a baseline for AI tools.** In the DARPA AIxCC final, the authors' plain parallel-fuzzing baseline solved 34 of 63 vulnerabilities (54%). It solved 75% in C and 17% in Java ([[arxiv-sok-darpa-s-ai-cyber-challenge-competition]]).
- **Fuzzer output feeds benchmarks and patch tools.** CyberGym is built from OSS-Fuzz bugs ([[arxiv-cybergym-evaluating-ai-agents-real-world-cybersecurity]]). OSS-Fuzz now attaches AI-written patches to eligible reports for C and C++ memory-safety bugs ([[google-ai-patches]]).
- **Fuzzing is not enough for assurance.** CISA lists fuzzing among mitigations that reduce risk but do not remove memory-safety bugs ([[cisa-case-memory-safe-roadmaps]]).

## What to do

1. **Write a fuzz harness for every parser of untrusted input, and build it with sanitizers.** Google's report advises sanitizers in CI and fuzzing in pull-request checks ([[google-secure-design-google-s-perspective-memory-safety]]). Count a crash or sanitizer report as the only valid finding ([[anthropic-llm-discovered-0-days]]).
2. **Run the harness in CI on each pull request, and run longer jobs on a schedule.** Cedar's team runs 6 hours per target per day on 4 vCPUs and 8 GB, and saves a minimized corpus per release for CI ([[arxiv-built-cedar-verification-guided-approach]]).
3. **Enable every feature in the harness, and test release builds.** Big Sleep's SQLite bug hid because the harness left out an extension. Assertions in debug builds can also hide a bug that exists in release code ([[project-zero-naptime-big-sleep-large-language-models-catch]]).
4. **Restart long-running fuzzers on a timer.** Project Zero reports that restarting workers every T seconds, with a server that keeps the full corpus, found more unique crashes than two default runs on libxslt. Start near one hour and tune T. Run at least two sessions per setting ([[project-zero-effectiveness-mutational-grammar-fuzzing]]).
5. **Check the quality of generated inputs.** The Cedar authors found that 35.5% of generated conditions were boolean literals. A better generator cut that to 9.7% ([[arxiv-built-cedar-verification-guided-approach]]).
6. **Fuzz old against new when you rewrite code.** Run both versions on the same inputs and compare. WhatsApp did this for its C++ to Rust media parser ([[engineering-rust-scale-added-layer-security-whatsapp]]). Cedar runs the Rust code against a Lean model nightly, about 100 million tests in the 2023 post ([[aws-built-cedar-automated-reasoning-differential-testing]]).
7. **Keep your fuzzers when you add an AI reviewer.** Add an agent that reads each new commit and must write a crashing proof of concept. Send its reports through the same triage as fuzzer reports ([[project-zero-fuzzers-ai-comparing-fuzzilli-bigsleep-javascript-engines]]).
8. **Test the whole chain when you evaluate an AI bug finder.** Score it on bug found, a proof of concept that crashes a sanitizer build, and a patch that passes your tests ([[arxiv-cybergym-e2e-scalable-real-world-benchmark-ai]]).
9. **Validate every AI patch with more than the original crash.** Fuzz the patched build with the original harness for at least 10 minutes and run the existing tests. In Meta's study, about 60% of patches passed build plus crash-fixed, and only 5 to 11% passed the full check ([[engineering-introducing-autopatchbench-benchmark-ai-powered-security-f]]). Keep the crash reproducer as a regression test ([[google-ai-patches]]).
10. **Build the pipeline around the fuzzers.** The AIxCC paper finds that reproducible builds, sanitizers, crash deduplication, and resource limits decided results at least as much as model choice ([[arxiv-sok-darpa-s-ai-cyber-challenge-competition]]).
11. **Plan triage capacity before you scale up.** Anthropic reports 29,000 candidate vulnerabilities in six months, with only about 6,000 triaged by hand ([[anthropic-opt-vulnerability-finding-service-open-source-software]]). Ask each report for a reproducer ([[microsoft-3-lessons-frontier-ai-vulnerability-research]]).
12. **For a small, critical C library, try a fuzz harness as a proof target.** Anthropic turned fuzz tests into specifications that say the test never crashes for any input under 64 MB. See [[formal-verification]] before you use the word "verified" ([[anthropic-llms-making-formal-software-verification-feasible-much]]).
13. **If you maintain open-source C or C++ code, enroll in OSS-Fuzz.** Projects in OSS-Fuzz need no change to receive AI patches, and can opt out. Review each patch yourself ([[google-finding-fixing-reducing-maintainer-burden-automated-patches]]).

## Evidence

- `standard`: NISTIR 8397 lists fuzzing as a minimum activity. CISA's roadmap guide names fuzzing as a partial mitigation ([[nist-guidelines-minimum-standards-developer-verification-software]], [[cisa-case-memory-safe-roadmaps]]).
- `peer-reviewed`: the AIxCC SoK paper (USENIX Security 2026, written mostly by members of the winning team), the CyberGym paper (ICLR 2026), and the Cedar paper ([[arxiv-sok-darpa-s-ai-cyber-challenge-competition]], [[arxiv-cybergym-evaluating-ai-agents-real-world-cybersecurity]], [[arxiv-built-cedar-verification-guided-approach]]).
- `vendor-measured`: Project Zero's two 2026 posts show method and numbers. The libxslt test used two default runs and two fix runs on one target, so it is a small experiment ([[project-zero-effectiveness-mutational-grammar-fuzzing]]). Meta's AutoPatchBench states that its case study is not a rigorous model comparison ([[engineering-introducing-autopatchbench-benchmark-ai-powered-security-f]]).
- `vendor-claim`: OSS-Fuzz "near-zero" false positives, WhatsApp's line counts, and Axiom's and Harmonic's claims of bugs that fuzzing missed ([[google-finding-fixing-reducing-maintainer-burden-automated-patches]], [[engineering-rust-scale-added-layer-security-whatsapp]], [[axiom-formally-verifying-openssl-mathematical-proofs-internet-infrastr]], [[harmonic-aristotle-found-fixed-memory-safety-bugs-widely]]).
- `preprint`: CyberGym-E2E, PatchBench, and OSS-CRS ([[arxiv-cybergym-e2e-scalable-real-world-benchmark-ai]], [[arxiv-patchbench-evaluating-ai-agents-vulnerability-patching]], [[arxiv-oss-crs-liberating-aixcc-cyber-reasoning-systems]]).

## Tools and standards

- [[oss-fuzz]], [[big-sleep]], [[codemender]], [[project-zero]]
- [[cyberseceval]] (AutoPatchBench sits inside CyberSecEval 4)
- [[kani]], [[cbmc]], [[cedar]], [[lean]]
- [[google]], [[google-deepmind]], [[meta]], [[aws]], [[anthropic]]
- [[nist-ssdf]], [[cwe-top-25]]

## Related concepts

- [[static-analysis]] — runs without executing code. Fuzzing finds different bugs and adds a crashing input as proof.
- [[memory-safety]] — fuzzing with sanitizers is the main way to find memory errors in C and C++.
- [[ai-vulnerability-discovery]] — AI agents that read code, with or without fuzzers.
- [[ai-patching]] — patches for fuzzer crashes, and how they are validated.
- [[ai-security-benchmarks]] — CyberGym and SEC-bench use OSS-Fuzz data.
- [[formal-verification]] — proofs about code that fuzzers only sample.
- [[specification-gap]] — a spec taken from a fuzz target says only that the target does not crash.
- [[coordinated-vulnerability-disclosure]] — handling the reports that fuzzers and AI scanners produce.

## Contradictions / open questions

- **Does fuzzing keep its value next to AI review?** Project Zero reports the two methods overlap by about 25% in production and about 60% in an experiment, and are complementary (2026-10-27, [[project-zero-fuzzers-ai-comparing-fuzzilli-bigsleep-javascript-engines]]). The same post says the count depends on the filter: with all `type:vulnerability` bugs, Fuzzilli has 178 and BigSleep 95, which reverses the 45 to 37 order. The 2024 Big Sleep post says a fuzzer built for the target would likely do as well as the agent (2024-11-01, [[project-zero-naptime-big-sleep-large-language-models-catch]]).
- **Fuzzing in a logic-bug setting.** Anthropic reports that Claude Code in an agentic harness rediscovered 11 of 21 logic bugs with no hints. LLM-written fuzzing asserts and LLM-driven symbolic execution rediscovered none ([[anthropic-finding-logic-bugs-without-general-purpose-bug]], 2026-12-02). The benchmark is small and Anthropic ran it.
- **"Near-zero" false positives.** Google calls OSS-Fuzz's false positive rate near-zero. Project Zero reports that its Big Sleep agent, which must write a crashing proof of concept, had 45 actionable V8 bugs against 37 for Fuzzilli. The two claims fit together: the difference is the proof requirement. Neither source gives a false positive rate for the other tool ([[google-finding-fixing-reducing-maintainer-burden-automated-patches]], [[project-zero-fuzzers-ai-comparing-fuzzilli-bigsleep-javascript-engines]]).
- **Proofs from fuzz targets.** Anthropic reports 239 proved entry points across 123 OSS-Fuzz libraries, with stated assumptions such as single-threaded static binaries (2026-10-22, [[anthropic-llms-making-formal-software-verification-feasible-much]]). GenProof says specs derived from fuzz targets rule out crashes only and do not describe library behavior (2026-11-02, [[genproof-proofs-cheap-now-specs-next]]). GenProof does not say the proofs are wrong. It disputes their scope.
- **"Fuzzing missed it."** Axiom and Harmonic say their proof attempts found bugs that fuzzing missed. Neither names a CVE for the OpenSSL work, so nobody outside the vendors can check it yet ([[axiom-formally-verifying-openssl-mathematical-proofs-internet-infrastr]], [[harmonic-aristotle-found-fixed-memory-safety-bugs-widely]]).
- **Gap in the wiki.** No captured source is OSS-Fuzz's own documentation or the libFuzzer and AFL++ manuals. Claims about those tools come from the pages above.

## Appears in

- [[anthropic-claude-mythos-preview-s-cybersecurity-capabilities]]
- [[anthropic-finding-logic-bugs-without-general-purpose-bug]]
- [[anthropic-llm-discovered-0-days]]
- [[anthropic-llms-making-formal-software-verification-feasible-much]]
- [[anthropic-llms-secure-source-code]]
- [[anthropic-measuring-llms-ability-develop-exploits]]
- [[anthropic-opt-vulnerability-finding-service-open-source-software]]
- [[arxiv-atlantis-ai-driven-threat-localization-analysis-triage]]
- [[arxiv-built-cedar-verification-guided-approach]]
- [[arxiv-cybergym-e2e-scalable-real-world-benchmark-ai]]
- [[arxiv-cybergym-evaluating-ai-agents-real-world-cybersecurity]]
- [[arxiv-kani-model-checker-rust]]
- [[arxiv-oss-crs-liberating-aixcc-cyber-reasoning-systems]]
- [[arxiv-patchbench-evaluating-ai-agents-vulnerability-patching]]
- [[arxiv-sec-bench-automated-benchmarking-llm-agents-real]]
- [[arxiv-sok-darpa-s-ai-cyber-challenge-competition]]
- [[aws-built-cedar-automated-reasoning-differential-testing]]
- [[axiom-formally-verifying-openssl-mathematical-proofs-internet-infrastr]]
- [[chromium-chrome-security-2026-q3-update]]
- [[cisa-case-memory-safe-roadmaps]]
- [[deepmind-introducing-codemender-ai-agent-code-security]]
- [[deepmind-introducing-gemini-3-5-flash-cyber]]
- [[engineering-introducing-autopatchbench-benchmark-ai-powered-security-f]]
- [[engineering-rust-scale-added-layer-security-whatsapp]]
- [[engineering-zoncolan-static-analysis-prevent-security-issues]]
- [[genproof-proofs-cheap-now-specs-next]]
- [[github-cedar-spec-cedar-definitional-model-proofs-differential]]
- [[google-ai-patches]]
- [[google-finding-fixing-reducing-maintainer-burden-automated-patches]]
- [[google-re-securing-ai-frontier]]
- [[google-secure-design-google-s-perspective-memory-safety]]
- [[google-stronger-every-update-re-making-chrome-web]]
- [[harmonic-aristotle-found-fixed-memory-safety-bugs-widely]]
- [[lean-powers-secure-software-aws-cedar-s]]
- [[microsoft-3-lessons-frontier-ai-vulnerability-research]]
- [[microsoft-defense-ai-speed-microsoft-s-new-multi]]
- [[nist-guidelines-minimum-standards-developer-verification-software]]
- [[openai-patch-planet-daybreak-initiative-support-open-source]]
- [[project-zero-effectiveness-mutational-grammar-fuzzing]]
- [[project-zero-fuzzers-ai-comparing-fuzzilli-bigsleep-javascript-engines]]
- [[project-zero-naptime-big-sleep-large-language-models-catch]]
- [[scorecard-openssf-scorecard]]
