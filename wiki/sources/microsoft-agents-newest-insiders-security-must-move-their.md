---
title: "Agents are your newest insiders. Security must move at their speed."
type: source
created: 2026-12-16
updated: 2026-12-21
author: Nadim Abdo
date: 2026-10-19
source_url: https://www.microsoft.com/en-us/security/blog/2026/10/19/agents-are-your-newest-insiders-security-must-move-at-their-speed/
source_path: raw/microsoft-agents-newest-insiders-security-must-move-their.md
source_id: S132
publisher: Microsoft Security Blog
evidence: vendor-claim
tags: [microsoft, agent-identity, least-privilege, conditional-access, containment, insider-risk]
---

# Agents are your newest insiders. Security must move at their speed.

> A Microsoft executive post that treats AI agents as insiders and describes a model of identity, containment, and adaptive risk control, built around Microsoft products.

## Summary

The post argues that agents carry insider risk because they hold access, can be manipulated or compromised, and run at machine speed. Its core design rule is that the model must never be its own security authority. Controls must sit outside the model. The post groups the work into four responsibilities: know every agent, contain what it can do before it acts, protect what is in its path, and adapt protection as risk changes. It then introduces Microsoft features for each: agent discovery (60 local agent types, including Claude Code, Codex, and GitHub Copilot), Entra Agent ID, the MXC sandbox, Dynamic Permissions, Dynamic Agent Risk, Dynamic Conditional Access, and Guardian Agents. Microsoft reports these. The post gives no measurements.

## Key points

- Microsoft states the principle: surround non-deterministic intelligence with deterministic controls, independent evidence, and containment boundaries.
- Discovery covers 60 supported local agents, including Claude Code, OpenAI Codex, and GitHub Copilot, brought into one registry.
- Each agent should have its own identity, not its user's. Entra Agent ID adds identity types for local and unknown agents.
- Agents should start with no permissions and receive task-scoped, time-bound authority. Organization policy blocks an agent from getting authority its user lacks.
- Runtime containment: sandboxes such as MXC give an enforcement point outside the agent's reach.
- The action space should be mediated. Controls must look at content sensitivity and provenance, not only at destinations.
- Responses to rising risk are graduated: read-only, narrower resources, human approval, isolate, stop.
- Model reasoning signals can inform risk, but "the model cannot be its own security boundary".
- The post is product-led and gives no test results.

## Practical takeaways

- Keep an inventory of every coding agent in use (Claude Code, Codex, Copilot, Gemini CLI), with an owner for each.
- Give each agent its own credentials, separate from the developer's. Scope them to one task or repository and make them short-lived.
- Put enforcement outside the model: sandbox, egress rules, permission rules, and CI gates, not prompt text.
- Use graduated responses in your runbooks: first cut write access and network, then stop the run.
- Require a human approval step for consequential actions, such as production deploys and secret changes.
- Treat product claims here as Microsoft reports, and test them before you buy.

## Entities

[[microsoft]], [[claude-code]], [[codex]], [[github]], [[openai]], [[anthropic]].

## Concepts

[[agent-identity-and-credentials]], [[agent-permissions-and-approvals]], [[agent-sandboxing]], [[coding-agent-security]], [[prompt-injection]], [[incident-response]].

## Notable claims & data

- 35 additional local agent types, 60 supported in total. Microsoft reports hundreds of thousands of agents running internally.
- The post cites Nadella: the best system is the one designed to trust the model least.
- Time scope: Dynamic Permissions, Dynamic Agent Risk, and Dynamic Conditional Access are described as introduced in October 2026. Microsoft Perception was later announced as generally available.

## Connections

- Agrees with [[owasp-securing-agentic-applications-v2]] on agent identity, narrowing scope, and enforcement outside the model.
- Same layered view as [[anthropic-choose-permission-mode]] (modes decide asking, sandbox decides reach).
