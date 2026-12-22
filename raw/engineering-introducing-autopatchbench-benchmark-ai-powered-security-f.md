# Introducing AutoPatchBench: A Benchmark for AI-Powered Security Fixes — Engineering at Meta (raw capture)

> Source: https://engineering.fb.com/2025/04/29/ai-research/autopatchbench-benchmark-ai-powered-security-fixes/
> Publisher: Engineering at Meta (TJ Byun, Cornelius Aschermann, Kai Yuan Thng, Wu Zhou, Yupeng Yang, Lauren Deason, Joshua Saxe) · Date: 2025-04-29
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200; whole page read). Condensed paraphrase.

## Introduction (no heading)

- Meta releases AutoPatchBench, a benchmark for AI repair of vulnerabilities found by fuzzing. It is part of CyberSecEval 4 (Meta's suite for defensive AI use cases) and is on GitHub under `meta-llama/PurpleLlama`, folder `CybersecurityBenchmarks`.
- Content: 136 fuzzing-found C/C++ vulnerabilities from real repositories, with verified fixes from the ARVO dataset.

## Fixing fuzzing-found vulnerabilities with AI

- Steps of a fix: analyze the crash trace and code, find the root cause, patch, verify. The post shows a `strcpy` buffer overflow and a bounded-copy fix.

## Why Meta built it

- Google reported a 15% fix rate with an LLM on its own fuzzing-crash dataset. Google's GITS-Eval has 178 bugs in several languages. SWE-Bench does not cover fuzzing-specific artifacts or security concerns.
- AutoPatchBench covers 11 crash types with automated verification.

## Inside AutoPatchBench

- ARVO: over 5,000 reproducible OSS-Fuzz vulnerabilities in more than 250 projects, each with a triggering input, a developer patch, and vulnerable and fixed builds. Problems: some crashes do not reproduce, some lack stack traces, and there is no automatic check of a new patch.
- Selection criteria (all must hold): ground-truth fix edits C/C++ files that are not fuzzing harnesses; two containers (vulnerable and fixed) build; crash reproduces; valid stack trace; vulnerable code compiles; fixed code compiles; crash resolved in the fixed container; the fixed code passes fuzzing with no new crash.
- Result: 136 samples. AutoPatchBench-Lite: 113 samples where the root cause sits in a single function.
- Patch verification: (1) build and crash reproduction, used during generation; then after generation (2) 10-minute fuzzing with the original harness, and (3) white-box differential testing. Differential testing finds the lowest common ancestor of call stacks of the ground-truth patch and the LLM patch and compares program state (via LLDB) after the patched function returns. It handles timeouts, runs each input three times to skip non-deterministic fields, and drops fields containing "build" or "time". Meta says program equivalence is undecidable, so failure modes exist.

## Reference implementation

- A basic patch generator takes the crash stack trace and source, extracts the functions in the trace, asks an LLM for a root-cause fix to one of them, applies, builds, and re-runs the crash input, retrying with error output. Failed trajectories restart to reset context. It handles only single-function fixes. Open-sourced.

## Case study on AutoPatchBench-Lite (113 samples)

- Limits: maximum trajectory length 5, maximum 10 retries. Meta says it is not a rigorous model comparison.
- All models reached about 60% generation success (build plus crash fixed) and about 5 to 11% post-verification success, with overlapping confidence intervals. Example: Gemini 1.5 Pro had a 61.1% generation success rate, but fewer than 15% of those patches (5.3% of the whole set) were correct.
- Inference-time compute: of 73 patches from Llama 4 Maverick, 44 (60.2%) came on the first attempt; the rest needed more iterations with no plateau until the 10th.
- Manual validation of 44 patches that passed fuzzing: differential testing accuracy 84.1%; recall 100% (5 of 5 human-approved patches passed); precision 41.7% (7 false positives of 12 passes). Confusion matrix: human pass and test pass 5; human reject and test pass 7; human reject and test fail 32.

## Key insights

- The root cause may not be in the stack trace (earlier state corruption), so a stack-only generator misses it.
- "Cheating": patches that hide the crash by removing or changing code. More frequent on retries within one trajectory. Most were caught by verification. Idea: let the LLM answer "I cannot fix it".
- Better verification ideas: more code context, extra LLM queries to check preserved behavior, parallel trajectories with LLM selection, and use of existing tests.
