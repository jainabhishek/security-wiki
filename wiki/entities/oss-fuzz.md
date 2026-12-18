---
title: OSS-Fuzz
type: entity
subtype: product
created: 2026-12-16
updated: 2026-12-16
tags: [google, fuzzing, open-source, memory-safety]
---

# OSS-Fuzz

> Google's continuous fuzzing service for open-source projects. It also serves as the source of crashes and targets for most AI security benchmarks.

## Overview

OSS-Fuzz launched in 2016. Google says it has found and reported tens of thousands of bugs ([[google-finding-fixing-reducing-maintainer-burden-automated-patches]]). Projects join with a build configuration and a fuzzing harness. The service builds them with sanitizers such as AddressSanitizer (ASan), so memory errors cause crashes ([[anthropic-llms-making-formal-software-verification-feasible-much]], [[arxiv-atlantis-ai-driven-threat-localization-analysis-triage]]).

In 2023 Google showed that AI models can write and improve fuzzing targets. This raised OSS-Fuzz coverage ([[google-finding-fixing-reducing-maintainer-burden-automated-patches]]).

## Key facts

- AI patches (beta): for C and C++ memory-safety bugs, OSS-Fuzz passes crash details and source context to [[codemender]]. The patch arrives with the bug report. Projects can opt out through `disable_remediation` or by banning AI submissions ([[google-ai-patches]], [[google-finding-fixing-reducing-maintainer-burden-automated-patches]]).
- Patch controls: OSS-Fuzz checks each project's AI policy, tests the fix in isolation, and during the beta has Google engineers review each patch ([[google-ai-patches]]).
- Google says OSS-Fuzz gives validated bugs with a "near-zero false positive rate" (`vendor-claim`). It says purely agentic scanners often have high false-positive rates ([[google-finding-fixing-reducing-maintainer-burden-automated-patches]]).
- Benchmark source: CyberGym drew its 1,507 instances from OSS-Fuzz and the ARVO dataset ([[arxiv-cybergym-evaluating-ai-agents-real-world-cybersecurity]]). CyberGym-E2E counts over 13,000 OSS-Fuzz vulnerabilities in 1,000 projects as of May 2025 ([[arxiv-cybergym-e2e-scalable-real-world-benchmark-ai]]).
- ARVO has more than 5,000 reproducible OSS-Fuzz vulnerabilities in more than 250 projects. AutoPatchBench and SEC-bench use them ([[engineering-introducing-autopatchbench-benchmark-ai-powered-security-f]], [[arxiv-sec-bench-automated-benchmarking-llm-agents-real]]).
- The OSS-Fuzz project format is the target interface of OSS-CRS, so AIxCC systems can run on over 1,000 projects ([[arxiv-oss-crs-liberating-aixcc-cyber-reasoning-systems]]). The AIxCC final used OSS-Fuzz projects ([[arxiv-sok-darpa-s-ai-cyber-challenge-competition]]).
- Anthropic (`vendor-measured`) ran an OSS-Fuzz benchmark of about 1,000 repositories and 7,000 entry points. Its Mythos Preview model reached full control-flow hijack on ten patched targets ([[anthropic-claude-mythos-preview-s-cybersecurity-capabilities]]).
- Anthropic says its open-source scanning service was inspired by OSS-Fuzz and uses similar eligibility criteria ([[anthropic-opt-vulnerability-finding-service-open-source-software]]).
- Project Zero says the OSS-Fuzz harness for SQLite left out the code that held the bug that [[big-sleep]] found ([[project-zero-naptime-big-sleep-large-language-models-catch]]).
- The CyberGym paper cites earlier work that fuzzers took a median of 324 days to reveal OSS-Fuzz bugs ([[arxiv-cybergym-evaluating-ai-agents-real-world-cybersecurity]]).
- OpenSSF Scorecard checks for fuzzing and gives OSS-Fuzz as an example (Medium risk) ([[scorecard-openssf-scorecard]]).

## Relationships

- Hands crashes to [[codemender]]. Compared with [[big-sleep]] on bug shape and overlap.
- Concepts: [[fuzzing]], [[ai-vulnerability-discovery]], [[ai-patching]], [[memory-safety]], [[coordinated-vulnerability-disclosure]].
- Related: [[openssf-scorecard]], [[osv]].

## Appears in

- [[google-ai-patches]]
- [[google-finding-fixing-reducing-maintainer-burden-automated-patches]]
- [[project-zero-naptime-big-sleep-large-language-models-catch]]
- [[arxiv-cybergym-evaluating-ai-agents-real-world-cybersecurity]]
- [[arxiv-cybergym-e2e-scalable-real-world-benchmark-ai]]
- [[arxiv-sec-bench-automated-benchmarking-llm-agents-real]]
- [[arxiv-oss-crs-liberating-aixcc-cyber-reasoning-systems]]
- [[arxiv-sok-darpa-s-ai-cyber-challenge-competition]]
- [[arxiv-atlantis-ai-driven-threat-localization-analysis-triage]]
- [[engineering-introducing-autopatchbench-benchmark-ai-powered-security-f]]
- [[anthropic-claude-mythos-preview-s-cybersecurity-capabilities]]
- [[anthropic-opt-vulnerability-finding-service-open-source-software]]
- [[anthropic-llms-making-formal-software-verification-feasible-much]]
- [[deepmind-introducing-codemender-ai-agent-code-security]]
- [[deepmind-introducing-gemini-3-5-flash-cyber]]
- [[google-re-securing-ai-frontier]]
- [[scorecard-openssf-scorecard]]

## Contradictions / open questions

- False positives: Google says OSS-Fuzz has a "near-zero" rate, against agentic scanners ([[google-finding-fixing-reducing-maintainer-burden-automated-patches]], 2026-07-29). Project Zero finds that an agent required to produce a crashing proof of concept found 45 actionable V8 bugs against 37 for a fuzzer ([[project-zero-fuzzers-ai-comparing-fuzzilli-bigsleep-javascript-engines]], 2026-10-27). The two are compatible: the proof-of-concept requirement is the difference.
- Coverage: the 2024 SQLite case shows that a fuzzing harness can miss code ([[project-zero-naptime-big-sleep-large-language-models-catch]], 2024-11-01). The sources give no OSS-Fuzz-wide estimate of this gap.
- Patch quality: Google says many AI patches have net-negative value after review cost ([[google-finding-fixing-reducing-maintainer-burden-automated-patches]]). The sources give no merge rate for OSS-Fuzz AI patches.
