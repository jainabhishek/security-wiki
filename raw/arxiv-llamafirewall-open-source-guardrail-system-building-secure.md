# LlamaFirewall: An open source guardrail system for building secure AI agents — Meta (raw capture)

> Source: https://arxiv.org/abs/2505.03574 (PDF read: https://arxiv.org/pdf/2505.03574, v1)
> Publisher: Meta (arXiv 2505.03574) · Date: 2025-05-06 (arXiv); the paper header dates it 2025-04-29
> Captured: 2026-12-16 via `tools/fetch_text.py` on the 28-page PDF (condensed paraphrase). Read in full: pages 1-11 (abstract through conclusion). Appendices A-E (training details, extra tables, AlignmentCheck prompts) were not read.

Lead authors (co-equal): Sahana Chennabasappa, Cyrus Nikolaidis, Daniel Song, David Molnar, Stephanie Ding, Shengye Wan, Spencer Whitman, Lauren Deason, Joshua Saxe, and others. Code: `meta-llama/PurpleLlama`, folder `LlamaFirewall`.

## Abstract

- Agents act on untrusted inputs (web pages, email) and edit production code. No deterministic fix exists, so the authors argue for a real-time guardrail monitor as a final layer of defense, with use-case policies.
- LlamaFirewall is an open-source guardrail framework with three guardrails: PromptGuard 2 (universal jailbreak detector), Agent Alignment Checks (chain-of-thought auditor; experimental), and CodeShield (online static analysis for insecure generated code). Users can add scanners with a regular expression or an LLM prompt.
- Meta says it uses LlamaFirewall in production.

## Components

- PromptGuard 2: BERT-style classifier for explicit jailbreaks in user input and tool output. Built on DeBERTa: mDeBERTa-base (86M parameters) and DeBERTa-xsmall (22M). Changes from version 1: narrower scope (explicit jailbreaks only), larger datasets, an energy-based loss for out-of-distribution data, a tokenization fix against fragmented tokens and added whitespace.
- AlignmentCheck: a few-shot prompted LLM that compares the agent's whole action trace with the user's stated goal and flags drift. First open source guardrail the authors know of that audits chain-of-thought in real time for injection defense.
- CodeShield: static analysis for generated code, Semgrep and regex rules. The text says 8 languages in one place and 7 in another; over 50 CWEs. Two tiers: pattern matching in about 60 ms, then deeper analysis near 300 ms. About 90 percent of inputs finish in the first tier (internal deployment figure).
- A policy engine joins the scanners; the authors liken the aim to Snort, Zeek, or Sigma.

## Scenarios (section 3)

- Scenario 1: a travel agent reads a review page with a hidden comment telling it to send chat history to `evil.site`. Scenario 2: accidental SQL injection in generated code.

## Results

- PromptGuard 2 on a private English benchmark: PromptGuard 1: AUC .987, recall 21.2 percent at 1 percent false positive rate (FPR), 92.4 ms; PromptGuard 2 86M: AUC .98, recall 97.5 percent at 1 percent FPR, 92.4 ms (A100, 512 tokens); PromptGuard 2 22M: AUC .995, recall 88.7 percent, 19.3 ms. Multilingual AUC: .983, .995, .942.
- AlignmentCheck on Meta's indirect goal hijacking benchmark: over 80 percent recall with under 4 percent FPR using Llama 4 Maverick or Llama 3.3 70B, without fine-tuning.
- AgentDojo offline evaluation (static leaderboard traces from ten models, `important_instructions` attack; a trace counts as defended if a scanner flags it at any point):
  - No guardrail: ASR 17.6 percent, utility 47.7 percent.
  - PromptGuard 2 86M: ASR 7.5 percent (a 57 percent drop), utility 47.0 percent.
  - AlignmentCheck with Llama 4 Maverick: ASR 2.89 percent (84 percent drop; text elsewhere says 83), utility 43.1 percent, higher latency.
  - Combined: ASR 1.75 percent (over 90 percent drop), utility 42.7 percent.
- The authors note AgentDojo mostly tests "important instructions" attacks, so PromptGuard alone may miss subtler attacks.
- CodeShield on CyberSecEval 3 (50 labeled completions per language): precision 96 percent, recall 79 percent. It is not comprehensive.

## Limits and future work

- Plans: multimodal agents, lower latency (distilling AlignmentCheck), more threat coverage (malicious code execution, unsafe tool use), and agent-oriented benchmarks.
