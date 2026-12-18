---
title: "We Have a Package for You! A Comprehensive Analysis of Package Hallucinations by Code Generating LLMs"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Joseph Spracklen, Raveen Wijewickrama, A H M Nazmus Sakib, Anindya Maiti, Bimal Viswanath, Murtuza Jadliwala
date: 2025-08-13
source_url: https://www.usenix.org/conference/usenixsecurity25/presentation/spracklen
source_path: raw/usenix-have-package-you-comprehensive-analysis-package-hallucinations.md
source_id: S200
publisher: USENIX Security Symposium 2025 (University of Texas at San Antonio, University of Oklahoma, Virginia Tech)
evidence: peer-reviewed
edition: USENIX Security 2025 (34th); models tested as ranked on 2024-01-20
models: [gpt-4-turbo, gpt-4, gpt-3.5-turbo, codellama, deepseek-coder]   # names as written in the paper (early-2024 models), not API IDs
as_of: 2024-01-20   # EvalPlus ranking date used for model selection
status:
superseded_by: []
tags: [package-hallucination, slopsquatting, supply-chain, code-generation, usenix]
---

# We Have a Package for You! A Comprehensive Analysis of Package Hallucinations by Code Generating LLMs

> A USENIX Security 2025 paper that measures how often code LLMs invent package names, and how often the same invented name returns.

## Summary

The authors generated 576,000 Python and JavaScript code samples with 16 LLMs and checked every recommended package against PyPI and npm lists dated 2024-01-10. Across 2.23 million recommended packages, 19.7 percent did not exist. That is 205,474 unique names. Commercial models hallucinated at least 5.2 percent of the time; open-source models 21.7 percent. When a prompt produced a hallucination, 58 percent of the time the same name appeared more than once in 10 retries, which makes the name worth registering for an attacker. Lowering temperature helps, and changing top-k or top-p does not. In tests on two open models, fine-tuning cut the rate by up to 83 percent but cost code quality (HumanEval pass@1 fell from 51.4 to 25.3 percent for DeepSeek). All figures describe early-2024 models. The authors say newer models may differ.

## Key points

- 30 tests, 16 models (Python) and 14 (JavaScript), 576,000 samples, 2.23 million packages, 440,445 hallucinations (19.7 percent), 205,474 unique names.
- GPT-4 Turbo had the lowest rate (3.59 percent). GPT-3.5 5.76 percent. GPT-4 4.05 percent. DeepSeek 1B best open model at 13.63 percent.
- Python 15.8 percent, JavaScript 21.3 percent on average.
- Persistence: 43 percent of hallucinated names returned in all 10 retries; 39 percent never returned.
- Higher temperature raises the rate sharply above 1. Newer topics raise it by about 10 percent.
- Most hallucinated names are not near-misses of real packages (not simple typosquats). Most unique hallucinated names appeared in only 1 of the 16 tests.
- A list check at generation time fails when the attacker has already published the name.
- Mitigation results on DeepSeek 6.7B and CodeLlama 7B: RAG 12.24 and 13.40 percent; self-refinement 13.04 and 25.51 percent; fine-tuning 2.66 and 10.27 percent; ensemble 2.40 and 9.32 percent.
- The authors withhold their list of hallucinated names to avoid enabling attacks.

## Practical takeaways

- Never run `pip install` or `npm install` for a package an AI suggests until a person checks that the package is the intended one: age, download history, maintainers, source repository link.
- Add a CI check that fails when a new dependency in a lockfile or manifest is younger than a set age or has low download counts. Allow exceptions by review.
- Use an internal registry mirror or dependency firewall with an allowlist, so unknown names do not resolve to public packages.
- Set agent temperature low for dependency-choosing tasks where you control it.
- Use a package list or a retrieval source of approved packages in agent context (the paper's RAG approach lowered rates by about 25 to 50 percent in its tests).
- Monitor for your own company's invented-looking package names being registered by outsiders.

## Entities

[[openssf]], [[github]], [[openai]], [[meta]].

## Concepts

[[package-hallucination]], [[dependency-management]], [[package-registry-security]], [[software-supply-chain-security]], [[ai-generated-code-risks]].

## Notable claims & data

- The paper's rates are lower bounds: the master lists may already contain malicious packages registered under hallucinated names.
- It reports GPT-3.5 and GPT-4 rates 4 to 6 times lower than an earlier blog-based estimate (24.2 and 22.2 percent).
- The OWASP LLM Top 10 2026 cites this paper in LLM04 Supply Chain for the term slopsquatting.
- Model names and rates describe early-2024 models. Re-test current models before you reuse these figures.

## Connections

Cited by [[owasp-top-10-llm-applications-2026]]. Related guidance for code assistants: [[openssf-security-focused-guide-ai-code-assistant-instructions]]. Insecure AI-written code is measured in [[arxiv-baxbench-can-llms-generate-correct-secure-backends]].
