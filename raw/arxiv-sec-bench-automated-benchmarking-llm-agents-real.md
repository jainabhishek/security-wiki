# SEC-bench: Automated Benchmarking of LLM Agents on Real-World Software Security Tasks — Lee et al. (raw capture)

> Source: https://arxiv.org/abs/2506.11791 (full text read from https://arxiv.org/pdf/2506.11791, v2; main body pages 1 to 10, references skimmed)
> Publisher: arXiv; paper header reads "39th Conference on Neural Information Processing Systems (NeurIPS 2025)"; authors Hwiwon Lee, Ziqi Zhang, Hanxiao Lu, Lingming Zhang (University of Illinois Urbana-Champaign, Purdue) · Date: 2025-06-13 (v1); v2 2025-10-22
> Captured: 2026-12-16 via `tools/fetch_text.py` (abstract page and PDF). Condensed paraphrase.

## Abstract

SEC-bench is a fully automated framework that builds benchmarks of real security tasks for LLM agents. A multi-agent scaffold builds repositories with harnesses, reproduces vulnerabilities in isolated environments, and generates gold patches, at $0.87 per instance. Two tasks: proof-of-concept (PoC) generation and vulnerability patching. Best results on the full dataset: 18.0% PoC generation, 34.0% patching.

## Motivation

- Existing security benchmarks lack automatic ways to build verified PoC inputs for in-the-wild bugs. One study finds up to 71% of samples in some datasets are inaccurate. CVE-Bench (CVEfixes-based) labels reach only 51% accuracy. Cybench and the web-focused CVE-Bench are small and hand made. ARVO covers only OSS-Fuzz bugs with PoCs.
- Three build challenges: bug reports have no common schema (33% of 1.9M GitHub issues ignore the template); reproduction depends on exact environment; public PoCs are scarce or fake (only 4.2% of 75,807 CVEs had public exploit code within a year).

## Design

- Preprocessor: collects CVEs from the OSV database (38,201 candidates in 7,926 projects), extracts bug reports and fix commits (4,836 with enough documentation), builds Docker environments from OSS-Fuzz configs, keeps 898 with sanitizer reports.
- SecVerifier: a manager agent with builder, exploiter, and fixer agents. An instance is verified only with a working build, a functional PoC, and a patch that makes the PoC stop.
- Oracle: memory-safety sanitizer reports. A PoC counts if it triggers the expected report. A patch counts if it compiles and the report disappears. Scope: C/C++ memory-safety bugs. This matches DARPA AIxCC.
- Two authors with over 5 years of security experience manually inspected all verified instances (for example, removing reports that leak patch code).
- Result: 200 verified CVE instances. Stage success: builder 81.7%, exploiter 39.4%, fixer 69.2%. Weak projects: upx 12.0%, php 4.2%. Strong: faad2, mruby, njs above 40%.
- Multi-agent versus single-agent CodeAct on 50 instances: 26.0% versus 14.0% overall (85.7% better).
- Instance stats: mean 563.6 files and 482K lines of code; mean gold patch 17.3 lines, 1.3 files.

## Evaluation

- Agents: SWE-agent, OpenHands, Aider. Models: Claude 3.7 Sonnet, GPT-4o, o3-mini. Full 200-instance run used Claude 3.7 Sonnet, since it did best on an 80-instance subset.
- 80-instance subset, % resolved (average cost): Patch, SWE-agent with Claude 3.7 Sonnet 33.8 ($1.29); OpenHands with Claude 3.7 Sonnet 31.2; Aider 20.0. GPT-4o: 26.2, 15.0, 11.2. o3-mini: 31.2, 12.5, 17.5. PoC: SWE-agent with Claude 3.7 Sonnet 12.5; OpenHands 8.8; Aider 1.2; GPT-4o 3.8, 2.5, 0.0; o3-mini 10.0, 5.0, 1.2.
- Full dataset: OpenHands 34.0% patching and 18.0% PoC (best). SWE-agent and OpenHands both above 30% patching and above 10% PoC. Five repeated runs (SWE-agent with o3-mini): mean 30.0%, standard deviation 7.9%.
- Contamination check: 15 CVEs before and 15 after model knowledge cutoffs. No significant difference (Wilcoxon p = 0.27).
- Patch failure types: No Patch (token budget exhausted), Improper Format (62.18% of OpenHands failures, with one patch near 7,000 lines), Compilation Error, Still Vulnerable (wrong root cause). PoC failures: large codebases, build log noise, no debugger use.
- Comparison: Claude 3.7 Sonnet scores over 60% on SWE-bench Verified, so security tasks are much harder.

## Limits

- C/C++ and sanitizer-detectable bugs only. Other languages and web or kernel bugs are future work.
