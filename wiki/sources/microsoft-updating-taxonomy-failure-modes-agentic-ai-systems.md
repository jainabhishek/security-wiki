---
title: "Updating the taxonomy of failure modes in agentic AI systems: What a year of red teaming taught us"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Microsoft AI Red Team
date: 2026-06-04
source_url: https://www.microsoft.com/en-us/security/blog/2026/06/04/updating-taxonomy-failure-modes-agentic-ai-systems-year-red-teaming-taught-us/
source_path: raw/microsoft-updating-taxonomy-failure-modes-agentic-ai-systems.md
source_id: S107
publisher: Microsoft AI Red Team (Security Blog)
evidence: vendor-claim
edition: Taxonomy of Failure Modes in Agentic AI Systems v2.0
models: []
as_of:
status:
superseded_by: []
tags: [ai-red-teaming, taxonomy, agentic-ai, hitl-bypass, xpia]
---

# Updating the taxonomy of failure modes in agentic AI systems: What a year of red teaming taught us

> Microsoft's AI Red Team releases v2.0 of its agent failure-mode taxonomy: seven new categories and a list of what 12 months of red teaming found.

## Summary

The Microsoft AI Red Team first published a failure-mode taxonomy for agents in April 2025. In June 2026 it releases v2.0 with seven new categories. The team reports the update comes from 12 months of engagements against deployed agentic systems. The engagement data is private, so the findings are `vendor-claim`.

The main operational finding: human-in-the-loop (HitL) bypass was the most consistently exploited failure mode, at very high frequency. Methods include consent fatigue and incremental escalation. Several engagements showed zero-click chains from an external input to data exfiltration or lateral movement.

## Key points

- Seven new categories: Agentic Supply Chain Compromise, Goal Hijacking, Inter-Agent Trust Escalation, Computer Use Agent (CUA) Visual Attack, Session Context Contamination, MCP / Plugin Abuse, Capability / Architecture Disclosure.
- Cross-domain prompt injection (XPIA) "remained the most reliable initial access vector". Memory poisoning needs one injection and then spreads across sessions.
- A compromised agentic supply chain component injects natural-language instructions, not code.
- Context cited: OpenClaw (January 2026): over 336,000 GitHub stars, 512 vulnerabilities in an audit, CVE-2026-25253 (one-click RCE), 1,800+ exposed instances that leaked credentials, 336 malicious marketplace plugins. 99 CVEs for MCP-related software in 2025.
- Four mitigation groups: agentic supply chain security (SBOM, signing, pinning), zero-trust between agents, consent architecture hardening, adversarial session hardening.

## Practical takeaways

1. Build a bill of materials for each deployed agent. List plugins, MCP servers, prompt templates, and tool descriptions next to code dependencies.
2. Pin versions of external tool definitions and alert on change.
3. In multi-agent setups, do not trust a role the sub-agent claims for itself. Give each agent a credential you can check.
4. Redesign approval prompts. Build the prompt text from the real tool call, not from the agent's own description. Tier approvals by how reversible the action is. Alert on a burst of approval requests.
5. Add the seven categories to your red team plan. Test whole task flows, not only the model.
6. Treat the agent's session context as data with provenance. Keep trusted instructions apart from retrieved content, and cap how much external content one session can absorb.
7. Do not let an agent reveal tool names, schemas, or approval rules to users or to content it reads.

## Entities

[[microsoft]], [[owasp-agentic-top-10]], [[mitre-atlas]]

## Concepts

[[ai-red-teaming]], [[mcp-security]], [[prompt-injection]], [[prompt-injection-defenses]], [[agent-permissions-and-approvals]], [[agent-identity-and-credentials]], [[software-supply-chain-security]], [[sbom]], [[coding-agent-security]]

## Notable claims & data

- Microsoft reports HitL bypass occurred "at very high frequency" and XPIA and memory poisoning at "high frequency". The post gives no counts.
- OpenClaw figures (336,000 stars, 512 vulnerabilities, 1,800 exposed instances, 336 malicious plugins) are Microsoft's account of a third-party audit. The wiki has not checked them.
- 99 CVEs for MCP-related software published in 2025 (Microsoft figure).

## Connections

[[owasp-top-10-agentic-applications-2026]] is the community standard for the same area. [[microsoft-securing-ai-agents-when-ai-tools-move]] and [[microsoft-state-mcp-security-2026]] are companion Microsoft posts. [[anthropic-contain-claude-across-products]] and [[openai-auto-review-agent-actions-without-synchronous-human]] address the approval fatigue problem that this source calls the top failure mode.
