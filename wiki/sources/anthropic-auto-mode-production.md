---
title: "Running auto mode in production"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Molly Vorwerck
date: 2026-08-07
source_url: https://claude.com/resources/articles/auto-mode-in-production
source_path: raw/anthropic-auto-mode-production.md
source_id: H03
publisher: Anthropic (claude.com articles)
evidence: vendor-claim
edition: Claude Code auto mode, as described on 2026-08-07
models: []
as_of:
status:
superseded_by: []
tags: [auto-mode, claude-code, case-study, nuro, gusto, garner-health]
---

# Running auto mode in production

> Three customer stories (Nuro, Gusto, Garner Health) about how teams run Claude Code in auto mode, plus one unmeasured claim of 9x longer runs between interruptions.

## Summary

Anthropic says auto mode is now the Claude Code default. A classifier reviews each action and blocks harmful ones, so a person does not approve every command. The article frames the problem: reviewing every command slows long and parallel sessions, and skipping checks lets prompt injection, scope drift, and destructive actions through.

The body is three case studies. They show how teams combine auto mode with other controls: deny rules, governed MCP proxies, and a plugin of standard workflows.

## Key points

- Anthropic claims Claude works 9x longer between interruptions than under the previous default, across all Claude Code usage. The article gives no method or baseline.
- **Nuro** (Level 4 autonomous driving). A staff engineer first built a prototype hook that sent each pending action to a small model. About 90% of routine actions auto-approved. Sensitive ones went to Slack for human review. He now uses auto mode for 100% of his coding, often 3 to 4 sessions in parallel. He switches to interactive mode for work that affects other teams. Guardrails are skills plus deny rules for dangerous commands such as recursive deletes. One overnight research run (10 p.m. to 5 a.m.) produced three PRs.
- **Gusto.** One engineer ran 2,425 Claude Code sessions since December. About 10% of session transcripts since mid-May 2026 held an auto mode denial. For production infrastructure (Terraform, AWS, direct POST calls to live APIs) an engineer switches to accept-edits mode and checks each tool call by hand. Gusto routes MCP traffic through a governed proxy with tool guards and prompt inspection, so agents have scoped permissions before auto mode applies.
- **Garner Health.** Claude Code went to all 550 employees in February, connected to Salesforce, Zendesk, and Snowflake. Before auto mode, the team kept hand-curated approved-command lists. Garner customized auto mode so it does not approve actions that message other people (Slack, email). Teams that work on core intellectual property tuned the classifier prompts to be stricter or looser. Garner built a standard SDLC plugin of skills, including "antagonistic research" against the agent's own assumptions.
- Advice from Garner: build controls and telemetry, and standard workflows, before you scale.

## Practical takeaways

- Keep deny rules in settings for destructive commands, even with auto mode on.
- Route MCP traffic through one governed proxy with tool guards and prompt inspection.
- Use manual or accept-edits mode for production infrastructure (Terraform, cloud CLIs, live API calls).
- Customize the classifier to block actions that contact people, such as Slack messages and email.
- Pick a standard SDLC plugin or skill set before you roll out to all staff.

## Entities

[[anthropic]], [[claude-code]]

## Concepts

[[agent-permissions-and-approvals]], [[coding-agent-security]], [[mcp-security]], [[agent-sandboxing]]

## Notable claims & data

- Every figure in this article is self-reported by Anthropic or its customers. The 9x claim has no method.
- The customers are Anthropic's own named references, not an independent sample.

## Connections

- Case-study companion to [[anthropic-auto-mode-default]], which holds the measured data.
- Design background in [[anthropic-eng-claude-code-auto-mode]].
