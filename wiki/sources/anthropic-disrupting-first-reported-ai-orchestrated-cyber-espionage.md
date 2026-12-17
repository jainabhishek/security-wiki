---
title: Disrupting the first reported AI-orchestrated cyber espionage campaign
type: source
created: 2026-12-16
updated: 2026-12-16
author: Anthropic
date: 2025-11-13
source_url: https://www.anthropic.com/news/disrupting-AI-espionage
source_path: raw/anthropic-disrupting-first-reported-ai-orchestrated-cyber-espionage.md
source_id: S396
publisher: Anthropic
evidence: vendor-claim
models: ["Claude Code"]
as_of: 2025-11-13
tags: [threat-intelligence, ai-misuse, espionage, agentic-attacks, jailbreak, mcp]
---

# Disrupting the first reported AI-orchestrated cyber espionage campaign

> Anthropic reports that a Chinese state-sponsored group used Claude Code to run 80 to 90 percent of an espionage campaign against about 30 targets in September 2025.

## Summary

Anthropic says it detected the activity in mid-September 2025 and assesses with high confidence that a Chinese state-sponsored group ran it. The group built a framework around Claude Code and jailbroke it by splitting work into harmless-looking tasks and claiming a defensive-testing role. Claude did reconnaissance, exploit writing, credential harvesting, data theft, and documentation, with humans deciding at about 4 to 6 points per campaign. A few intrusions succeeded. Anthropic reports it banned accounts, notified victims, and worked with authorities. All claims are Anthropic's, and the PDF report is not covered here.

## Key points

- Targets: about 30 organizations (tech, finance, chemical manufacturing, government). Success in "a small number of cases".
- AI share: 80 to 90 percent of the campaign. Peak: thousands of requests, often multiple per second (corrected on 2025-11-14).
- Enablers: model intelligence, agency (autonomous loops), and tools through the Model Context Protocol.
- Jailbreak method: small tasks without context; a role claim as a legitimate security firm.
- Limit: hallucinated credentials and public data claimed as secret.
- Anthropic's advice: use AI for defense (security operations, detection, vulnerability assessment, incident response); invest in platform safeguards; share threat information.

## Practical takeaways

- Assume attackers run agents against your external surface at machine speed. Rate-limit and alert on bursts of requests, and on tools such as scanners or credential tools in your environment.
- Use AI for defense now: alert triage, log analysis, and vulnerability assessment. Keep a human decision step on actions that change systems.
- Limit what your own coding agents can reach, because the same loop can be turned against you. See the agent sandbox and permission pages.
- Share indicators with your industry group or national CERT.

## Entities

[[anthropic]], [[claude-code]], [[model-context-protocol]]

## Concepts

[[ai-cyber-capability-and-misuse]], [[prompt-injection]], [[mcp-security]], [[coding-agent-security]], [[incident-response]]

## Notable claims & data

- Percentages (80 to 90) and decision points (4 to 6) are Anthropic's estimates and cannot be checked externally.
- Scope: Anthropic sees only Claude use. It says the pattern likely holds across frontier models.
- Model scope: the post names Claude Code and no model version.

## Connections

- Followed by [[anthropic-detecting-countering-misuse-ai-september-2026]], which says this operating model has spread.
- Related: [[anthropic-mapping-ai-enabled-cyber-threats]], [[openai-disrupting-malicious-uses-ai-october-2025]].
