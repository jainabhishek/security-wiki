---
title: "Agent security in the enterprise"
type: source
created: 2026-12-16
updated: 2026-12-16
author: OpenAI
date: 2026-08
source_url: https://openai.com/business/learn/
source_path: raw/openai-agent-security-enterprise.md
source_id: H12
publisher: OpenAI (Guides, "Agent security series")
evidence: vendor-claim
edition: White paper dated August 2026 (listed 2026-09-02), 30 pages
models: []
as_of:
status:
superseded_by: []
tags: [agent-security, identity, blast-radius, ciso, governance, enterprise]
---

# Agent security in the enterprise

> A 30-page OpenAI white paper for CISOs: five principles, a threat model for agents, controls for identity, tools, and runtime, and a seven-point first-actions checklist.

## Summary

OpenAI argues that a valid credential grants access to a system but does not say which actions are authorized. Security teams must establish on whose behalf an agent acts, keep tasks inside bounds, and reduce manipulation and unauthorized access. The paper builds on identity and access management, zero trust, and secure development. It cites NIST SP 800-207, the NIST and CAISI AI Agent Standards Initiative, Google's Secure AI Framework, OWASP Top 10 for Agentic Applications 2026, and LLM06:2025 Excessive Agency. Its goal is "governed agent autonomy".

The source page records the PDF supplied by the human, because the public page sits behind a lead form. The date is the PDF cover (August 2026), and the listing date is 2026-09-02. This is guidance with no measured results.

## Key points

- **Five principles.** Agents are identifiable actors. Authority is limited to the task. Context is untrusted. Boundaries are enforced and actions observed. Deployments have a plan.
- **Blast radius terms.** Reachable surface (what the agent can access, do, and reach). Effective blast radius (harm still possible after controls). Maximum completed effect (the worst outcome before another independent decision is needed).
- **Deployment models.** Enterprise-managed agents (the enterprise runs runtime, credentials, access control) versus platform-managed agents (the provider runs the harness). A harness does not by itself provide isolation or sandboxing.
- **Threat classes** (the paper calls the list illustrative): prompt injection; tool misuse and excessive agency; identity and delegation abuse; supply-chain compromise; context and memory poisoning; sensitive-data disclosure; runaway or cascading execution; control and audit tampering. Frameworks named: STRIDE, MITRE ATLAS, MITRE ATT&CK.
- **Coding agent example.** A repository tells the agent to add an unapproved dependency and disable a security test. Instructions alone are weak. Dependency and repository policy should block it. Task-scoped authority lets it propose but not merge. Egress control and telemetry contain and investigate.
- **Identity.** Agents get their own non-human identities. Identity facets: bill of materials (for example OWASP AIBOM), runtime identity, task, client and session identifiers. A task token is exchanged for narrower, short-lived credentials per resource and action. A credential broker keeps secrets out of the context window. A runtime credential is not task authority.
- **Tools.** Treat each tool, connector, and skill as a capability grant with an owner, provenance, and a revocation path. Keep an inventory and a gateway. Treat schema or action changes as security-relevant. Test composition: sensitive-data access plus external send is a disclosure path, and a shell plus open egress bypasses higher-level controls.
- **Runtime.** Enforced controls versus advisory checks: a review model may flag ambiguity, but must not be the only protection against effects that must not happen automatically. Define consequential actions (production changes, sensitive-data movement, financial actions) with an enforced limit, an approval, and a recovery path. Prefer time-limited grants.
- **Five control layers.** Model and orchestration; agent and tool boundary; resource and destination boundary; runtime and network boundary; detection and response. Place each control close to the effect it limits.
- **Operations.** Minimum telemetry: initiating principal, agent identity, task, context and policy (minimized), tool action and destination, approvals, result and effect, and correlation with existing telemetry. Stopping execution and revoking authority are separate steps. Incident stages: stop, contain, recover, learn.
- **CISO first actions.** (1) Know your agents. (2) Prioritize by impact. (3) Set an expansion gate. (4) Keep authority scoped to the task. (5) Test safeguards under realistic conditions. (6) Reassess meaningful changes. (7) Plan for intervention.

## Practical takeaways

- Build an inventory of every agent with an owner, purpose, reachable systems, and possible actions.
- Rank agents by effective blast radius and reversibility. Review the highest first.
- Give each agent a distinct non-human identity and short-lived, task-scoped credentials from a broker.
- Put an enforced control (payment limit, destination block, repository protection) at the effect. Do not rely on a review model alone.
- Test composed capabilities, such as read plus send, not only single tools.
- Log initiating user, agent identity, task, action, destination, and approval for each action.
- Write who can stop an agent and who can revoke its access. Run a drill before you give more autonomy.
- When a legitimate task is blocked, show which boundary fired. Opaque blocks push users to ungoverned tools.

## Entities

[[openai]], [[nist]], [[mitre]], [[mitre-atlas]], [[owasp]], [[owasp-agentic-top-10]], [[owasp-llm-top-10]], [[saif]], [[codex]]

## Concepts

[[coding-agent-security]], [[agent-identity-and-credentials]], [[agent-permissions-and-approvals]], [[agent-sandboxing]], [[mcp-security]], [[prompt-injection]], [[threat-modeling]], [[incident-response]], [[software-supply-chain-security]]

## Notable claims & data

- The paper reports no measurements. It is a framework and checklist.
- Capture limit: the raw file is a condensed read of a PDF that OpenAI hides behind a lead form, so the page date is the cover date, not a posting date.

## Connections

- Same principles as [[anthropic-securing-coding-agents-enterprise]] (layers, least agency, locked settings) and [[anthropic-agent-identity-access-model]].
- OpenAI's own deployment of these ideas: [[openai-securing-persistent-agents-openclaw]] and [[openai-running-codex-safely]].
