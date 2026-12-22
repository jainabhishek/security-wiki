---
title: Codex (OpenAI coding agent)
type: entity
subtype: product
created: 2026-12-16
updated: 2026-12-22
models: ["GPT-5.3 Codex", "GPT-5.4"]
as_of: 2026-12-16
tags: [codex, openai, coding-agent, sandbox, auto-review]
---

# Codex (OpenAI coding agent)

> OpenAI's coding agent, available as a CLI, a desktop app, an IDE extension, a cloud service, and a GitHub Action.

## Overview

Codex has two control layers. Sandbox mode sets what commands can do. Approval policy sets when Codex must ask, and whether a human or Auto-review answers ([[openai-agent-approvals-security]]). This page uses `docs` sources unless it says otherwise.

## Key facts

- Version: the docs read on 2026-12-16 name Codex 0.114 and 0.115. A July 2026 test names v0.144.5 ([[openai-agent-approvals-security]], [[anthropic-auto-mode-default]]). No source states a current version.
- Defaults: `workspace-write`, `on-request`, network off. `.git`, `.agents`, `.codex`, and `.aws` stay read-only inside writable roots ([[openai-agent-approvals-security]]).
- The sandbox uses the operating system, not a VM: Seatbelt on macOS, bubblewrap and seccomp on Linux. OpenAI is replacing its Windows sandbox with Microsoft's MXC library ([[openai-inside-the-codex-sandbox]], [[openai-codex-windows-sandbox]]).
- Codex does not sandbox the start command of stdio MCP servers. Wrap it with `codex sandbox` ([[openai-inside-the-codex-sandbox]]).
- Auto-review sends eligible approvals to a reviewer agent. A review that times out does not run the action. The CLI stops a turn after 3 consecutive denials or 10 of the last 50 ([[openai-auto-review]]).
- With `approval_policy = "never"`, `:danger-full-access`, or `--yolo`, review never sees the action ([[openai-auto-review]]).
- The command network proxy does not filter web search, MCP, browser traffic, or cloud tasks. DNS rebinding checks are best effort ([[openai-agent-approvals-security]]).
- Admins set limits in `requirements.toml`, such as `allowed_sandbox_modes` ([[openai-running-codex-safely]]).
- Codex Cloud (Legacy) gives the agent phase no internet by default. The "Common dependencies" preset allows 71 domains ([[openai-codex-cloud-internet-access]]).
- `openai/codex-action` defaults to `safety-strategy: drop-sudo`. Its own example uses tag versions, not commit SHAs ([[openai-codex-github-action]]).
- A study of malicious issue requests found 79.2% executed against Codex Desktop, with GPT-5.3 Codex and GPT-5.4. Framework defenses blocked 0 of 1,400 resisted runs ([[arxiv-issuetrojanbench-benchmarking-ai-coding-agents-against-malicious]]).
- Codex Security and Daybreak build on Codex ([[openai-codex-security]], [[daybreak]]).

## Relationships

- Made by [[openai]]. Peers: [[claude-code]], [[gemini-cli]].
- Concept pages: [[coding-agent-security]], [[agent-sandboxing]], [[agent-permissions-and-approvals]], [[agent-monitoring-and-audit-logging]], [[mcp-security]].
- Security product: [[codex-security]]. Protocol: [[model-context-protocol]].

## Appears in

- [[openai-agent-approvals-security]]
- [[openai-codex-docs-sandbox-md]]
- [[openai-inside-the-codex-sandbox]]
- [[openai-codex-windows-sandbox]]
- [[openai-running-codex-safely]]
- [[openai-auto-review]]
- [[openai-codex-github-action]]
- [[openai-codex-cloud-internet-access]]
- [[openai-github-openai-codex]]
- [[openai-model-context-protocol]]
- [[openai-agent-security-enterprise]]
- [[anthropic-auto-mode-default]]

## Contradictions / open questions

- The Windows sandbox post (2026-05-13) describes a design that the 2026-11-18 post says OpenAI is replacing with MXC. Treat the first as superseded ([[openai-codex-windows-sandbox]], [[openai-inside-the-codex-sandbox]]).
- OpenAI says input classifiers do not catch developed social engineering. Anthropic says its classifiers and probes work well ([[openai-agent-security-enterprise]], [[anthropic-auto-mode-default]]). The vendors lean different ways.
- The 0 of 1,400 framework result is narrow: attacks stayed inside the permitted workspace. OpenAI docs present sandbox and approvals as effective for other attacks ([[arxiv-issuetrojanbench-benchmarking-ai-coding-agents-against-malicious]], [[openai-agent-approvals-security]]).
- The approvals doc names "GPT-6 Astra" for safety monitoring. The system card names GPT-6.3 Astra. The wiki does not equate them ([[openai-agent-approvals-security]], [[openai-gpt-6-3-astra-system-card]]).
- The repo `docs/sandbox.md` is a stub. The substance comes from the docs site ([[openai-codex-docs-sandbox-md]]).
