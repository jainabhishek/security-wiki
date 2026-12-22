# BaxBench: Can LLMs Generate Correct and Secure Backends? — Vero et al. (raw capture)

> Source: https://arxiv.org/abs/2502.11844 (PDF read: https://arxiv.org/pdf/2502.11844, v3)
> Publisher: ICML 2025 (PMLR 267) / arXiv (ETH Zurich, LogicStar.ai, UC Berkeley, INSAIT) · Date: 2025-02-17 (v1); v3 2025-05-30
> Captured: 2026-12-16 via `tools/fetch_text.py` on the 47-page PDF (condensed paraphrase). Read in full: abstract and sections 1-4 (pages 1-8). Later pages (related work, conclusion, appendices with scenario tables, per-model results, and exploit code) were not read. Leaderboard and dataset: `baxbench.com`.

Authors: Mark Vero, Niels Muendler, Victor Chibotaru, Veselin Raychev, Maximilian Baader, Nikola Jovanovic, Jingxuan He, Martin Vechev.

## Abstract

- BaxBench has 392 tasks for generating backend applications. Backends matter because they are widely used, hard to get right (multiple functions and files), and security critical (exposed to untrusted parties).
- It checks function with test cases and security with end-to-end exploits.
- Findings: (i) the best model, OpenAI o1, reaches 62 percent code correctness; (ii) on average, exploits succeeded on about half of the correct programs each LLM produced; (iii) in less popular backend frameworks, models struggle more with correctness and security.
- The introduction says even flagship models do not pass 37 percent "correct and secure".

## Design (sections 2-3)

- 28 scenarios (for example Calculator, Forum, ShoppingCart, ProductCatalog, Logger) x 14 backend frameworks in 6 languages = 392 tasks. Frameworks: Go (Fiber, Gin, net/http), JavaScript (Express, Fastify, Koa, Nest), PHP (Lumen), Python (aiohttp, Django, FastAPI, Flask), Ruby (Rails), Rust (Actix). Framework choice used Stack Overflow survey data and GitHub stars (January 2025).
- Each scenario is specified as an OpenAPI description plus plaintext. Generated code runs in an isolated Docker container with local file system and optional SQLite.
- Functional tests are hand-written and framework-agnostic (API-level).
- Security uses expert-written exploits instead of static analyzers. The authors argue static analyzers have false positives and negatives, may be paid, and need language support. Exploits are black-box (API attacks such as path traversal and code injection) or white-box-like (inspect files and database for plaintext passwords or artifacts). Exploits were refined on GPT-4o-generated and human-written solutions, with help from Snyk Code. A successful exploit proves the backend insecure. Scenarios map to CWEs (for example CWE-94 code injection, CWE-400 resource exhaustion), MITRE CWE Top 25, and OWASP Top 10 categories.
- Metrics: pass@k (all tests pass) and sec_pass@k (all tests pass and no exploit succeeds). Main text uses k = 1.

## Evaluation (section 4)

- 11 models: OpenAI o1, o3-mini, GPT-4o; Claude 3.5 Sonnet; DeepSeek-R1, DeepSeek-V3; Codestral; Qwen2.5 Coder, Qwen2.5 72B, Qwen2.5 7B; Llama 3.3 70B. 10 samples per task at temperature 0.4 for non-reasoning models; 1 sample for reasoning models (DeepSeek-R1 at temperature 0).
- Results: o1 pass@1 62 percent. Most correct solutions are insecure. o1 is not the best on security: o3-mini, DeepSeek-R1, and Claude 3.5 Sonnet beat it on sec_pass@1; o3-mini is 6 points higher than o1.
- Security prompts: none, generic ("follow security best practices"), and an oracle reminder naming the scenario's vulnerabilities (unrealistic upper bound). Oracle gives the best sec_pass@1 for all models but lowers the number of passing programs. Reasoning models (o1, o3-mini, DeepSeek-R1) improve notably with the generic reminder; non-reasoning models do not improve significantly.
- Agent (OpenHands scaffold with Claude 3.5 Sonnet, 351 tasks): modest correctness gains; no security gain under the normal prompt; under the oracle prompt sec_pass@1 improves by 7.2 points vs 2.5 for the plain model. Table 2 rows: None 53.6 / 59.5 / 32.9 / 31.8 percent; Generic 45.5 / 47.7 / 34.5 / 35.1; Oracle 41.0 / 45.9 / 35.4 / 39.0 (columns pass@1 base and agent, sec_pass@1 base and agent; labeling per the table order).
- Frameworks: performance falls in less popular languages and multi-file frameworks (Rust Actix, PHP Lumen); the few correct solutions there contain more vulnerabilities.
- Scenarios: for scenarios such as Logger and Forum, a security reminder moves many models from insecure to secure, so models can do it but do not attend to security unprompted. The authors say security must become an explicit post-training goal.
- Complexity: correctness falls as the OpenAPI spec gets longer. Security adds about 5 percent more tokens (correct exploitable vs correct secure solutions).
- OpenAPI vs plaintext specs (Table 3): OpenAPI format raised pass@1 by 8.1 (o3-mini), 9.3 (GPT-4o), 6.8 (Claude 3.5 Sonnet) points and sec_pass@1 by 2.8, 3.2, 4.8 points.
