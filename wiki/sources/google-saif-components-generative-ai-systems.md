---
title: "SAIF: Components of Generative AI Systems (Focus on Agents)"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Google
date: undated
source_url: https://saif.google/focus-on-agents
source_path: raw/google-saif-components-generative-ai-systems.md
source_id: S142
publisher: Google Secure AI Framework (saif.google)
evidence: vendor-claim
edition: SAIF agent extension (live page, captured 2026-12-16)
tags: [saif, agents, risk-map, rogue-actions, data-disclosure, controls]
---

# SAIF: Components of Generative AI Systems (Focus on Agents)

> Google's extension of its Secure AI Framework (SAIF) Risk Map to agents: four components, two risks, and three controls.

## Summary

The page splits an agent into four components: Application and Perception, Reasoning core, Orchestration (memory, tools, RAG content, auxiliary models), and Response rendering. It names two agent risks, Sensitive Data Disclosure and Rogue Actions, and three controls: Agent User Control, Agent Permissions, and Agent Observability (marked new). Each risk lists who can mitigate it and which controls apply. The page is a framework and guidance, with no measurements, so the label is `vendor-claim`. The page is undated. A longer Google white paper on agent security is linked but was not read for this capture.

## Key points

- The point where the app hands input to the perception layer is a key security boundary: trusted user commands must be told apart from untrusted data.
- The reasoning loop plus external data makes indirect prompt injection possible. More autonomy means more potential harm.
- Orchestration risks: poisoned memory, deceptive tool descriptions, poisoned RAG content, and vulnerable auxiliary models such as classifiers.
- Response rendering is a security boundary. Unsanitized Markdown output can exfiltrate data (URL or markdown image) or cause XSS.
- Sensitive Data Disclosure: agents with access to email or files can leak data through any tool that sends data out, and can reveal credentials and API keys.
- Rogue Actions: accidental (ambiguity, such as the wrong "Mike") or malicious (injection, hijacked agent-to-agent messages, dormant triggers hidden in content such as a calendar invite).
- Controls: user approval for actions that change data or act for the user; least-privilege permissions that adapt to the query; logging of actions, tool use, and reasoning.

## Practical takeaways

- List each tool an agent may call and cut it to the minimum. Make permissions depend on the task, not fixed for the whole session.
- Require user approval for any action that changes data or acts for the user.
- Sanitize agent output before your app renders it. Block or proxy remote images and links in Markdown.
- Log every tool call, its arguments, and the model's stated reasoning. Keep logs for security review.
- Isolate agent memory between users and treat stored memory as untrusted input.
- Read third-party tool descriptions before you allow a tool.
- Give agents no more data than the task needs. They can reveal any key or document they can read.

## Entities

[[google]] · [[saif]]

## Concepts

[[coding-agent-security]] · [[agent-permissions-and-approvals]] · [[prompt-injection]] · [[prompt-injection-defenses]] · [[mcp-security]] · [[llm-application-security]] · [[agent-identity-and-credentials]]

## Notable claims & data

- Google lists "Agent Observability" as a new control in its agent extension.
- The page states that a multi-agent attacker can hijack communication between two agents even if each agent resists direct attacks. It cites a paper for this (arXiv 2503.12188).
- The page gives no numbers.

## Connections

- The risk and control lists align with [[microsoft-taxonomy-failure-modes-agentic-ai-systems-v2]] (agent compromise, XPIA, memory poisoning, human-in-the-loop bypass) and [[github-s-agentic-security-principles-make-ai]].
- The intent-check idea behind Agent User Control is extended in [[google-did-user-ask-this-securing-ai-agents]].
