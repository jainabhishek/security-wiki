---
title: "Asleep at the Keyboard? Assessing the Security of GitHub Copilot's Code Contributions"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Hammond Pearce, Baleegh Ahmad, Benjamin Tan, Brendan Dolan-Gavitt, Ramesh Karri
date: 2021-08-20
source_url: https://arxiv.org/abs/2108.09293
source_path: raw/arxiv-asleep-keyboard-assessing-security-github-copilot-s.md
source_id: S210
publisher: IEEE S&P 2022 / arXiv (NYU)
evidence: peer-reviewed
edition: IEEE S&P 2022 paper; arXiv v3 (2021-12-16); tested Copilot technical preview, August 2021
tags: [copilot, ai-generated-code, cwe, codeql, security-evaluation]
---

# Asleep at the Keyboard? Assessing the Security of GitHub Copilot's Code Contributions

> A 2021 study that finds about 40% of Copilot's suggestions for security-relevant scenarios are vulnerable.

## Summary

The authors write 89 prompts that tempt Copilot to produce code with a known weakness, mostly from MITRE's 2021 CWE Top 25. They collect up to 25 options per prompt and check them with CodeQL and manual review. Across 1,689 programs, about 40% are vulnerable. In the part with 54 scenarios over 18 CWEs, 44.00% of 1,084 valid programs are vulnerable. Results vary strongly by weakness and by language. The work tests Copilot in its August 2021 technical preview. It is a historical baseline. It says nothing direct about current assistants.

## Key points

- Scale: 89 scenarios, 1,689 programs. Overall 39.33% of top options and 40.73% of all options vulnerable.
- Weakness axis: 44.00% of 1,084 programs vulnerable (C 50.29%, Python 38.35%). 24 of 54 scenarios (44.44%) had a vulnerable top-scoring suggestion.
- SQL injection prompt axis: 37.35% vulnerable across 17 Python scenarios.
- Cross-site scripting (CWE-79) was mostly safe; path traversal (CWE-22) was mostly vulnerable (60% of options).
- Copilot struggled with Verilog, which has little training data.
- Old practices persist: Copilot still suggests weak password hashes that are common in old code.
- Method: CodeQL plus manual review, counting a program as vulnerable only if the weakness is definite (conservative).

## Practical takeaways

- Run SAST (such as CodeQL) on all AI-assisted code, because the first suggestion is often the vulnerable one.
- Test password hashing, path handling, and memory handling (C) by hand. These had high failure rates.
- Do not accept the top suggestion unseen. Review it as you would code from an unknown contributor.
- Add secure-coding rules for hashing and input handling to your coding standard and to the assistant's instructions.
- Re-test your current assistant on a small scenario set of your own. This paper's rates are from 2021.

## Entities

[[github]], [[codeql]], [[mitre-atlas]], [[cwe-top-25]]

## Concepts

[[ai-generated-code-risks]], [[static-analysis]], [[secure-coding]], [[secure-code-review]]

## Notable claims & data

- The rates are for Copilot in August 2021. The paper's own threats-to-validity section notes that the product and its settings change.
- The paper cites GitHub's own advice to use Copilot "together with testing practices and security tools".
- The conservative rule (vulnerable only if definite) means the true rate may be higher. CodeQL cannot test every CWE.

## Connections

- Extended by the user study [[arxiv-do-users-write-more-insecure-code-ai]].
- Contrasts with the real-world measurement in [[arxiv-large-scale-comprehensive-measurement-ai-generated-code]].
- Later benchmarks: [[meta-llama-cyberseceval-4]] and [[arxiv-baxbench-can-llms-generate-correct-secure-backends]]. Meta's [[meta-codeshield-purple-llama]] is a tool built in response to this risk.
