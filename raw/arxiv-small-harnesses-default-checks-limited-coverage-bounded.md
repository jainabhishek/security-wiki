# Small Harnesses, Default Checks, Limited Coverage: Bounded Model Checking in Practice — Kolyakov, Calvo, Davis, Amusuo (raw capture)

> Source: https://arxiv.org/abs/2611.19267 (full text read from https://arxiv.org/pdf/2611.19267; main body pages 1 to 11 read in part: abstract, introduction, background, method, RQ1 results, discussion, conclusion; RQ2 and RQ3 result tables skimmed)
> Publisher: arXiv; authors Kevin Kolyakov (University of Waterloo), Ricardo Calvo, James C. Davis, Paschal C. Amusuo (Purdue University) · Date: 2026-11-14
> Captured: 2026-12-16 via `tools/fetch_text.py` (abstract page and PDF). Condensed paraphrase.

## Abstract

Bounded model checking (BMC) checks correctness and security properties directly on software. Results depend on choices about properties, input assumptions, function models, and execution bounds. This empirical study covers open-source C and Rust projects that use CBMC and Kani. It uses LLM-assisted open coding, static analysis, and running the artifacts to describe verification properties, artifact complexity, and outcomes. Findings: diverse goals, small harnesses, property-specification errors, heavy use of bounds and environment models, fast verification with high coverage within scope, and repository-level coverage that falls with project size.

## Background

- BMC encodes bounded executions plus the negated property as a formula and asks a solver for a counterexample. If the formula is unsatisfiable, the property holds for all modeled executions. Loop and recursion bounds (b) and environment models (M) control cost. Too small a bound or too restrictive a model can hide real bugs. Too permissive a model gives false alarms. So guarantees depend on the chosen properties, bounds, and models.
- Tools: CBMC and ESBMC (C), JBMC (Java), Kani (Rust). They check memory safety, arithmetic overflow, and assertions. Verification of single functions with harnesses is called "unit proofing". Two styles: self-contained harnesses (CBMC `__CPROVER_assume`, `__CPROVER_assert`; Kani `kani::any()`, `kani::assume`, `#[kani::proof]`) and contract-based (`__CPROVER_requires` and `__CPROVER_ensures`; `#[kani::requires]`, `#[kani::ensures]`, `#[kani::proof_for_contract]`).

## Method

- Search: 7 candidate tools; GitHub preliminary counts: Kani 96 repositories, CBMC 38, ESBMC 10, Crux-MIR 8, SeaBMC 4, SMACK 2, CPAchecker 1. Chose CBMC and Kani. Wider search found 1,602 candidate repositories, 457 independent projects after filtering; 12 per tool were selected (popularity, maturity, domain mix).
- CBMC projects (1,320 artifacts) include mldsa-native, s2n-tls, FreeRTOS-Plus-TCP, mlkem-native, FreeRTOS-Kernel, aws-c-common, aws-encryption-sdk-c, coreMQTT, FreeRTOS-Cellular-Interface, corePKCS11, coreMQTT-Agent, ota-for-aws-iot-embedded-sdk. Kani projects (685 artifacts) include materialize, xln, nonos-microkernel, zerocopy, s2n-quic, templar-contracts, firecracker, merc, rust-bitcoin, spacewasm, hifitime, x86_64. Total 2,005 artifacts in 24 projects.
- AI use: only 3 projects (zerocopy, spacewasm, templar-contracts) showed AI-assisted artifacts, 5.2% of the dataset.
- CBMC v6.x supports 17 built-in properties and Kani 11; eight are on by default in each.

## Results

### RQ1 properties

- Default built-in properties are enabled in 96.9% (CBMC) and 100% (Kani) of cases; non-default ones in 52.8% and 0%. Runtime safety and unwinding assertions are on in all projects. No project turns on CBMC enum range checks or Kani invalid scalar value checks; only two CBMC projects check memory leaks. FreeRTOS uses CBMC v5.95.1, so it lacks newer defaults.
- 12 categories of custom properties (P1 to P12): result validity, result correctness, result structure, state range, state correctness, input preservation, expected panic, function invocation, supporting lemmas, and model correctness. All Kani projects and 83% of CBMC projects use custom properties.
- Specification errors found in 35 harnesses across ten projects. 34 of them still completed verification successfully.

### RQ2 complexity

- Median harness: 7 lines. 63% specify input preconditions, 54% set loop bounds, 31.2% use function models.

### RQ3 outcomes

- 97.2% of artifacts complete within resource limits. Median artifact-level coverage 98%. Project-level coverage falls as project size grows. FreeRTOS-Kernel puts 65% of its artifacts on one module; nonos-microkernel spreads artifacts over 42 of 52 modules.

## Discussion

- Meaningful requirements can be written compactly (mlkem-native: zeroize failed outputs; firecracker: rate limiter invariants).
- Successful verification does not show that the specification is complete or correct. Related work on vacuity and LLM-written specifications that pass without matching intent is cited. The authors suggest vacuity checks, reachability checks, mutation testing, and independent requirements.
- Automation targets: harness generation and verification target selection to broaden coverage.
- Threats: only 24 projects and two tools; LLM-assisted classification can err; high artifact-level coverage does not show property adequacy.
- Dataset and scripts released with the paper.
