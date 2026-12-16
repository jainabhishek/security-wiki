---
title: "Running Codex safely at OpenAI"
type: source
created: 2026-12-16
updated: 2026-12-16
author: OpenAI
date: 2026-05-08
source_url: https://openai.com/index/running-codex-safely/
source_path: raw/openai-running-codex-safely.md
source_id: H19
publisher: OpenAI (Security)
evidence: docs
edition: Codex managed configuration (`config.toml`, `requirements.toml`), May 2026
models: []
as_of:
status:
superseded_by: []
tags: [codex, managed-config, auto-review, telemetry, opentelemetry, network-policy]
---

# Running Codex safely at OpenAI

> OpenAI shows the settings it uses internally to govern Codex: sandbox and approvals, network policy, credential storage, command rules, managed configs, and agent-native telemetry.

## Summary

OpenAI's goals for internal Codex use are to keep the agent inside clear technical boundaries, make low-risk actions fast, make higher-risk actions explicit, and keep agent-native telemetry for audit. In practice: managed configuration, constrained execution, network policies, and logs that record the agent's intent.

## Key points

- **Sandbox and approvals.** The sandbox is the technical boundary. The approval policy decides when Codex must ask. For requests that cross the boundary, OpenAI uses Auto-review mode: Codex sends the planned action plus recent context to an auto-approval subagent. It can approve low-risk actions, or high-risk actions with enough user authorization. Higher-risk actions still stop. Settings: `approvals_reviewer = "auto_review"`, `sandbox_workspace_write.writable_roots = ["~/development"]`, and in `requirements.toml` `allowed_sandbox_modes = ["read-only", "workspace-write"]`.
- **Network.** A managed policy allows expected destinations and requires approval for unfamiliar domains. `requirements.toml`: `allowed_web_search_modes = ["cached"]`; `[experimental_network]` with `enabled = true`, `allow_local_binding = true`, `denied_domains = ["pastebin.com"]`, `allowed_domains = ["login.microsoftonline.com", "*.openai.com"]`.
- **Identity.** CLI and MCP OAuth credentials sit in the OS keyring. Login is forced through ChatGPT and pinned to one Enterprise workspace: `cli_auth_credentials_store = "keyring"`, `mcp_oauth_credentials_store = "keyring"`, `forced_login_method = "chatgpt"`, `forced_chatgpt_workspace_id`. Activity then appears in the ChatGPT Compliance Logs Platform.
- **Rules.** `default.rules` (Starlark) with `prefix_rule(...)`: allow read-only `gh pr view` and `gh pr list`, and `kubectl get`, `describe`, `logs`. Dangerous commands are blocked or need approval.
- **Managed configs.** Cloud-managed requirements, macOS managed preferences, and local requirements files. Requirements are admin-enforced and users cannot override them. They apply to the desktop app, CLI, and IDE extension.
- **Telemetry.** OpenTelemetry log export covers user prompts, tool approval decisions, tool results, MCP server usage, and network-proxy allow or deny events (`[otel]`, `log_user_prompt = true`, `[otel.exporter.otlp-http]`). Compliance Platform logs exist for Enterprise and Edu.
- **AI triage agent.** When an endpoint alert flags odd Codex activity, the agent reads the request, tool activity, approvals, results, and network decisions, then analyzes it for the security team to separate expected behavior, benign mistakes, and real escalations. The same telemetry tracks adoption and how often the network sandbox blocks or prompts.

## Practical takeaways

- Publish a `requirements.toml` that limits sandbox modes, web search mode, and network domains. Users cannot override it.
- Store CLI and MCP credentials in the OS keyring. Force login to your company workspace.
- Write `default.rules` that allow read-only commands (`gh pr view`, `kubectl get`) and block or ask for the rest.
- Export OpenTelemetry logs for prompts, approvals, tool results, and proxy decisions to your SIEM.
- Use a triage agent or runbook that reads agent telemetry when an endpoint alert fires.
- Tune the rollout using the block and prompt counts.

## Entities

[[openai]], [[codex]]

## Concepts

[[coding-agent-security]], [[agent-sandboxing]], [[agent-permissions-and-approvals]], [[agent-identity-and-credentials]], [[mcp-security]], [[incident-response]]

## Notable claims & data

- OpenAI reports its own internal configuration; no outcome metrics are given.
- The `[experimental_network]` table name is marked experimental in the post, so keys may change.

## Connections

- Sandbox internals: [[openai-inside-the-codex-sandbox]]. Same key family in [[openai-securing-persistent-agents-openclaw]].
- Anthropic's equivalent managed settings and OpenTelemetry advice: [[anthropic-securing-coding-agents-enterprise]].
- Related manifest source: [[openai-auto-review]].
