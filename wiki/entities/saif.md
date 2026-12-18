---
title: Google Secure AI Framework (SAIF)
type: entity
subtype: other
created: 2026-12-16
updated: 2026-12-16
tags: [saif, google, ai-security, agents, framework]
---

# Google Secure AI Framework (SAIF)

> Google's framework of AI risks and controls, extended in 2025 with an agent risk map.

## Overview

Google announced SAIF 2.0 in October 2025 with three new elements: an agent risk map, security capabilities in Google agents, and a donation of risk map data to the CoSAI Risk Map ([[google-re-securing-ai-frontier]]). The agent extension page splits an agent into four components and names two risks and three controls ([[google-saif-components-generative-ai-systems]]). Evidence label: `vendor-claim`. The pages are guidance and carry no measurements.

## Key facts

- Components: Application and Perception, Reasoning core, Orchestration (memory, tools, RAG content, auxiliary models), Response rendering ([[google-saif-components-generative-ai-systems]]).
- Risks: Sensitive Data Disclosure and Rogue Actions ([[google-saif-components-generative-ai-systems]]).
- Controls: Agent User Control (approval for actions that change user data), Agent Permissions (least privilege that adapts to the query), and Agent Observability, marked "new" ([[google-saif-components-generative-ai-systems]]).
- Three SAIF 2.0 principles: agents have well-defined human controllers, their powers are limited, their actions and planning are observable ([[google-re-securing-ai-frontier]]).
- Response rendering is a security boundary: unsanitized Markdown output can leak data or cause XSS ([[google-saif-components-generative-ai-systems]]).
- Google's prompt-injection post lists SAIF among its testing and defense resources ([[google-mitigating-prompt-injection-attacks-layered-defense-strategy]]).
- ETSI EN 304 223 and OpenAI's agent paper name SAIF as a reference ([[etsi-en-304-223-v2-1-1]], [[openai-agent-security-enterprise]]).

## Relationships

- Owned by [[google]], with [[google-deepmind]] as co-announcer ([[google-re-securing-ai-frontier]]).
- Concept pages: [[coding-agent-security]], [[agent-permissions-and-approvals]], [[agent-monitoring-and-audit-logging]], [[prompt-injection-defenses]], [[llm-application-security]].
- Related lists: [[owasp-agentic-top-10]], [[mitre-atlas]].

## Appears in

- [[google-saif-components-generative-ai-systems]]
- [[google-re-securing-ai-frontier]]
- [[google-mitigating-prompt-injection-attacks-layered-defense-strategy]]
- [[google-workspace-s-continuous-approach-mitigating-indirect]]
- [[google-mirror-dimension-agents-evaluating-browser-use-agents]]
- [[google-gtig-ai-threat-tracker-adversaries-leverage-ai]]
- [[google-m-trends-2026-report-executive-edition]]
- [[etsi-en-304-223-v2-1-1]]
- [[openai-agent-security-enterprise]]

## Contradictions / open questions

- The agent extension page is undated. Its date relative to SAIF 2.0 (October 2025) is unknown ([[google-saif-components-generative-ai-systems]]).
- The wiki did not read the longer Google white paper on agent security ([[google-saif-components-generative-ai-systems]]).
