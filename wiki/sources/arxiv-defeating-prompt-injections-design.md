---
title: Defeating Prompt Injections by Design (CaMeL)
type: source
created: 2026-12-16
updated: 2026-12-16
author: Edoardo Debenedetti, Ilia Shumailov, Nicholas Carlini, Florian Tramèr, and others
date: 2025-06-24
source_url: https://arxiv.org/abs/2503.18813
source_path: raw/arxiv-defeating-prompt-injections-design.md
source_id: S166
publisher: Google, Google DeepMind, and ETH Zurich (arXiv)
evidence: preprint
edition: arXiv 2503.18813 v2
models: []
as_of:
status:
superseded_by: []
tags: [prompt-injection, camel, capabilities, dual-llm, information-flow]
---

# Defeating Prompt Injections by Design (CaMeL)

> CaMeL wraps an LLM agent in an interpreter that separates plan from data and checks policies at each tool call, and it solves 77 percent of AgentDojo tasks with enforced security.

## Summary

The paper proposes CaMeL, a system layer around an LLM agent. A privileged LLM turns the trusted user query into a program in a restricted Python subset. A custom interpreter runs the program, tracks where every value came from, and tags values with capabilities (provenance and allowed readers). A quarantined LLM, with no tools, parses untrusted data. Before each tool call, the interpreter runs policy functions and blocks, or asks the user, when a policy fails. No change to the model is needed. On AgentDojo, CaMeL solves 77 percent of tasks with enforced security, against 84 percent undefended. The authors state limits: side channels, user approval fatigue, policy upkeep, and a 2.7 to 2.8 times token cost. They also say prompt injection is not solved.

## Key points

- Two flows matter: the control flow (which tools run) and the data flow (which arguments they get). The Dual LLM pattern protects only the first. CaMeL protects both.
- Capabilities tag provenance (User, CaMeL, or a tool) and allowed readers for each value.
- Policies are Python functions that return Allowed or Denied with a reason.
- Security without policies: attacks on Gemini 2.5 Pro fall from 300 to 0 of 949. Remaining successes come from two tasks that are not injections.
- Utility depends on tool documentation and model strength: Claude Sonnet travel utility went 25, 55, 75 percent from version 3.5 to 3.7 to 4.
- A cheaper Q-LLM cost about 1 percent utility for about 12 percent lower cost.
- Median overhead: 2.82 times input tokens and 2.73 times output tokens.
- Weak spots: side channels (loop counts, exceptions, timing), plans that depend on untrusted data, and attacks that chain allowed blocks.
- Non-goals: wrong summaries, prompt-injection phishing, fully autonomous operation.

## Practical takeaways

- Split agents into a planner that sees only trusted input and a worker that reads untrusted content and has no tools.
- Track where each value came from, and block tool calls whose arguments come from untrusted sources and go to external recipients, unless a person approves.
- Write tool policies in code. Example: a payment or email tool requires the recipient to come from the user, not from fetched content.
- Document tool output formats clearly, since a planner that cannot see output structure fails tasks.
- Budget for added tokens and for approval prompts. Too many prompts cause blind approval.
- This is research code (`google-research/camel-prompt-injection`). Treat it as a pattern to copy, not as a drop-in product.

## Entities

[[google]], [[google-deepmind]].

## Concepts

[[prompt-injection-defenses]], [[prompt-injection]], [[agent-permissions-and-approvals]], [[agent-identity-and-credentials]], [[coding-agent-security]].

## Notable claims & data

- 77 percent of tasks solved with enforced security, against 84 percent undefended (abstract). The authors call this "provable"; the proof covers the CaMeL design on AgentDojo's tasks and policies, not the Python interpreter code, which they list as future work for formal verification.
- Evaluation covers AgentDojo suites Workspace, Banking, Slack, and Travel, with 949 attacks in the security runs.
- Model IDs in the evaluation are listed in the capture. The design is model-agnostic, so this page does not set `models:`.

## Connections

Cited by [[ncsc-prompt-injection-not-sql-injection]] and [[owasp-top-10-llm-applications-2026]]. Related: [[arxiv-securing-ai-agents-information-flow-control]] (FIDES, Microsoft's information-flow approach), [[meta-agents-rule-two-practical-approach-ai-agent]] (a simpler rule). Evaluated on [[arxiv-agentdojo-dynamic-environment-evaluate-prompt-injection-attacks]]. Spotlighting and prompt sandwiching, its baselines, fall to adaptive attacks in [[arxiv-attacker-moves-second-stronger-adaptive-attacks-bypass]].
