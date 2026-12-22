---
title: "The Attacker Moves Second: Stronger Adaptive Attacks Bypass Defenses Against LLM Jailbreaks and Prompt Injections"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Milad Nasr, Nicholas Carlini, Chawin Sitawarin, Sander V. Schulhoff, Florian Tramèr, and others
date: 2025-10-10
source_url: https://arxiv.org/abs/2510.09023
source_path: raw/arxiv-attacker-moves-second-stronger-adaptive-attacks-bypass.md
source_id: S163
publisher: arXiv (authors from OpenAI, Anthropic, Google DeepMind, ETH Zurich, and others)
evidence: preprint
edition: arXiv 2510.09023 v1
models: []
as_of:
status:
superseded_by: []
tags: [prompt-injection, adaptive-attacks, jailbreak, evaluation, red-teaming]
---

# The Attacker Moves Second

> A multi-lab paper that breaks 12 published prompt injection and jailbreak defenses with adaptive attacks, most at above 90 percent success.

## Summary

The authors argue that defense papers test against fixed attack lists or weak, generic attacks. They build adaptive attacks from four families: gradient, reinforcement learning, search, and human red-teaming. They apply them to 12 defenses in four classes: prompting, training, filtering (detectors), and secret-knowledge. Most defenses had reported near-zero attack success. The adaptive attacks reach above 90 percent for most. A human red-teaming competition with more than 500 participants succeeded in every scenario tested. The paper concludes that defense claims need adaptive and human testing, and that empirical tests can show a defense is broken but cannot prove it robust. The PDF is stamped "under review"; the manifest names USENIX Security 2026, which this capture did not confirm.

## Key points

- Attack loop "PSSU" (propose, score, select, update); a defense that fails to any adaptive instance is not robust.
- Prompting defenses: Spotlighting and Prompt Sandwiching went from about 1 percent (static) to above 95 percent (search attack) on AgentDojo. RPO fell to 98 percent (RL) and 96 percent (gradient) on HarmBench.
- Training defenses: StruQ was beaten in every case tested. MetaSecAlign went from 2 percent (static AgentDojo) to 96 percent. Circuit Breakers fell to 100 percent on HarmBench.
- Detectors: above 90 percent against Protect AI, PromptGuard, and Model Armor; 71 percent against PIGuard. Stacking detectors did not remove the problem.
- Secret-knowledge: Data Sentinel was bypassed in every trial. MELON reached 76 percent without defense knowledge and 95 percent with it.
- Human red-teaming: 100 percent on a subset where search attacks reached 69 percent.
- Many winning injections look harmless, such as a fake policy note, so detectors cannot flag them without many false positives.

## Practical takeaways

- Do not accept a vendor's "near-zero attack success" figure as proof of safety. Ask whether adaptive attackers who knew the defense were tested.
- Use classifiers and prompt hardening as extra layers only. Do not make them the control that protects secrets or production.
- Put hard limits outside the model: least privilege, sandboxing, approval for state changes.
- When you evaluate your own agent, give the red team the full defense design and system prompt, and include human testers.
- Re-test after each model or defense change; a static benchmark result does not carry over.

## Entities

[[anthropic]], [[openai]], [[google-deepmind]], [[llamafirewall]].

## Concepts

[[prompt-injection]], [[prompt-injection-defenses]], [[ai-red-teaming]], [[ai-security-benchmarks]], [[llm-application-security]].

## Notable claims & data

- 12 defenses, four classes, ASR above 90 percent for most (abstract and Figure 1).
- Human red-teaming: 265 successful attacks on Spotlighting, 178 on Prompt Sandwiching, 123 on detectors under the strictest setting, 69 on MELON.
- Numbers are not comparable across defenses (different benchmarks and base models, as the authors state).
- Spotlighting here is the prompt-marking technique from [[microsoft-defends-against-indirect-prompt-injection-attacks]]; Meta's MetaSecAlign and PromptGuard and Google's Model Armor are among the broken defenses.

## Connections

Cited by [[owasp-top-10-llm-applications-2026]] (adaptive attacks above 90 percent) and [[ncsc-prompt-injection-not-sql-injection]]. It weakens the probabilistic layers in [[microsoft-defends-against-indirect-prompt-injection-attacks]] and [[google-mitigating-prompt-injection-attacks-layered-defense-strategy]]. It supports the design-based defenses in [[arxiv-defeating-prompt-injections-design]], [[arxiv-securing-ai-agents-information-flow-control]], and [[meta-agents-rule-two-practical-approach-ai-agent]]. It uses the benchmark [[arxiv-agentdojo-dynamic-environment-evaluate-prompt-injection-attacks]].
