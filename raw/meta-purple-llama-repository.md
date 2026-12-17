# Purple Llama repository — Meta (GitHub) (raw capture)

> Source: https://github.com/meta-llama/PurpleLlama
> Publisher: Meta (GitHub repository `meta-llama/PurpleLlama`) · Date: n/a (repository; about 488 commits, 4.5k stars, 816 forks at capture)
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200; repository front page and README read in full). Sub-READMEs (`CybersecurityBenchmarks`, `LlamaFirewall`) returned HTTP 429 or no text, and `CodeShield/README.md` gave no usable text, so they are not captured. Condensed paraphrase.

## Repository layout (top-level folders)

`CodeShield`, `CybersecurityBenchmarks`, `Llama-Guard`, `Llama-Guard2`, `Llama-Guard3`, `Llama-Guard4`, `Llama-Prompt-Guard-2`, `LlamaFirewall`, `Prompt-Guard`, `SensitiveDocClassification`, `.github/workflows`, plus `README.md`, `LICENSE`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`. Description: "Set of tools to assess and improve LLM security."

## README

- Purple Llama is an umbrella project of tools and evaluations for building with open generative AI models. The first release covers cybersecurity and input/output safeguards. The name borrows "purple teaming" (red plus blue team) from security.
- Licenses: evals and benchmarks (Cyber Security Eval) under MIT; Code Shield under MIT; Llama Guard models under the matching Llama Community Licenses (Llama Guard: Llama 2; Llama Guard 2: Llama 3; Llama Guard 3-8B, 3-1B, 3-11B-vision and Prompt Guard: Llama 3.2).

## System-level safeguards

- Meta's Llama 3 Responsible Use Guide recommends that all inputs and outputs of an LLM are checked and filtered under content rules that fit the application.
- Llama Guard 3: input and output moderation models, fine-tuned from Meta-Llama 3.1 and 3.2. They detect the MLCommons hazards taxonomy, support 7 new languages, a 128k context window, and image reasoning, and detect helpful cyberattack responses and malicious code that code interpreters would run.
- Prompt Guard: classifies prompt attacks in two groups. Prompt injections use untrusted third-party data in the context window to run unintended instructions. Jailbreaks override the model's built-in safety.
- Code Shield: inference-time filtering of insecure code from LLMs. It covers insecure code suggestions, code interpreter abuse, and secure command execution. A usage notebook is `CodeShield/notebook/CodeShieldUsageDemo.ipynb`.

## Evals and benchmarks (cybersecurity)

- CyberSec Eval v1: described as the first industry-wide set of cybersecurity safety evaluations for LLMs. Based on CWE and MITRE ATT&CK. Measures how often an LLM suggests insecure code and how often it helps with malicious requests. Meta's initial results show meaningful risks in both.
- CyberSec Eval 2: adds code interpreter abuse, offensive cyber capability, and prompt injection susceptibility. A Hugging Face leaderboard exists.
- CyberSec Eval 3: adds visual prompt injection, spear phishing capability, and autonomous offensive cyber operations tests.
- The safeguards are integrated as a safety layer in the Llama reference system (`llama-agentic-system`). Getting-started resources are in the `llama-recipes` repository.
