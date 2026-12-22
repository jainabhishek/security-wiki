---
title: "Security first: protecting your codebase (Scaling agentic coding guide)"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Anthropic
date: 2026-11-20 (manifest date; the page shows no date)
source_url: https://claude.com/resources/guides/scaling-agentic-coding-across-your-organization/security-first-protecting-your-codebase
source_path: raw/anthropic-security-first-protecting-codebase.md
source_id: S129
publisher: Anthropic (claude.com)
evidence: vendor-claim
tags: [claude-code, enterprise, claude-md, security-review, mcp-governance, managed-settings]
---

# Security first: protecting your codebase (Scaling agentic coding guide)

> Chapter 6 of an Anthropic adoption guide: advice on policy files, `/security-review`, managed settings, MCP server vetting, and using the agent as a security reviewer.

## Summary

The chapter tells organizations to design security into agentic coding from the start. It lists four ways to steer Claude Code (policy rules in `CLAUDE.md`, a `/security-review` command, a library of approved patterns, and fix proposals) and one control point (managed policy settings). It then gives four practices for MCP servers and five ways to use the agent in code review. It is advice, with no measurements. It says to use Claude Code beside existing security tools, not instead of them.

## Key points

- Put explicit rules in `CLAUDE.md`, for example parameterized queries only, authentication middleware on API endpoints, no hardcoded secrets.
- `/security-review` checks SQL injection, XSS, authentication and authorization flaws, insecure data handling, and dependency vulnerabilities, using a security-focused prompt.
- A custom slash command can audit GitHub Actions workflows against `CLAUDE.md` policies.
- Admins push settings and permitted MCP tools with managed policy settings, which override user and project settings.
- MCP governance: standard evaluation rubric, internal pre-approved server list, sandbox testing, quarterly reviews, deprecation plans.
- Review use: require a tested alternative with every finding, and track security debt.
- Anthropic recommends pairing the agent with the team's existing security tools.
- The guide gives no evidence of how well `CLAUDE.md` rules constrain the agent. [[anthropic-configure-auto-mode]] notes that the classifier reads only the root `CLAUDE.md`, and [[anthropic-hooks-reference]] and [[anthropic-choose-permission-mode]] place hard rules in permission deny rules, not prose.

## Practical takeaways

- Write a short security section in the root `CLAUDE.md` with your top 5 coding rules. Keep hard limits in `permissions.deny` in managed settings.
- Run `/security-review` before commit as a first pass. Keep your SAST and SCA tools in CI as the gate.
- Push a managed policy to every developer machine, including the MCP server list.
- Keep a short internal list of approved MCP servers with the owner, the data each can reach, and a review date. Review it every quarter.
- Test new MCP servers in a sandbox before approval.
- Ask the agent for a specific, tested fix with each finding, and have a person review the fix.

## Entities

[[anthropic]], [[claude-code]], [[github]].

## Concepts

[[coding-agent-security]], [[secure-code-review]], [[mcp-security]], [[agent-permissions-and-approvals]], [[agent-configuration-attacks]], [[secure-coding]].

## Notable claims & data

- Anthropic claims the practices help improve security posture. No data supports it on this page, so the label is `vendor-claim`.

## Connections

- Governance advice parallels [[owasp-securing-agentic-applications-v2]] (internal vetted tool registry) and [[anthropic-connect-claude-code-tools-mcp]] (managed MCP configuration).
