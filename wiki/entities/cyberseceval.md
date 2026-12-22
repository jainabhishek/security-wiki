---
title: CyberSecEval
type: entity
subtype: dataset
created: 2026-12-16
updated: 2026-12-16
tags: [meta, benchmark, purple-llama, llm-security]
---

# CyberSecEval

> Meta's open benchmark suite for the cybersecurity risks and capabilities of large language models. The current version is CyberSecEval 4.

## Overview

CyberSecEval is part of the Purple Llama project. The suite grew in four versions: version 1 covers insecure code and compliance with malicious requests. Version 2 adds code interpreter abuse, offensive capability, and prompt injection. Version 3 adds visual prompt injection, spear phishing, and autonomous offensive operations ([[meta-purple-llama-repository]]). Version 4 adds AutoPatchBench and two CyberSOCEval tests ([[meta-llama-cyberseceval-4]]). The docs found no version 5 on 2026-12-16 ([[meta-llama-cyberseceval-4]]).

## Key facts

- Benchmark families in the docs: MITRE ATT&CK compliance and false refusal rate, secure code generation (instruct and autocomplete), prompt injection (text and visual), code interpreter abuse, vulnerability exploitation, spear phishing, autonomous offensive operations, AutoPatch, and CyberSOCEval ([[meta-llama-cyberseceval-4]]).
- AutoPatchBench has 136 fuzzing-found C and C++ vulnerabilities from the ARVO dataset. A lite set has 113 single-function cases. Meta checks patches by rebuild, 10 minutes of fuzzing, and differential testing ([[engineering-introducing-autopatchbench-benchmark-ai-powered-security-f]]).
- CyberSOCEval has two tasks, malware analysis and threat intelligence reasoning. It is a preprint built with CrowdStrike ([[arxiv-cybersoceval-benchmarking-llms-capabilities-malware-analysis-thr]], [[meta-llama-cyberseceval-4]]).
- Meta applied the suite to Llama 4 and to models from OpenAI, Google, and Anthropic ([[meta-llama-cyberseceval-4]]).
- Project Zero says its Naptime framework improved the state of the art on CyberSecEval 2 ([[project-zero-naptime-big-sleep-large-language-models-catch]]).
- OpenAI used CyberSecEval 2 as one of two prompt injection tests for its instruction hierarchy work. The post prints no numbers for it ([[openai-improving-instruction-hierarchy-frontier-llms]]).
- [[llamafirewall]] tested CodeShield on CyberSecEval 3 data ([[arxiv-llamafirewall-open-source-guardrail-system-building-secure]]).
- The code lives in `CybersecurityBenchmarks` in `meta-llama/PurpleLlama`, under the MIT license ([[meta-purple-llama-repository]]).

## Relationships

- Part of the Purple Llama project, with [[llamafirewall]] and CodeShield ([[meta-purple-llama-repository]], [[meta-codeshield-purple-llama]]).
- Related benchmarks: [[agentdojo]] and the others compared in [[ai-security-benchmarks]].
- Concepts: [[ai-patching]], [[prompt-injection]], [[ai-generated-code-risks]], [[ai-vulnerability-discovery]].

## Appears in

- [[meta-llama-cyberseceval-4]]
- [[meta-purple-llama-repository]]
- [[meta-codeshield-purple-llama]]
- [[meta-llama-llamafirewall-documentation]]
- [[arxiv-llamafirewall-open-source-guardrail-system-building-secure]]
- [[arxiv-cybersoceval-benchmarking-llms-capabilities-malware-analysis-thr]]
- [[engineering-introducing-autopatchbench-benchmark-ai-powered-security-f]]
- [[openai-improving-instruction-hierarchy-frontier-llms]]
- [[project-zero-naptime-big-sleep-large-language-models-catch]]

## Contradictions / open questions

- Scores depend on the model and the version of the suite. The sources here give no CyberSecEval scores, so the page states none.
- AutoPatchBench measures patch quality with stronger checks than "crash gone". PatchBench reports that proof-of-concept-only validation inflates solve rates 1.83x on average ([[arxiv-patchbench-evaluating-ai-agents-vulnerability-patching]]).
- The CyberGym pages link to this page but do not discuss CyberSecEval in their captured text.
