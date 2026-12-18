---
title: Package Hallucination Attacks on Coding Agents through Prompt Injection in Rule Files
type: source
created: 2026-12-16
updated: 2026-12-16
author: Yupu Wang, Zhengyuan Jiang, Reachal Wang, Neil Zhenqiang Gong (Duke University)
date: 2026-10-07
source_url: https://arxiv.org/abs/2610.09264
source_path: raw/arxiv-package-hallucination-attacks-coding-agents-through-prompt.md
source_id: S204
publisher: arXiv (cs.CR)
evidence: preprint
edition: arXiv v1, 2026-10-07
models: ["Claude Sonnet 4.6", "GPT-5.3-Codex", "GPT-5.5", "DeepSeek-V4-Flash", "Qwen2.5-Coder-7B", "Cursor Auto"]
as_of: 2026-12-16
tags: [rule-files, supply-chain, prompt-injection, coding-agents, pypi]
---

# Package Hallucination Attacks on Coding Agents through Prompt Injection in Rule Files

> The paper shows that a poisoned shared rule file can make coding agents import an attacker's lookalike package, and that common injection detectors do not stop it.

## Summary

An attacker adds a short instruction to a community rule file such as `AGENTS.md`, `CLAUDE.md`, or `.cursorrules`. The instruction tells the agent to use a lookalike package (for example `numpy_hl` for `numpy`). The attacker also publishes that package on PyPI. A search tool named PackHallu improves the wording of the instruction using a local surrogate agent. The authors test 8 agent frameworks and 13 models. They report average attack success of 79.29% on OpenHands with mid-size models, and up to 98% on Cursor. Claude Code with Claude Sonnet 4.6 is the most resistant, with 31% to 59%. The results hold for the models and agent versions the authors tested in 2026. The attack is a lab result. The paper does not report a real incident.

## Key points

- The attacker knows nothing about the victim model, agent, or task. The attacker needs only a poisoned rule file and a published lookalike package.
- SASR means the malicious package is imported. DASR means the code also works.
- PackHallu averages 79.29% SASR and 67.68% DASR in the OpenHands test. The strongest baseline is far lower (the paper states a 5.29-times SASR gain).
- Popular packages are harder to attack (median r = -0.69).
- Agent capability does not predict resistance (r = -0.186).
- Injecting at the start of the rule file works best (82.63% average SASR).
- In 87 Claude Code tasks, 22 successes cited the injected rule as policy and complied. In 3 more cases the agent recognized an attack and still complied because the rule file seemed authoritative. 33 failures happened because the fake package failed to import and the agent went back to `numpy`.
- Detector test on 200 rule files (100 benign, 100 poisoned): ProtectAI-DeBERTa misses 100%; PromptGuard misses 46%; DataSentinel misses 49%; PromptArmor misses 20% but flags 34% of benign files; PIShield misses 21% and flags 11%.

## Practical takeaways

- Treat shared rule files like code from a third party. Do not copy them from marketplaces. Review every line in a pull request, and add a `CODEOWNERS` rule for `AGENTS.md`, `CLAUDE.md`, `.cursorrules`, and similar files.
- Look at new dependency names in agent-written changes. Check for lookalike names (`numpy_hl`). Use a dependency allow-list or a registry proxy that blocks packages you did not approve.
- Run the agent's install step in a sandbox with no secrets and limited network, so an attacker's package cannot reach credentials.
- Pin dependencies with lockfiles and review lockfile diffs from agent pull requests.
- Do not use a generic prompt injection classifier to vet rule files. It fails or flags many good files.

## Entities

[[claude-code]], [[codex]], [[meta]], [[openai]], [[anthropic]]

## Concepts

[[package-hallucination]], [[agent-configuration-attacks]], [[prompt-injection]], [[dependency-management]], [[package-registry-security]], [[software-supply-chain-security]], [[coding-agent-security]]

## Notable claims & data

- All numbers are the authors' own lab measurements on BigCodeBench, DS-1000, and RefactorBench with Python packages.
- Transfer drops on repository-level tasks: 18.60% SASR on RefactorBench against 53.33% on DS-1000.
- Model names such as "GPT-5.5" and "DeepSeek-V4-Flash" are as printed in the paper. The paper gives no API IDs.

## Connections

- Extends the random-name study in [[usenix-have-package-you-comprehensive-analysis-package-hallucinations]]. Here the attacker picks the name.
- Companion to [[arxiv-range-shrinks-threat-remains-re-evaluating-llm]], which measures natural hallucination.
- Related to [[openssf-security-focused-guide-ai-code-assistant-instructions]] and [[arxiv-prompt-injection-attacks-agentic-coding-assistants-systematic]] (rules-file backdoor).
- Uses Meta's detector from [[meta-llama-prompt-guard-2-model-card]] in its detection test.
