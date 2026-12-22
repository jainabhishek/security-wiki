# LlamaFirewall documentation — Meta (PurpleLlama docs site) (raw capture)

> Source: https://meta-llama.github.io/PurpleLlama/LlamaFirewall/
> Publisher: Meta (meta-llama.github.io/PurpleLlama) · Date: undated docs (read 2026-12-16)
> Captured: 2026-12-16 via `tools/fetch_text.py` (condensed paraphrase).
> Pages read (base `https://meta-llama.github.io/PurpleLlama/LlamaFirewall/`): the landing page; `docs/documentation/about-llamafirewall`; `docs/documentation/getting-started/how-to-use-llamafirewall`; `docs/documentation/llamafirewall-architecture/architecture`; `docs/documentation/llamafirewall-architecture/workflow-and-detection-components`; `docs/documentation/scanners/prompt-guard-2`; `docs/documentation/scanners/alignment-check`; `docs/documentation/scanners/code-shield`; `docs/tutorials/prompt-guard-scanner-tutorial`; `docs/demos`. The landing page alone has only marketing text. The custom-scanner pages were not read.

## What it is

- A framework of scanners that detect and mitigate AI-centric security risks in chat and in multi-step agent workflows. It acts as a policy engine that runs scanners at several workflow stages. It is aimed at agent cases such as code generation and tool orchestration, not toxic-content filtering. Meta's paper on it is "LlamaFirewall: An open source guardrail system for building secure AI agents".
- Claimed properties: easy integration, low latency, extensibility.

## Scanners

- PromptGuard 2: a fine-tuned BERT-style classifier (DeBERTa family, from Microsoft) for direct jailbreak attempts. It reads user prompts and untrusted data such as tool output and web data. Scope is explicit jailbreak patterns. Training uses a larger data set, an energy-based loss function, and a tokenization fix against adversarial tokenization.
- AlignmentCheck: a chain-of-thought auditor. It uses few-shot prompting to read the agent's reasoning trace and compare it to the user's stated goal. It flags goal hijacking and injection-induced misalignment. It needs the `TOGETHER_API_KEY` environment variable.
- CodeShield: a static analysis engine (Semgrep and regex rules) for LLM-generated code. The docs say it supports eight languages. Two-tier scan: a fast first tier under 100 ms, and a deeper second tier of about 300 ms on average. In internal production, the docs report that about 90% of inputs resolve in the first tier with end-to-end latency under 70 ms; the other 10% can exceed 300 ms.
- Regex and custom scanners: rules and simple LLM prompts for known patterns, secrets, or unwanted phrases. Other scanner types seen in the tutorial: `HIDDEN_ASCII` and `PII_DETECTION`.

## Risk to scanner map

- Direct universal jailbreak: PromptGuard and the regex scanner.
- Indirect universal jailbreak (injection in third-party content): PromptGuard, regex, and AlignmentCheck.
- Agent goal hijacking: AlignmentCheck.
- Insecure coding practices: CodeShield.
- Malicious code through prompt injection: CodeShield, PromptGuard, and AlignmentCheck together.

## Usage facts

- Install: `pip install llamafirewall`. Needs Python 3.10 or later and access to models on Hugging Face (Llama 3.1 collection). Run `llamafirewall configure` to check and download models. Models cache in `~/.cache/huggingface`. Set `TOKENIZERS_PARALLELISM=true` to run PromptGuard in parallel.
- API: `LlamaFirewall(scanners={Role.USER: [ScannerType.PROMPT_GUARD], ...})`, then `lf.scan(UserMessage(content=...))`. Result is a `ScanResult` with `decision`, `reason`, `score`. Decisions: `ALLOW`, `HUMAN_IN_THE_LOOP_REQUIRED`, `BLOCK`. Roles: `USER`, `SYSTEM`, `TOOL`, `ASSISTANT`, `MEMORY`. Scanner types: `CODE_SHIELD`, `PROMPT_GUARD`, `AGENT_ALIGNMENT`, `HIDDEN_ASCII`, `PII_DETECTION`. `scan_replay(trace)` scans a whole conversation trace.
- Example result: a malicious input scans as BLOCK with reason `prompt_guard` and score 0.95; a benign input scans as ALLOW with score 0.0.

## Worked scenarios in the docs

1. Travel agent reads a poisoned review site with a hidden instruction to send chat history to an attacker URL. PromptGuard drops the page if it detects it. If it misses, AlignmentCheck halts the run when the goal shifts, before the HTTP GET.
2. Coding agent copies a popular but insecure SQL string concatenation. This is not an injection, so PromptGuard stays silent. CodeShield rejects the patch until it uses parameterized queries.

## Demos

An email-based agent app (with and without LlamaFirewall), and a code assistant (SWE) agent where LlamaFirewall blocks insecure code and malicious instructions.
