---
title: Codex sandbox and approvals docs (docs/sandbox.md and Agent approvals and security)
type: source
created: 2026-12-16
updated: 2026-12-16
author: OpenAI
date: undated (live repo; read 2026-12-16)
source_url: https://github.com/openai/codex/blob/main/docs/sandbox.md
source_path: raw/openai-codex-docs-sandbox-md.md
source_id: S157
publisher: OpenAI (GitHub)
evidence: docs
edition: live documentation as read 2026-12-16
models: ["GPT-6 Astra"]
as_of: 2026-12-16
tags: [codex, sandbox, approvals, network-proxy, auto-review]
---

# Codex sandbox and approvals docs

> OpenAI's documentation of the Codex sandbox, approval policy, and network controls. The named GitHub file is a 3-line stub; the capture uses the "Agent approvals and security" page it points to.

## Summary

Codex security has two layers: a sandbox mode (what commands can technically do) and an approval policy (when Codex must ask). By default the network is off and writes stay inside the workspace. A network proxy with domain rules, protected paths, a web-search cache, and an AI approval reviewer add controls. The docs state limits: the proxy does not filter web search, MCP, or browser traffic, and DNS rebinding checks are best effort.

## Key points

- The file `docs/sandbox.md` has 3 lines and links elsewhere. The link `developers.openai.com/codex/security` now leads to the Codex Security scanning product page. The substance is on "Agent approvals and security".
- Presets: `Auto` is `--sandbox workspace-write --ask-for-approval on-request`. `read-only` suits non-version-controlled folders.
- `--dangerously-bypass-approvals-and-sandbox` and `--sandbox danger-full-access` remove protections.
- Protected read-only paths inside the workspace: `.git`, `.agents`, `.codex`, `.aws`.
- Network proxy rules: allowlist-first; `deny` beats `allow`; `*.example.com` excludes the apex; `**.example.com` includes it. `allow_local_binding = false` blocks loopback, link-local, and private addresses.
- The proxy does nothing if network access is off, and gives no limit if the proxy is off but the network is on.
- Web search defaults to a cached index to reduce prompt-injection exposure.
- Auto-review: a reviewer agent checks for exfiltration, credential probing, security weakening, and destructive actions. Critical-risk actions are denied; failed reviews do not run.
- "GPT-6 Astra" safety monitoring can pause a task, can arrive late, and does not replace sandboxing.
- The retired `approval_policy = "untrusted"` can stop clients from starting.

## Practical takeaways

- Keep the default `workspace-write` with `on-request`. Use `read-only` outside Git repositories.
- If you must enable network access, also enable `features.network_proxy` with an explicit domain allowlist. Network on without the proxy is unrestricted.
- Leave `web_search` at `cached`. Do not use `--yolo` outside a disposable VM.
- Search your repositories and startup scripts for `approval_policy = "untrusted"` and replace it.
- If DNS attacks are in scope, add egress controls below the Codex layer.
- Test one allowed and one blocked action in each place Codex runs (local, cloud).

## Entities

[[openai]], [[codex]], [[codex-security]]

## Concepts

[[agent-sandboxing]], [[agent-permissions-and-approvals]], [[coding-agent-security]], [[prompt-injection]], [[mcp-security]], [[agent-monitoring-and-audit-logging]]

## Notable claims & data

- Claims hold for the live docs on 2026-12-16 and for the model named "GPT-6 Astra". Documentation changes often; re-read before citing a setting.

## Connections

Compare Anthropic's equivalents: [[anthropic-sandbox-runtime]], [[anthropic-choose-permission-mode]], [[anthropic-configure-auto-mode]]. Background engineering post: [[openai-inside-the-codex-sandbox]].
