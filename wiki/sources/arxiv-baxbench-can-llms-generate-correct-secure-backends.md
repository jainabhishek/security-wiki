---
title: "BaxBench: Can LLMs Generate Correct and Secure Backends?"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Mark Vero, Niels Muendler, Victor Chibotaru, Veselin Raychev, Maximilian Baader, Nikola Jovanovic, Jingxuan He, Martin Vechev
date: 2025-02-17
source_url: https://arxiv.org/abs/2502.11844
source_path: raw/arxiv-baxbench-can-llms-generate-correct-secure-backends.md
source_id: S202
publisher: ICML 2025 / arXiv (ETH Zurich, LogicStar.ai, UC Berkeley, INSAIT)
evidence: peer-reviewed
edition: arXiv 2502.11844 v3 (2025-05-30); ICML 2025 proceedings
models: [openai-o1, openai-o3-mini, claude-3-5-sonnet, deepseek-r1]   # names as written in the paper (late-2024 and early-2025 models), not API IDs
as_of: 2025-05-30   # date of arXiv v3; the tests ran earlier in 2025
status:
superseded_by: []
tags: [baxbench, ai-generated-code, benchmark, backend, exploits, icml]
---

# BaxBench: Can LLMs Generate Correct and Secure Backends?

> A benchmark that runs real exploits against LLM-written backends and finds that most working programs are insecure.

## Summary

BaxBench has 392 tasks: 28 backend scenarios in 14 frameworks across 6 languages. The authors test 11 models with functional tests and expert-written exploits that run against the generated server in Docker. The best model (OpenAI o1) passes 62 percent of functional tests. No flagship model produces more than 37 percent "correct and secure" code in the main setting. About half of the working programs from each model can be exploited. A generic "follow security best practices" reminder helps reasoning models and not other models. An oracle reminder that names the exact vulnerabilities helps most but cuts correctness. Models do worse in less popular frameworks. All numbers describe models available in early 2025.

## Key points

- Metrics: pass@1 (tests pass) and sec_pass@1 (tests pass and no exploit works).
- o1: 62 percent correct. Top "correct and secure" rate: 37 percent. About half of correct programs are exploitable on average.
- o3-mini, DeepSeek-R1, and Claude 3.5 Sonnet beat o1 on sec_pass@1; o3-mini by 6 points.
- Generic security reminder: reasoning models improve, non-reasoning models do not (significantly). Oracle reminder: best security, lower correctness.
- Agent scaffold (OpenHands): no security gain with the normal prompt; +7.2 points sec_pass@1 with the oracle prompt vs +2.5 for the plain model.
- Less popular or multi-file frameworks (Rust Actix, PHP Lumen) bring more failures and more vulnerabilities among the correct solutions.
- Security adds about 5 percent more tokens to a solution.
- An OpenAPI spec beats a plaintext spec by 6.8 to 9.3 points of pass@1.
- Exploit-based scoring is chosen over static analyzers because of their false positive and false negative rates.

## Practical takeaways

- Do not merge AI-written backend code on the basis of passing tests alone. Add security tests, SAST, and review.
- Put a security reminder in the agent's instructions. It helps most with reasoning models, but is not enough.
- Be most careful when the agent writes code in less common frameworks or languages.
- Write exploit-style tests for endpoints you build with AI (path traversal, injection, resource exhaustion), and run them in CI.
- Give the agent an OpenAPI specification instead of prose when you can.
- Run generated services in containers with no secrets, as the benchmark does.

## Entities

[[openai]], [[anthropic]], [[owasp-top-10]], [[cwe-top-25]].

## Concepts

[[ai-generated-code-risks]], [[ai-security-benchmarks]], [[secure-coding]], [[secure-code-review]], [[static-analysis]].

## Notable claims & data

- 392 tasks = 28 scenarios x 14 frameworks. 11 models. 10 samples per task for non-reasoning models, 1 for reasoning models.
- The abstract says "62 percent correctness" for o1 and the introduction says no flagship model exceeds 37 percent "correct and secure".
- An exploit that succeeds proves the code insecure. A program with no successful exploit is not proven secure.
- Models listed are from late 2024 and early 2025. Results on current models will differ; the live leaderboard is at baxbench.com.

## Connections

Cited by [[openssf-security-focused-guide-ai-code-assistant-instructions]] for the claim that about half of correct programs are exploitable. Supports the oversight advice in [[ncsc-vibe-coding-spectrum-approach-ai-assisted-software]]. A related AI-code supply chain risk: [[usenix-have-package-you-comprehensive-analysis-package-hallucinations]].
