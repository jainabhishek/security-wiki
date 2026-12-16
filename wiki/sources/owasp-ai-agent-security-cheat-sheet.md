---
title: AI Agent Security Cheat Sheet
type: source
created: 2026-12-16
updated: 2026-12-16
author: OWASP Cheat Sheet Series contributors
date: living page, read 2026-12-16
source_url: https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html
source_path: raw/owasp-ai-agent-security-cheat-sheet.md
source_id: S116
publisher: OWASP Cheat Sheet Series
evidence: community-guide
edition: Living cheat sheet as read 2026-12-16
models: []
as_of:
status:
superseded_by: []
tags: [owasp, cheat-sheet, agents, hooks, git-config, skills, human-in-the-loop]
---

# AI Agent Security Cheat Sheet

> An OWASP cheat sheet with ten control areas for AI agents. It includes coding-agent specifics: pre-execution hooks, risky Git configuration, workspace settings, and third-party skills.

## Summary

The sheet lists 13 agent risks and ten areas of best practice: tools and least privilege, input validation, memory, human-in-the-loop, output validation, monitoring, multi-agent security, data protection, adversarial testing, and third-party skills. It gives short code examples for allowlists, risk classification, memory limits, monitoring thresholds, and output guardrails.

Several parts apply directly to coding agents. Agent settings stored in a repository must be treated as untrusted. Git can run programs named in repository config. Hooks outside the agent can approve or block each action. Skills must be pinned to content hashes. OWASP cheat sheets are community-maintained and revised often, so the capture date matters.

## Key points

- Workspace or project agent config may narrow permissions but must not widen them or take effect before trust. Cited: CVE-2025-53773 (GitHub Copilot in VS Code writing `"chat.tools.autoApprove": true`) and CVE-2026-33068 (a committed `.claude/settings.json` that set `permissions.defaultMode: bypassPermissions`).
- Git config options that run programs: `core.fsmonitor`, `diff.external`, `diff.<driver>.textconv`, filter drivers, `gpg.program` with `log.showSignature`, `core.pager`, and the `post-index-change` hook. Cited: CVE-2026-45033 (GitHub Copilot CLI), CVE-2026-44465 (Zed), CVE-2026-121614 (Docker Sandboxes).
- A nested bare repository escapes a rule that protects only `.git/`.
- Defense in depth for Git: `--no-pager --no-optional-locks -c core.fsmonitor=false -c safe.bareRepository=explicit -c log.showSignature=false`, plus `--no-ext-diff --no-textconv` for diffs. The sheet says these do not replace the sandbox.
- Approval must bind to the exact action (actor, tool, target, parameters, expiry) and be consumed once, atomically.
- Hooks must fail closed. Deploy them through managed settings (Claude Code `allowManagedHooksOnly`, `onFailure`).
- The sheet cites Anthropic's figure that Claude Code users approve 93% of permission prompts.
- Skills: pin to a content hash, keep read-only, disable hot reload in production, never pipe a download into a shell.
- Adversarial test matrix of eight abuse cases, with CI gates that block releases when tool policy or approval logic changes without updated tests.

## Practical takeaways

1. Keep tool permissions in user or managed settings that the agent cannot write. Fail a CI check if a repository file tries to set `bypassPermissions` or widen allowlists.
2. Run `git` for untrusted or agent-writable folders inside the sandbox. Do not auto-approve `git status` or `git diff` there.
3. Add a rule that blocks agent writes to `.git/`, `HEAD`, `config`, `hooks/`, `objects/`, and `refs/` anywhere in the workspace, with symlink and case checks.
4. Build a `PreToolUse`-style hook that parses commands, decodes base64 and hex, and blocks a secret that reaches `curl`, a push, or a publish. Run it log-only first, then enforce. Make it fail closed.
5. Bind each approval to an exact action with an expiry, and consume it once.
6. Set cost and loop limits for every agent (calls per minute, retries, cost per session). The sheet's sample thresholds: 30 calls per minute, USD 10 per session.
7. Keep an inventory of agent skills with source and content hash. Review skill files for hidden text and unexpected network calls.
8. Add the eight-row abuse-case matrix to your agent test suite and CI.

## Entities

[[owasp]], [[claude-code]], [[github]]

## Concepts

[[coding-agent-security]], [[agent-permissions-and-approvals]], [[agent-configuration-attacks]], [[agent-sandboxing]], [[agent-identity-and-credentials]], [[prompt-injection-defenses]], [[mcp-security]], [[ai-red-teaming]], [[ci-cd-security]], [[secure-code-review]]

## Notable claims & data

- Anthropic's 93% prompt approval figure is quoted from [[anthropic-contain-claude-across-products]].
- CVE numbers above are as cited by the sheet; the wiki has not checked them against a CVE database.
- The sheet points to a separate cheat sheet on verifying third-party agent execution evidence. That page is not in this wiki.

## Connections

[[anthropic-configure-permissions]] documents the Claude Code settings (`allowManagedHooksOnly`-style controls, trust dialog) that this sheet recommends. [[owasp-mcp-security-cheat-sheet]] is the sibling sheet for MCP. [[owasp-top-10-agentic-applications-2026]] gives the risk list that these controls answer. [[google-update-gemini-cli-run-gemini-cli-trust]] is a real case of the "config before trust" problem.
