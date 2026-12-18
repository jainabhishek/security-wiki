---
title: "Fuzzers vs. AI: Comparing Fuzzilli and BigSleep on JavaScript Engines"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Samuel Groß
date: 2026-10-27
source_url: https://projectzero.google/2026/10/fuzzing-v-AI.html
source_path: raw/project-zero-fuzzers-ai-comparing-fuzzilli-bigsleep-javascript-engines.md
source_id: S042
publisher: Google Project Zero
evidence: vendor-measured
edition: Study window 2026-04-01 to 2026-09-30; historic bugs 2023 to mid-2026
models: [gemini-3.6-flash]   # name as written in the post; the post gives no API model ID
as_of: 2026-10-27
status:
tags: [fuzzing, ai-vulnerability-discovery, big-sleep, fuzzilli, v8, project-zero]
---

# Fuzzers vs. AI: Comparing Fuzzilli and BigSleep on JavaScript Engines

> Project Zero measures a fuzzer against an LLM bug-finding agent on the same target (V8) and finds that each finds bugs the other misses.

## Summary

Samuel Groß compares Fuzzilli (a JavaScript engine fuzzer) with BigSleep (an LLM agent that reviews new commits and writes crashing testcases). Both run in production on V8 and report through ClusterFuzz. Between April and September 2026, BigSleep had 45 actionable vulnerabilities and Fuzzilli had 37. About 25% of them were found by both. In an experiment that asked BigSleep to find 112 old Fuzzilli bugs from the commits that introduced them, it found about 62% (about 70% with extra prompts). The post concludes that the two methods are complementary and that vendors should run both. The experiment used Gemini 3.6 flash, which the post calls outdated now. The results hold for V8 and for that model, not for other targets or later models.

## Key points

- Production counts (2026-04-01 to 2026-09-30): all bug reports Fuzzilli 316, BigSleep 441; `type:vulnerability` Fuzzilli 178, BigSleep 95; actionable vulnerabilities BigSleep 45, Fuzzilli 37.
- Production overlap: about 25% (20 of 81).
- Experiment: 112 historic Fuzzilli bugs, 25 attempts per bug, from the introducing commit. About 62% rediscovered, about 12% a different bug, about 26% nothing.
- Rediscovery rises to about 70% with two extra prompt setups (start from file or function; accept assertion failures), and some bug is found for about 84% of starting points.
- Bugs that are hard for Fuzzilli are also harder for the agent. Overlap is smaller for JIT compiler bugs.
- LLM strengths: logic-heavy bugs, "magic" values, new language features, odd harnesses and flags.
- Fuzzer strengths: non-local bugs with few pieces, bugs caused by compiler optimizations or dead-code handling, no prompt or starting-point bias, no distraction by shallow bugs.
- Cost per bug could not be compared.
- The authors saw no statistically significant memorization before 2026 for this model. They advise re-checking for other models.
- Recommendation: vendors should run both fuzzing and agentic analysis.

## Practical takeaways

- Keep your fuzzers running. Add an AI code-review agent that checks each new commit and must write a proof-of-concept that crashes a debug or sanitizer build. The post's setup gives a model for the "must prove it" rule, which cuts false reports.
- Run the agent on new commits daily, as BigSleep does, and send reports through the same triage as your fuzzer reports.
- When you fix a bug, ask the agent to look for variants of it. The post's first case study is a variant of an earlier fix.
- Give fuzzers and agents the build flags and harnesses they need. Many misses came from missing flags or features.
- Treat agent results as model-specific. Re-measure when you change the model.

## Entities

[[project-zero]], [[google]], [[big-sleep]], [[google-deepmind]]

## Concepts

[[fuzzing]], [[ai-vulnerability-discovery]], [[memory-safety]], [[static-analysis]], [[ai-security-benchmarks]]

## Notable claims & data

- "45 versus 37" counts only actionable `Type-Vuln` bugs. Raw `type:vulnerability` counts favor Fuzzilli (178 versus 95). The ranking depends on the filter.
- The post states that the comparison method tends to underestimate overlap, and that its experiment is biased against BigSleep (wrong or single commit).
- The post says "LLMs only very recently became capable of finding bugs in software like V8 at all". This is the authors' view.

## Connections

- [[google-finding-fixing-reducing-maintainer-burden-automated-patches]] covers the fix side of Google's find-and-fix work.
- [[google-secure-design-google-s-perspective-memory-safety]] says bug finding alone does not give assurance, and gives fuzzing figures that this post updates.
- [[microsoft-securing-future-july-2026-progress-report-microsoft]] reports an AI scanner at Microsoft that confirmed more than 90% of findings.
