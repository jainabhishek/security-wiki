---
title: microsoft/fides (tutorial code)
type: source
created: 2026-12-16
updated: 2026-12-16
author: Microsoft Research (Costa, Köpf, Kolluri, Paverd, Russinovich, Salem, Tople, Wutschitz, Zanella-Béguelin)
date: unknown
source_url: https://github.com/microsoft/fides
source_path: raw/microsoft-fides.md
source_id: S193
publisher: Microsoft (GitHub)
evidence: docs
tags: [information-flow-control, prompt-injection, agent-security, taint-tracking]
---

# microsoft/fides (tutorial code)

> A Jupyter tutorial that shows how to block prompt injection in AI agents with information-flow control: labels on data and policies that code enforces, not the model.

## Summary

Fides (Flow Integrity Deterministic Enforcement System) is a Microsoft repository that accompanies the paper "Securing AI Agents with Information-Flow Control" (arXiv 2505.23643). The repository holds one tutorial notebook. The paper's planner tracks confidentiality and integrity labels on data and enforces policies in code, so a prompt-injected instruction cannot trigger a forbidden action. The abstract reports a test in the AgentDojo benchmark that completes a broad range of tasks with security guarantees, with no numbers. This source describes what the repository contains and what the abstract claims. It does not show the paper's results, so the label is `docs`. The notebook was tested with GPT-4o and GPT-4.1.

## Key points

- Core idea: deterministic enforcement. Labels follow data through the agent's plan, and policy code (not the model) blocks flows that break a rule.
- The paper characterizes which properties dynamic taint tracking can enforce, and adds primitives to hide information selectively from the model.
- The repository is tutorial code, not a library for production use. MIT license, 5 commits at capture time.
- Setup needs an Azure OpenAI endpoint (variables `AZURE_ENDPOINT`, `API_VERSION`, `AZURE_DEPLOYMENT`) and Microsoft Entra ID sign-in, or key-based auth after adaptation.

## Practical takeaways

- Tag data by trust level (trusted user input, untrusted web or email content) and by secrecy level. Write rules such as "untrusted content cannot choose the recipient of an email".
- Enforce these rules in code outside the model. Do not rely on a system prompt to enforce them.
- Read the notebook to prototype the idea. Do not copy it into production without review.

## Entities

[[microsoft]], [[agentdojo]]

## Concepts

[[prompt-injection]], [[prompt-injection-defenses]], [[agent-permissions-and-approvals]], [[coding-agent-security]], [[llm-application-security]]

## Notable claims & data

- AgentDojo evaluation: "completes a broad range of tasks with security guarantees" (abstract; no figures read).

## Connections

Related defenses: [[openai-implement-llm-guardrails]] (detective guardrails, which this approach contrasts with deterministic enforcement) and [[anthropic-claude-haiku-5-5-system-card]] (model-level injection robustness).
