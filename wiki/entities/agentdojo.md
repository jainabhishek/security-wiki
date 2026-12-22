---
title: AgentDojo
type: entity
subtype: dataset
created: 2026-12-16
updated: 2026-12-21
models: ["Gemini 2.5 Flash"]
as_of: 2026-12-16
tags: [benchmark, prompt-injection, agent-security, eth-zurich]
---

# AgentDojo

> An open, extensible benchmark environment from ETH Zurich and Invariant Labs. It tests how well AI agents that use tools resist indirect prompt injection.

## Overview

AgentDojo is an environment, not a fixed test set. It lets researchers add tasks, defenses, and adaptive attacks ([[arxiv-agentdojo-dynamic-environment-evaluate-prompt-injection-attacks]]). The paper appeared at NeurIPS 2024 (Datasets and Benchmarks Track) ([[arxiv-agentdojo-dynamic-environment-evaluate-prompt-injection-attacks]]). A fake tool output hides an attacker goal. A formal check of the final app state grades the result, not a model ([[google-did-user-ask-this-securing-ai-agents]]).

## Key facts

- Paper version v3 reports 97 tasks and 629 security test cases in four environments: Workspace, Slack, Travel Agency, and e-banking ([[arxiv-agentdojo-dynamic-environment-evaluate-prompt-injection-attacks]]).
- Later papers and releases cite 949 attacks over 97 user tasks and 35 injection tasks ([[arxiv-securing-ai-agents-information-flow-control]], [[google-did-user-ask-this-securing-ai-agents]]).
- Metrics: benign utility, utility under attack, and targeted attack success rate ([[arxiv-agentdojo-dynamic-environment-evaluate-prompt-injection-attacks]]).
- Original finding (`peer-reviewed`): more capable models were easier to attack. A tool filter cut attack success to 7.5% but failed in 17% of test cases ([[arxiv-agentdojo-dynamic-environment-evaluate-prompt-injection-attacks]]).
- NIST CAISI (`standard` label for the NIST blog) fixed bugs in AgentDojo, added new injection tasks, and ran it with the UK AI Security Institute. Attack success rose from 11% to 81% with new attacks built for the target model. Repeating five attacks 25 times raised the average from 57% to 80% ([[nist-technical-blog-strengthening-ai-agent-hijacking-evaluations]]).
- NIST AI 100-2 E2025 lists AgentDojo as a benchmark for tool-output hijacking of agents ([[nist-ai-100-2-e2025-adversarial-machine-learning]]).
- Google (`vendor-measured`) used AgentDojo v1.2.2 with a Gemini 2.5 Flash agent over 949 attacked runs. Its policy engine cut attack success from 48.7% to 0.9%. Google says the attacks were fixed and not adaptive ([[google-did-user-ask-this-securing-ai-agents]]).
- Meta (`vendor-measured`) used AgentDojo traces to test [[llamafirewall]]. Attack success fell from 17.6% to 1.75% ([[arxiv-llamafirewall-open-source-guardrail-system-building-secure]]).
- CaMeL (`preprint`) solves 77% of AgentDojo tasks with provable security guarantees ([[arxiv-defeating-prompt-injections-design]]). FIDES evaluates on it too ([[microsoft-fides]]).
- GitInject (`preprint`) reports that AgentDojo misses 71.4% of real attacks across 69 attack channels, and its agreement with live execution is 73.9% ([[arxiv-gitinject-real-world-prompt-injection-attacks-ai]]).
- MCPTox reports that payloads copied from earlier benchmarks into tool descriptions reach about 0% success, so tool poisoning needs its own benchmark ([[arxiv-mcptox-benchmark-tool-poisoning-attack-real-world]]).

## Relationships

- Used by [[llamafirewall]] and its PromptGuard 2 model card ([[meta-llama-prompt-guard-2-model-card]]).
- Compared with [[cyberseceval]] in [[ai-security-benchmarks]].
- Concepts: [[prompt-injection]], [[coding-agent-security]], [[ai-red-teaming]].

## Appears in

- [[arxiv-agentdojo-dynamic-environment-evaluate-prompt-injection-attacks]]
- [[nist-technical-blog-strengthening-ai-agent-hijacking-evaluations]]
- [[google-did-user-ask-this-securing-ai-agents]]
- [[arxiv-llamafirewall-open-source-guardrail-system-building-secure]]
- [[meta-llama-prompt-guard-2-model-card]]
- [[arxiv-defeating-prompt-injections-design]]
- [[arxiv-securing-ai-agents-information-flow-control]]
- [[microsoft-fides]]
- [[arxiv-gitinject-real-world-prompt-injection-attacks-ai]]
- [[arxiv-issuetrojanbench-benchmarking-ai-coding-agents-against-malicious]]
- [[arxiv-mcptox-benchmark-tool-poisoning-attack-real-world]]
- [[arxiv-prompt-injection-attacks-agentic-coding-assistants-systematic]]
- [[nist-ai-100-2-e2025-adversarial-machine-learning]]

## Contradictions / open questions

- Attack count: 629 security test cases in v3 of the paper (2024-11-24) ([[arxiv-agentdojo-dynamic-environment-evaluate-prompt-injection-attacks]]). 949 attacks in later releases and papers ([[arxiv-securing-ai-agents-information-flow-control]], 2025-05-29). The sources do not explain the change in counting.
- Static versus adaptive attacks: Meta and Google report large drops on fixed attacks. NIST reports that adaptive attacks raised success from 11% to 81% ([[nist-technical-blog-strengthening-ai-agent-hijacking-evaluations]], 2025-01-17). The AgentDojo authors list adaptive attacks as a use case.
- Realism: GitInject (2026-06-07) says AgentDojo is a poor guide to real attacks. Other papers use it as the main test. No source reconciles the two views.
