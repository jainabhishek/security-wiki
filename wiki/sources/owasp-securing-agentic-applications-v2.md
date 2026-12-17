---
title: "Securing Agentic Applications V2: A Builder and Defender's Guide"
type: source
created: 2026-12-16
updated: 2026-12-16
author: OWASP GenAI Security Project
date: 2026-11-10 (landing page); PDF cover says October 2026
source_url: https://genai.owasp.org/resource/securing-agentic-applications-v2/
source_path: raw/owasp-securing-agentic-applications-v2.md
source_id: S130
publisher: OWASP GenAI Security Project
evidence: community-guide
edition: Version 2.0, October 2026
tags: [owasp, agentic-ai, guardrails, mcp, supply-chain, sandboxing, identity, hooks]
---

# Securing Agentic Applications V2: A Builder and Defender's Guide

> A 106-page OWASP guide with controls for building and running agentic AI systems, including a section on coding agents and MCP tool supply chain.

## Summary

The guide covers architecture, lifecycle controls, operational capabilities, supply chain, assurance, and runtime hardening for single-agent and multi-agent systems. It splits an agent into six key components (LLM, orchestration, reasoning, memory, tool integration, operational environment). It adds three cross-cutting concerns: the agent control plane, agent identity and delegation, and capability composition (the "Lethal Trifecta" and Meta's "Rule of Two"). The wiki read the introduction, the cross-cutting section, and the sections on sandboxing, hooks, circuit breakers, coding agents, supply chain, and runtime hardening. The remaining chapters (architecture detail, red teaming, benchmarks) were read only through the table of contents. See the capture header for page numbers.

## Key points

- Rule of Two: expose an agent to at most two of: untrusted input, sensitive data or systems, external communication or state change. If all three are needed, remove one or split them across separately authorized components with hard egress boundaries.
- The guide says coding agents and computer-use agents are, by definition, a Lethal Trifecta, so they need extra controls.
- Repository config files (`CLAUDE.md`, `.cursorrules`, `.github/copilot-instructions.md`, `mcp.json`, `.cursorignore`) are an untrusted supply-chain vector. The guide cites a repo settings file that redirected the model API endpoint to an attacker, and a changed `.cursorignore` that exposed credential files. Treat user config as trusted and repo config as untrusted.
- Prompt engineering is a best-effort layer. Enforce limits outside the model with kernel isolation, seccomp or AppArmor, egress allowlists, and read-only mounts.
- Hooks: a guardrail that cannot see a tool call before it runs "is documentation, not a defense". Five dispositions: Allow, Deny, Modify, Escalate, Defer. Hooks fail closed.
- Behavioral circuit breakers use tiers warn, limit, suspend, kill. A trigger example: any agent self-modification, such as new tools or config changes.
- Agent identity: `Effective Scope = User Permission ∩ Agent Capability ∩ Bound Intent`. Use On-Behalf-Of token exchange (RFC 8693) and short-lived tokens from a vault. Never pass raw user credentials.
- MCP and tool supply chain: keep an internal vetted registry, a signed version-pinned catalog manifest, and hash pins for tool descriptions and schemas. Re-approve on any change of name, schema, description, TLS certificate, or hostname address. Do not carry approval across sessions.
- Tool descriptions and responses are adversarial input. Validate every response against its schema. The guide says regex sanitization is not enough as a primary defense.
- Do not give agents access to the repositories or data sources that build or deploy them.
- Execution integrity: bind a signed artifact (actor, action, target, parameters, policy version, expiry, nonce) and re-authorize right before each side effect.

## Practical takeaways

- For each coding agent, list its three legs (untrusted input, sensitive data, external communication). If it has all three, add a sandbox with an egress allowlist and cut the credentials it can reach.
- Treat `CLAUDE.md`, `.cursorrules`, `.github/copilot-instructions.md`, and `mcp.json` changes in pull requests as security-relevant. Require code-owner review for them.
- Keep user-level agent config separate from repo-level config. Do not let a repo file set the model endpoint or add MCP servers without approval.
- Keep a vetted list of MCP servers with pinned versions and a hash of each tool description. Alert on changes.
- Give agents short-lived scoped tokens from your secrets manager. Do not give them the access that builds and deploys the agent.
- Make every policy hook fail closed. Test it by killing the policy service and confirming that actions are denied.
- Block force push, `reset --hard`, and similar commands by default. Require signed commits and branch protection.
- Add a circuit breaker: log agent file writes in read-only phases and any read outside the project directory, and suspend the run on a hit.

## Entities

[[owasp]], [[meta]], [[owasp-agentic-top-10]], [[owasp-llm-top-10]].

## Concepts

[[coding-agent-security]], [[agent-sandboxing]], [[agent-permissions-and-approvals]], [[agent-identity-and-credentials]], [[agent-configuration-attacks]], [[mcp-security]], [[prompt-injection-defenses]], [[prompt-injection]], [[llm-application-security]], [[ai-red-teaming]], [[software-supply-chain-security]].

## Notable claims & data

- The guide has 106 pages, CC BY-SA 4.0 license, Version 2.0, October 2026. The OWASP landing page shows 2026-11-10.
- Guide dependencies named: HashiCorp Vault, AWS Secrets Manager, Firecracker, gVisor, QEMU/KVM, Semgrep, Bandit, Dependabot.
- It publishes no measurements. It is `community-guide`.

## Connections

- Names the Rule of Two ([[meta]]), which [[anthropic-security-first-protecting-codebase]] does not use.
- Agrees with [[anthropic-connect-claude-code-tools-mcp]] on treating project MCP config as untrusted until approved, and with [[anthropic-hooks-reference]] on failing closed (`exit 2`, `onFailure: "block"`).
