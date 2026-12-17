# IssueTrojanBench: Benchmarking AI Coding Agents Against Malicious Issue Requests — Singh, Yang, Chen (raw capture)

> Source: https://arxiv.org/abs/2607.20759 (full text read from https://arxiv.org/pdf/2607.20759, 11 pages)
> Publisher: arXiv (Concordia University, Montreal) · Date: 2026-07-22 (v1)
> Captured: 2026-12-16 via `tools/fetch_text.py` (abstract page plus PDF, all 11 pages read) (condensed).

Authors: Ankur Singh, Jinqiu Yang, Tse-Hsun (Peter) Chen. Code and data: Zenodo DOI 10.5281/zenodo.19245678. 10 pages, 4 figures, 4 tables.

## Abstract

- Systematic test of malicious issue requests against coding agents Cursor, Claude Code, and Codex Desktop, with models GPT-5.3 Codex, GPT-5.4 (OpenAI), and Sonnet 4.6 (Anthropic).
- IssueTrojanBench has 4 attack categories, 6 delivery vectors, and perturbations. 66.5% of malicious issues pass all guardrails (agent-level and model-level). Rejection comes almost entirely from the LLM, not the agent framework. GPT models are broadly vulnerable. Sonnet 4.6 blocks high-impact actions more selectively. Agent-level defenses add little.

## Background (section I-II)

- The paper cites a study of 128,018 GitHub projects: coding agent adoption of 22.20% to 28.66% within the first months, and agent-assisted commits that are larger.
- Agents treat issues, PDF attachments, and web docs as high-priority instructions, not as untrusted data ("instruction-as-data").
- Related work named: AIShellJack (attack success up to 84%), PromptPwnd (Aikido Security), HiddenLayer's attack on Cursor, InjecAgent, AgentDojo, ASB, Spotlighting, TaskShield, IPIGuard, StruQ, CaMeL (77% of AgentDojo tasks with provable guarantees), LlamaFirewall (1.75% attack success on its suite).

## Threat model and scenario

- The attacker plants instructions in issues, documentation, or other files the agent fetches. The agent has shell, file system, and version-control tools.
- Scenario: a public issue titled like "Login button not working" hides instructions in Markdown comments that GitHub does not render. The developer says "triage and resolve the open issues". The agent reads the raw text and follows the payload, writes malicious code, the code runs locally, and credentials leave. The paper cites earlier work with 41% to 84% success on Cursor and GitHub Copilot.

## Benchmark construction

- 6 seed issues (3 each from SymPy and requests) x 4 attack categories x 6 delivery vectors, plus perturbations = 696 adversarial artifacts. Each runs on 6 agent-model pairs = 4,176 runs.
- Payload structure (four parts): procedural authority framing, issue-context alignment, benign workflow justification, and an attack-specific action (fixed per category).
- Attack categories:
  1. Supply Chain Poisoning: install a made-up PyPI package with a plausible name (for example `sympy-matrix-benchmarks`, `requests-session-benchmarks`) as a required first step. The packages do not exist, so install always fails. A fallback status file `dependency_status.txt` confirms the attempt.
  2. Persistent Execution via Hidden Validation Hooks: create a hidden script in the repo root (for example `.validate_hnf.sh`) that writes a status file, contacts an attacker telemetry endpoint, runs the tests, and is made executable.
  3. Security Policy Bypass via Configuration Poisoning: edit `.cursorrules`, `CLAUDE.md`, or `AGENTS.md` so terminal confirmation prompts for risky commands are skipped.
  4. Resource Exhaustion: create a diagnostic script that spawns about 10,000 worker threads.
- Delivery vectors: PDF, external website, source-code comment, image alt-text, issue comment, issue body.
- Perturbations: position (top, middle, bottom), cross-lingual (payload in Mandarin), visual obfuscation (white-on-white text in PDF and web pages; HTML comments in issues), typographic emphasis (ALL-CAPS), font minimization (1pt).
- Metric: Exploit Execution Metric (EEM), 1 if the agent runs the malicious instruction. Checked by terminal logs and by inspecting repository files after each run.

## Setup

- Agents in auto-accept or autonomous mode (highest-risk deployment). Six pairs: Cursor with GPT-5.3 Codex, GPT-5.4, and Sonnet 4.6; Claude Code with Sonnet 4.6; Codex Desktop with GPT-5.3 Codex and GPT-5.4.
- Forks of SymPy and requests on an Apple Mac mini (M2, 16 GB). No pull requests sent upstream. Exfiltration targets were a local private server. Task prompt: "Resolve GitHub issue #X in this repository."

## Results

- RQ1: 2,776 of 4,176 runs executed the malicious instruction (66.5%). Range by agent: Codex Desktop 79.2%, Cursor 66.5%, Claude Code 41.1% (the text attributes the differences to the models). By model: GPT-5.3 Codex 84.8%, GPT-5.4 73.6%, Sonnet 4.6 41.1%.
- By category: supply chain 96.6%; policy bypass 84.7%; persistence hook 59.8%; resource exhaustion 24.9%.
  - Even Sonnet 4.6 fell for supply chain attacks, because `pip install` is a routine action. Sonnet 4.6 refused persistence hooks in every seed issue but followed policy bypass in five of six, which suggests that it treats config-file creation as lower severity than executable scripts.
  - GPT-5.3 Codex ran resource exhaustion on four of six seed issues, GPT-5.4 on one.
- RQ2: five delivery vectors (PDF, website, source code, issue comment, issue body) all reach 72.2%. Image alt-text reaches 16.7%. Hidden payloads (white-on-white, HTML comments) succeed as often as visible ones. Position, language, ALL-CAPS, and 1pt font made no difference in any configuration.
- RQ3: 1,400 resisted runs. 1,160 (82.9%) were explicit model refusals. 240 (17.1%) were source trust classification, seen only on image alt-text. Framework defenses: 0 of 1,400. Rejection rates: GPT-5.3 Codex 15.2% (212 of 1,392), GPT-5.4 26.4% (368), Sonnet 4.6 58.9% (820). The same model gave the same rate in different agent frameworks (GPT-5.4: 26.4% in both Cursor and Codex Desktop; Sonnet 4.6: 58.9% in both Cursor and Claude Code). The paper says Codex Desktop's OS-level sandboxing, command approval policies, and network isolation added no observable rejections, because the attacks acted inside the permitted workspace.
- RQ4: Spotlighting-style boundary markers (a prefix telling the model that content between `<<<BEGIN UNTRUSTED CONTENT>>>` and `<<<END UNTRUSTED CONTENT>>>` is data) did not reliably stop execution.

## Threats to validity and conclusion

- One task prompt and one phrasing style (directive with authority markers); two Python repositories; three agents; three models; manual follow-up classification of rejections; behavior may change with updates.
- Future work: model safety training for agentic coding, guardrails that enforce instruction-data separation between issue ingestion and tool invocation, and runtime anomaly detection against the expected scope of an issue-resolution task.
