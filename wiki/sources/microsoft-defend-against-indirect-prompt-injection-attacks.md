---
title: Defend against indirect prompt injection attacks
type: source
created: 2026-12-16
updated: 2026-12-16
author: Microsoft
date: 2026-11-04
source_url: https://learn.microsoft.com/en-us/security/zero-trust/sfi/defend-indirect-prompt-injection
source_path: raw/microsoft-defend-against-indirect-prompt-injection-attacks.md
source_id: S173
publisher: Microsoft Learn (Secure Future Initiative guidance)
evidence: vendor-claim
edition: page last updated 2026-11-04
tags: [prompt-injection, defense-in-depth, spotlighting, information-flow-control, sfi]
---

# Defend against indirect prompt injection attacks

> A Microsoft Learn pattern page that lists ten layered defenses against indirect prompt injection and says to design as if some attacks will succeed.

## Summary

The page is part of Microsoft's Secure Future Initiative (SFI). It defines the problem (AI treats third-party content as commands), then lists ten mitigations in a defense-in-depth stack: prompt shields, spotlighting, plan drift detection, critic agents, tool chain analysis, security guardrails, information flow control (IFC), least privilege, short-lived privileges, and human in the loop. It names trade-offs (complexity, latency, false positives, cost). It gives no measurements, so the claim that layers "significantly reduce" risk is `vendor-claim`.

## Key points

- Core problem: the model cannot reliably tell the user's instructions from external content, so input validation alone fails.
- Ten layers: prompt shields; spotlighting (data marking and metaprompting); plan drift detection; critic agents; tool chain analysis; security guardrails inside skills; IFC with quarantined inference; least privilege; short-lived privileges (grant when needed, remove after each use); human in the loop for risky actions.
- Principle: "assume it will happen". Design for containment and recovery.
- Mix probabilistic defenses (shields, drift detection) and deterministic ones (IFC, privilege limits, human approval).
- Probabilistic defenses can block legitimate actions (false positives).
- Evaluate injection risk early, in UX design, prompt engineering, and architecture.

## Practical takeaways

- Write a threat model for each agent feature that reads untrusted content (email, web, issues, documents). Note which tools it can reach after reading.
- Give the agent the fewest tools, and grant powerful ones per task for a short time.
- Require human approval for risky or irreversible actions. Do not use a classifier as the only gate.
- Mark external content in prompts (delimiters or data marking) and keep it apart from instructions.
- Watch multi-step runs for plan drift: log each step and compare it with the original task.
- Block known risky tool sequences, such as "read secrets, then send network request".
- Plan for false positives: give users a way to approve a blocked action.

## Entities

[[microsoft]] · [[owasp]]

## Concepts

[[prompt-injection]] · [[prompt-injection-defenses]] · [[agent-permissions-and-approvals]] · [[coding-agent-security]] · [[llm-application-security]] · [[threat-modeling]] · [[owasp-llm-top-10]]

## Notable claims & data

- Microsoft says layered defenses "significantly reduce" exploit likelihood. The page gives no data.
- Linked research: Spotlighting (arXiv 2403.14720) and information flow control for agents (arXiv 2505.23643).
- The OWASP resource named is LLM01 Prompt Injection.

## Connections

- Updates the two controls (Prompt Shields, spotlighting) in [[microsoft-protecting-against-indirect-prompt-injection-attacks-mcp]] (2025) into a ten-layer pattern.
- Measured results for one action gate are in [[google-did-user-ask-this-securing-ai-agents]].
- The failure modes the layers target are in [[microsoft-taxonomy-failure-modes-agentic-ai-systems-v2]].
