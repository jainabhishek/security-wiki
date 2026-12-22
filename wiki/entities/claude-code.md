---
title: Claude Code
type: entity
subtype: product
created: 2026-12-16
updated: 2026-12-22
models: ["Claude Sonnet 4.6"]
as_of: 2026-12-16
tags: [claude-code, anthropic, coding-agent, permissions, sandbox]
---

# Claude Code

> Anthropic's coding agent, which runs in a terminal, an IDE, a desktop app, the web, and CI.

## Overview

Claude Code decides whether each tool call runs by a permission mode, permission rules, hooks, and an optional sandbox ([[anthropic-configure-permissions]]). This page covers the product's security behavior as the docs state it on 2026-12-16. Most claims are `docs`. Numbers from Anthropic are `vendor-measured` or `vendor-claim`.

## Key facts

- Version: the docs read on 2026-12-16 name versions up to v2.1.346 (the hooks and permission-mode pages). No release date is stated for it ([[anthropic-hooks-reference]], [[anthropic-choose-permission-mode]]).
- Six modes: `default` (Manual), `acceptEdits`, `plan`, `auto`, `dontAsk`, `bypassPermissions` ([[anthropic-choose-permission-mode]]).
- Auto mode is the built-in starting mode for interactive terminal and VS Code sessions from v2.1.283 ([[anthropic-choose-permission-mode]], [[anthropic-security]]). Manual stays the default for headless `claude -p` and the Agent SDK ([[anthropic-securing-coding-agents-enterprise]]). With the HIPAA configuration, sessions start in auto mode from v2.1.326, and in Manual for v2.1.285 to v2.1.325 ([[anthropic-choose-permission-mode]]).
- A classifier reviews actions that no rule resolves. After 3 blocks in a row or 20 in total, auto mode pauses ([[anthropic-choose-permission-mode]]). Anthropic says auto mode "reduces permission prompts but does not guarantee safety" ([[anthropic-choose-permission-mode]]).
- Rule order is deny, then ask, then allow. Deny rules hold in every mode. A Bash rule matches text, not the program ([[anthropic-configure-permissions]]).
- The sandbox is off until `/sandbox`. Anthropic states it is not a security boundary, because Claude can request an unsandboxed rerun ([[anthropic-bash-sandboxing-overview]]).
- Exit code 2 from a hook blocks a call. Other non-zero codes do not block unless `onFailure: "block"` is set ([[anthropic-hooks-reference]]).
- A repository cannot start a session in `auto` or `bypassPermissions` by its `.claude/settings.json` ([[anthropic-choose-permission-mode]]).
- Project `.mcp.json` servers prompt in interactive sessions. `claude -p`, the SDK, and cloud sessions load them without asking ([[anthropic-connect-claude-code-tools-mcp]]).
- Anthropic reports (`vendor-measured`): users approved 97% of prompts. In a study of 1,053 testers, humans caught a hidden dangerous command 13.6% of the time and auto mode blocked 89% ([[anthropic-auto-mode-default]]).
- The classifier launch post reports a 17% false-negative rate on 52 real overeager actions ([[anthropic-eng-claude-code-auto-mode]]).
- Code Review (Team and Enterprise) is read-only. It does not build or run code, and a review with no findings does not prove security ([[anthropic-code-review]]).
- The GitHub Action `anthropics/claude-code-action@v1` accepts a federated identity in place of long-lived keys ([[anthropic-claude-code-github-actions]]). The separate security review action says it is not hardened against prompt injection ([[anthropic-claude-code-security-review]]).
- Researchers report 41.1% of malicious issue requests executed against Claude Code with Sonnet 4.6, against 79.2% for Codex Desktop ([[arxiv-issuetrojanbench-benchmarking-ai-coding-agents-against-malicious]]).

## Relationships

- Made by [[anthropic]]. Peers: [[codex]], [[gemini-cli]].
- Concept pages: [[coding-agent-security]], [[agent-permissions-and-approvals]], [[agent-sandboxing]], [[agent-configuration-attacks]], [[agent-monitoring-and-audit-logging]], [[mcp-security]].
- Uses [[model-context-protocol]] for tools. Anthropic also ships [[claude-security]].

## Appears in

- [[anthropic-choose-permission-mode]]
- [[anthropic-configure-permissions]]
- [[anthropic-auto-mode-default]]
- [[anthropic-auto-mode-production]]
- [[anthropic-eng-claude-code-auto-mode]]
- [[anthropic-eng-claude-code-sandboxing]]
- [[anthropic-bash-sandboxing-overview]]
- [[anthropic-hooks-reference]]
- [[anthropic-security]]
- [[anthropic-connect-claude-code-tools-mcp]]
- [[anthropic-code-review]]
- [[anthropic-claude-code-github-actions]]
- [[anthropic-claude-code-security-review]]
- [[anthropic-securing-coding-agents-enterprise]]

## Contradictions / open questions

- Approval rate of permission prompts: 93% (launch post, 2026-03-25) and 97% (default-mode post, 2026-08-07). The cause is not stated ([[anthropic-eng-claude-code-auto-mode]], [[anthropic-auto-mode-default]]).
- The default mode: the permission-mode docs and the security page say auto starts interactive sessions on 2026-12-16. The configure-permissions page lists `default` (Manual) as a starting mode. The August 2026 post limits the switch to Pro, Max, and Team ([[anthropic-security]], [[anthropic-configure-permissions]], [[anthropic-auto-mode-default]]). The mode may depend on plan.
- Prompt-injection figures differ by benchmark. Gray Swan with probes off: Opus 5.5 1.0%, Fable 5.2 4.1%. System-card scenarios: 54.6% and 89.8% ([[anthropic-securing-coding-agents-enterprise]]). Do not compare them.
- 0 of 720 injections succeeded in auto mode in an Anthropic-run test. The comparison with GPT-5.6 Sol is unsettled ([[anthropic-auto-mode-default]]).
- Anthropic says the sandbox is not a boundary. Other Anthropic pages present it as a main control and claim 84% fewer prompts without a method ([[anthropic-bash-sandboxing-overview]], [[anthropic-eng-claude-code-sandboxing]]).
- The security review action defaults to `claude-opus-4-1-20250805`. The wiki has not checked whether that model is current ([[anthropic-claude-code-security-review]]).
