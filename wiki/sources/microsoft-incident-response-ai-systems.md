---
title: "Incident response for AI systems (Microsoft Learn, SFI pattern)"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Microsoft
date: 2026-11-09
source_url: https://learn.microsoft.com/en-us/security/zero-trust/sfi/incident-response-ai-systems
source_path: raw/microsoft-incident-response-ai-systems.md
source_id: S402
publisher: Microsoft Learn (Secure Future Initiative)
evidence: docs
edition: page metadata date 2026-11-09; footer "last updated" 2026-11-15
tags: [incident-response, ai-systems, sfi, microsoft, staged-remediation]
---

# Incident response for AI systems (Microsoft Learn, SFI pattern)

> Microsoft's guidance on how to adapt incident response when the failing system is an AI system whose output is probabilistic.

## Summary

The page is one "pattern" in Microsoft's Secure Future Initiative guidance. It lists four problems: missing harm categories, severity that depends on context, unclear root cause, and thin telemetry. It answers with five practices: keep the basics, widen classification, add AI observability, remediate in three stages, and protect responders. It gives a table of actions and a list of success factors. The page is product documentation of Microsoft's recommended practice. It has no measurements or case data.

## Key points

- Three remediation stages: first hour (block known-bad inputs, content filters, restrict access); first 24 hours (broaden to variants, automated pattern analysis); days to weeks (fix classifier or model at the source).
- Allow-lists and block-lists are for triage only, not durable fixes.
- Watch periods follow each stage because "non-deterministic behavior cannot be verified through a single test pass".
- Success factor: at least one containment action runs within 60 minutes of declaring an incident.
- Monitor output anomalies, classifier confidence shifts, and user-report spikes. Settle retention against privacy rules before an incident.
- Hold at least one tabletop per year with an AI scenario (novel harm type or ambiguous root cause).
- Responder welfare is part of the plan: rotation, breaks, peer support.

## Practical takeaways

- Add AI harm categories (unsafe output, prompt injection, data exposure, tool misuse) to your incident severity guide, next to the usual confidentiality, integrity, and availability labels.
- Write a runbook with a "kill switch" for each AI feature that you can use within 60 minutes: disable a tool, tighten a filter, cut an integration, or turn off the agent.
- Log model inputs, outputs, and tool calls with a stated retention time, agreed with privacy and legal staff in advance (see [[agent-monitoring-and-audit-logging]]).
- Run one tabletop a year on an AI incident, such as an agent that leaks a secret through a tool call.
- After each fix, run a watch period with varied test inputs, not a single replay.

## Entities

[[microsoft]], [[nist]], [[owasp]].

## Concepts

[[incident-response]], [[llm-application-security]], [[agent-monitoring-and-audit-logging]], [[prompt-injection]], [[secure-development-lifecycle]].

## Notable claims & data

- The table points to Microsoft products (Azure Monitor, Sentinel, Security Copilot, Azure AI content safety). These are product references, not evidence.
- Page metadata and footer dates differ by six days (2026-11-09 and 2026-11-15). This record uses the metadata date.

## Connections

Complements the incident rules in [[owasp-vulnerability-disclosure-cheat-sheet]] and the PSIRT view in [[first-psirt-services-framework-1-1]]. Related to [[ncsc-bugs-bypasses-adapting-vulnerability-disclosure-ai-safeguards]], which treats safeguard bypasses like vulnerabilities.
