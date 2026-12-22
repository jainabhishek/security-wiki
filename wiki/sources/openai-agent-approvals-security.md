---
title: Agent approvals & security (Codex docs)
type: source
created: 2026-12-16
updated: 2026-12-16
author: OpenAI
date: undated live docs, read 2026-12-16
source_url: https://developers.openai.com/codex/agent-approvals-security
source_path: raw/openai-agent-approvals-security.md
source_id: S118
publisher: OpenAI Developers
evidence: docs
edition: Codex docs as read 2026-12-16 (names Codex 0.114 and 0.115)
models: []
as_of:
status:
superseded_by: []
tags: [codex, approvals, sandbox, network-proxy, config-toml, telemetry]
---

# Agent approvals & security (Codex docs)

> The OpenAI documentation for how Codex combines a sandbox mode with an approval policy, controls network access, and exports telemetry.

## Summary

Codex has two layers. Sandbox mode sets what the agent can do technically. Approval policy sets when it must ask, and whether a human or Auto-review answers. By default, network access is off and writes are limited to the workspace.

The page documents the settings in detail: `sandbox_mode`, `approval_policy`, a granular approval policy, `approvals_reviewer`, `web_search`, and the `network_proxy` feature with domain rules. It lists protected paths (`.git`, `.agents`, `.codex`, `.aws`) that stay read-only even inside a writable root. It also lists risky modes, such as `--yolo` and running `danger-full-access` inside a container.

## Key points

- Defaults: `workspace-write`, `on-request`, network off. Version-controlled folders get `Auto`; others get `read-only`.
- `network_proxy` is off by default and does nothing unless command network access is on. Domain rules are allowlist-first and `deny` always wins. `*.example.com` excludes the apex; `**.example.com` includes it.
- A managed command allowlist covers only commands that use the managed proxy. A full sandbox escalation can bypass it.
- The command proxy does not filter web search, connectors, MCP connections, browser or Computer Use, cloud tasks, or the client's own traffic.
- DNS rebinding checks are best effort. Use lower-layer egress control if hostile DNS matters.
- `web_search` defaults to `"cached"`. In full-access modes it defaults to live.
- Protected read-only paths in writable roots: `.git`, `.agents`, `.codex`, `.aws`.
- `approvals_reviewer = "auto_review"` sends eligible approvals to a reviewer agent. If a review cannot complete, the action does not run.
- `approval_policy = "untrusted"` is retired and can block startup.
- Safety monitoring for GPT-6 Astra (as the page names it) pauses tasks asynchronously and does not replace sandboxing. In Codex CLI and mobile the task ends instead of resuming.
- OpenTelemetry export is off by default. Keep `log_user_prompt = false` unless policy allows prompt storage.
- In a Dev Container with `danger-full-access`, a malicious project can exfiltrate anything inside it, including Codex credentials.
- Windows: WSL1 support ended at Codex 0.115. Prefer MXC (`prefer_mxc = true`).

## Practical takeaways

1. Keep Codex at `workspace-write` with `on-request`, and network off. Add `network_proxy` domain allowlists if commands need network access.
2. Do not allow `--yolo` or `--dangerously-bypass-approvals-and-sandbox` on developer laptops. Allow it only inside a container or VM that holds no credentials.
3. Test the sandbox with `codex sandbox <os> <command>` before you trust a profile.
4. Remove `approval_policy = "untrusted"` from configs and startup scripts.
5. Use managed configuration to set approval, sandbox, web search, and MCP server requirements. Test both ordinary and escalated commands against them.
6. In CI, use `--sandbox read-only --ask-for-approval never`, or `codex exec --sandbox workspace-write`.
7. Turn on OTel to your own collector for `codex.tool_decision` events. Keep prompt logging off unless policy permits it.
8. Work on a feature branch. Review Codex changes as you would a pull request.
9. Keep real credentials out of dev containers where Codex runs with no sandbox.

## Entities

[[openai]], [[codex]]

## Concepts

[[agent-sandboxing]], [[agent-permissions-and-approvals]], [[coding-agent-security]], [[prompt-injection]], [[mcp-security]], [[incident-response]]

## Notable claims & data

- The page uses the model name "GPT-6 Astra" for safety monitoring. The system card in this batch is for GPT-6.3 Astra (see [[openai-gpt-6-3-astra-system-card]]). The page does not say the two names match.
- Admin managed settings order: MDM and legacy managed-device requirements, then Agent Security, then the device system requirements file.

## Connections

[[openai-sandbox]] explains the sandbox model behind these settings. [[openai-auto-review]] and [[openai-auto-review-agent-actions-without-synchronous-human]] cover the reviewer. [[anthropic-configure-permissions]] is the Claude Code counterpart. [[openai-mcp-servers]] covers MCP approvals in the API.
