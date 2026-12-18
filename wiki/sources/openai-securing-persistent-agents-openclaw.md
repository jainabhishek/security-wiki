---
title: "Securing persistent agents like OpenClaw at OpenAI"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Kevin S Lin
date: 2026-11-12
source_url: https://developers.openai.com/blog/securing-persistent-agents-like-openclaw-at-openai
source_path: raw/openai-securing-persistent-agents-openclaw.md
source_id: H20
publisher: OpenAI (developer blog)
evidence: vendor-claim
edition: OpenClaw deployment at OpenAI, November 2026; OpenClaw Enterprise (OCE) in pilot
models: []
as_of:
status:
superseded_by: []
tags: [persistent-agents, openclaw, sandbox, auto-review, agent-identity, credential-broker]
---

# Securing persistent agents like OpenClaw at OpenAI

> OpenAI lists the controls it uses for 24/7 agents: split trusted code from untrusted agents, enforce four sandbox boundaries, require auto-review, give each agent its own identity, and log everything.

## Summary

A persistent agent runs all the time, has broad scope, and acts without user input. It can change its own configuration and write code, so the threat comes from inside when it takes misaligned actions. OpenAI says it runs persistent agents across the company, "including hundreds of OpenClaw agents", and later says "over 500 agents" run in the background. Examples: opening PRs automatically from product feedback and running data experiments continuously.

## Key points

- **Separate trusted from untrusted.** Trusted: networking, identity, sandboxing (static code). Untrusted: the agents, their environment, and the code they write. OpenAI added remote harness execution to open-source OpenClaw. The OpenClaw Gateway runs in a separate container, and OpenAI runs it in a separate cluster.
- **Four sandbox controls.** Network (organization-managed allowlist with explicit denials), workspace (writes only in agent working directories), process (isolation from the Codex Linux sandbox), and secrets (a credential broker so the agent cannot see them).
- **`requirements.toml` keys.** `allowed_sandbox_modes = ["read-only", "workspace-write"]` (no `danger-full-access`), `allowed_web_search_modes = ["cached"]`, `experimental_network.enabled = true`, `managed_allowed_domains_only = true`, an `allowed_domains` list (example: `github.com`, `api.github.com`, `codeload.github.com`), and a `denied_domains` list (example: `pastebin.com`, `webhook.site`, `metadata.google.internal`, `169.254.169.254`).
- **`config.toml` keys.** `default_permissions = "openclaw"`. Filesystem: workspace `write`, managed assets `read`, `.ssh` `deny`. Network: `allow_upstream_proxy = false`, `allow_local_binding = false`, `enable_socks5 = false`, `dangerously_allow_non_loopback_proxy = false`, `dangerously_allow_all_unix_sockets = false`. `[shell_environment_policy]` excludes `GH_TOKEN` and `GITHUB_TOKEN`; the post notes this does not hide credentials stored in files the agent can read. `[apps._default]` has `enabled = false`, `destructive_enabled = false`, `open_world_enabled = false`.
- **Auto-review.** A second agent approves the primary agent's actions, to avoid human review fatigue. OpenAI enforces auto-review on all agent actions in the OpenClaw deployment. OpenClaw and Codex both support it natively.
- **Identity.** Each agent has a unique identity tied to a ChatGPT Service Account and its own inference credential, separate from the user's. OpenAI can audit actions and turn off inference. The post names IETF drafts WAG ("workload authz grant") and XAA ("identity assertion authz grant"). Agent identity and service accounts should be used together.
- **Observability.** Log every control-plane configuration change and all agent turns. Restrict the logs to a few security staff, because turns may hold sensitive data.
- **Status.** OpenClaw Enterprise (OCE) is an open-source, vendor-neutral agent control plane with a standard codex preset. It is in pilot, with a 1.0 release planned by the end of the year.

## Practical takeaways

- Run the component that configures agents in a different container or cluster from the agent workload.
- Set network, workspace, process, and secrets controls separately for each agent.
- Block `pastebin.com`, `webhook.site`, and cloud metadata endpoints (`169.254.169.254`, `metadata.google.internal`) for agents.
- Keep secrets in a broker, not in environment variables or files the agent can read.
- Remove full-access mode with `allowed_sandbox_modes`.
- Give each agent its own service account and inference key. Turn off a key to stop one agent.
- Log configuration changes and agent turns. Lock down who can read those logs.

## Entities

[[openai]], [[codex]]

## Concepts

[[coding-agent-security]], [[agent-sandboxing]], [[agent-permissions-and-approvals]], [[agent-identity-and-credentials]], [[secrets-management]], [[mcp-security]], [[incident-response]]

## Notable claims & data

- OpenAI says "over 500 agents" run proactively. No outside check is possible.
- OCE is a pilot, so its presets may change before 1.0.

## Connections

- Uses the settings described in [[openai-running-codex-safely]] and [[openai-inside-the-codex-sandbox]].
- Applies the principles of [[openai-agent-security-enterprise]].
- Anthropic's agent identity design: [[anthropic-agent-identity-access-model]].
