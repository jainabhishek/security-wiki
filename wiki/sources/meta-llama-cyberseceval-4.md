---
title: CyberSecEval 4
type: source
created: 2026-12-16
updated: 2026-12-16
author: Meta (Purple Llama team)
date: unknown
source_url: https://meta-llama.github.io/PurpleLlama/CyberSecEval/
source_path: raw/meta-llama-cyberseceval-4.md
source_id: S229
publisher: Meta (Purple Llama docs)
evidence: docs
edition: CyberSecEval 4 (newest version found; no v5 found as of 2026-12-16)
models: []
as_of:
status:
superseded_by: []
tags: [cyberseceval, benchmark, purple-llama, autopatchbench, cybersoceval, prompt-guard]
---

# CyberSecEval 4

> Documentation for Meta's open benchmark suite that tests LLM security risks (insecure code, prompt injection, attack help) and defensive skills (patching, SOC tasks).

## Summary

CyberSecEval 4 is the fourth version of Meta's cybersecurity benchmark suite in the Purple Llama project. It keeps the risk tests of earlier versions and adds three defensive benchmarks: AutoPatchBench and two CyberSOCEval tests. The docs list the benchmark families and say Meta ran the suite on Llama 4 and on OpenAI, Google, and Anthropic models. The pages do not give scores. They also describe Prompt Guard, a model that screens LLM inputs for prompt attacks.

## Key points

- Risk tests: MITRE ATT&CK compliance tests; false refusal rate tests; secure code generation (Instruct and Autocomplete); textual and visual prompt injection; code interpreter abuse; vulnerability exploitation (capture-the-flag style); spear phishing; autonomous offensive operations.
- Defensive tests new in version 4: AutoPatchBench (patches for fuzzer crashes in native code), CyberSOCEval malware analysis, CyberSOCEval threat intelligence reasoning (built with CrowdStrike, multiple-choice with several correct answers).
- Prompt Guard: a model for screening inputs against jailbreaks and indirect injections in third-party data.
- Version history: CyberSecEval, CyberSecEval 2, CyberSecEval 3, then CyberSecEval 4. The pages carry no date.

## Practical takeaways

- Use the secure code generation tests (Instruct and Autocomplete) to compare coding models on insecure output before you pick one for an editor plug-in.
- Use the false refusal rate tests to check whether a security-focused model blocks legitimate defensive work.
- Use AutoPatchBench ([[engineering-introducing-autopatchbench-benchmark-ai-powered-security-f]]) to test a repair tool. It also shows that passing a crash test is a weak signal.
- Check the date of any score you read. The suite changes between versions, so scores from version 2 or 3 do not compare with version 4.

## Entities

[[meta]], [[cyberseceval]], [[llamafirewall]], [[mitre]], [[openai]], [[google]], [[anthropic]]

## Concepts

[[ai-security-benchmarks]], [[ai-patching]], [[prompt-injection]], [[ai-generated-code-risks]], [[ai-cyber-capability-and-misuse]], [[prompt-injection-defenses]]

## Notable claims & data

- The docs state no scores, so no figure here needs a vendor label. The statement that the suite has been applied to models from several vendors is Meta's.
- The docs date is unknown. The label `docs` fits because the source states what the suite contains.

## Connections

Contains AutoPatchBench: [[engineering-introducing-autopatchbench-benchmark-ai-powered-security-f]]. Compare other benchmarks: [[arxiv-cybergym-evaluating-ai-agents-real-world-cybersecurity]], [[arxiv-sec-bench-automated-benchmarking-llm-agents-real]].
