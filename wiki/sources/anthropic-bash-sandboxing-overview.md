---
title: "Bash sandboxing overview (Claude Code docs)"
type: source
created: 2026-12-16
updated: 2026-12-22
author: Anthropic
date: living (read 2026-12-16)
source_url: https://code.claude.com/docs/en/sandboxing
source_path: raw/anthropic-bash-sandboxing-overview.md
source_id: S101
publisher: Anthropic (code.claude.com)
evidence: docs
edition: Claude Code docs as read on 2026-12-16
models: []
as_of:
status:
superseded_by: []
tags: [claude-code, sandbox, bash, permissions, auto-mode]
---

# Bash sandboxing overview (Claude Code docs)

> Anthropic explains what Claude Code's Bash sandbox limits, what it does not limit, and how it works with permission modes.

## Summary

The sandbox is off by default. When on, shell commands from the Bash, PowerShell, and Monitor tools run under operating system limits: write access to the start folder and a temporary folder, optional prompts before new network destinations, and read access to most files (including many credentials unless you deny them). Anthropic states plainly that the sandbox is not a security boundary: a malicious repository can steer Claude to rerun a command outside the sandbox. The built-in Read, Edit, and Write tools, command hooks, and local MCP servers run outside the sandbox. Permissions decide whether a command runs; the sandbox limits it while it runs. In auto mode a blocked command can be rerun outside the sandbox without asking. The page is vendor documentation, so the label is `docs`.

## Key points

- Off until you run `/sandbox`. Works on macOS, Linux, and WSL2.
- Default writes: the start folder plus a temporary folder. Error text: `Read-only file system` (Linux, WSL2) or `Operation not permitted` (macOS).
- Default reads: most files, including many credentials. Deny specific files yourself.
- Covered tools: Bash, PowerShell, Monitor, and the programs they start. Subagents share the sandbox.
- Not covered: Read, Edit, Write tools; command hooks; local MCP servers.
- Escape path: Claude can request an unsandboxed rerun. Manual mode shows a prompt titled "unsandboxed". Auto mode, `bypassPermissions` mode, or a matching allow rule approve it silently.
- In `bypassPermissions` mode, network connections need no prompt.
- To limit Claude Code itself, use a container or virtual machine.

## Practical takeaways

1. Turn on `/sandbox` for every developer, and require it for the team through managed settings.
2. Add deny rules for credential files that sandboxed commands can read, such as `~/.ssh` and cloud credential folders.
3. Use a container or virtual machine when you open untrusted repositories, since the sandbox does not hold against a malicious repository.
4. In auto mode, watch for unsandboxed reruns. Do not add allow rules that approve unsandboxed commands.
5. Do not use `bypassPermissions` mode outside a throwaway VM.
6. Remember that hooks and local MCP servers have your full access. Review them like code you run.
7. Use the network prompt to build a short allowlist (package registry, git host).

## Entities

[[anthropic]] · [[claude-code]]

## Concepts

[[agent-sandboxing]] · [[agent-permissions-and-approvals]] · [[coding-agent-security]] · [[mcp-security]] · [[agent-configuration-attacks]] · [[prompt-injection]]

## Notable claims & data

- Anthropic states the sandbox "isn't a security boundary" (`docs`). This is a vendor limit statement and matches the guidance on [[anthropic-security]] to use virtual machines for untrusted content. The dev container page is stricter: it says to use dev containers only with trusted repositories ([[anthropic-development-containers]]).
- The page lists an AppArmor profile for Ubuntu on a separate troubleshooting page (not captured).

## Connections

- Parent overview: [[anthropic-security]].
- Network egress control for CI runners follows a similar idea: [[github-what-s-coming-github-actions-2026-security]] (egress firewall).
