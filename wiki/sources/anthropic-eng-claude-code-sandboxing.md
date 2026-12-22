---
title: "Beyond permission prompts: making Claude Code more secure and autonomous"
type: source
created: 2026-12-16
updated: 2026-12-22
author: David Dworken and Oliver Weller-Davies
date: 2025-10-20
source_url: https://www.anthropic.com/engineering/claude-code-sandboxing
source_path: raw/anthropic-eng-claude-code-sandboxing.md
source_id: H06
publisher: Anthropic (Engineering blog)
evidence: vendor-claim
edition: Sandboxed bash tool (beta research preview) and Claude Code on the web, October 2025
models: []
as_of:
status:
superseded_by: []
tags: [sandboxing, claude-code, bubblewrap, seatbelt, network-isolation]
---

# Beyond permission prompts: making Claude Code more secure and autonomous

> Anthropic announces the sandboxed bash tool and Claude Code on the web, both built on filesystem isolation plus network isolation.

## Summary

The default Claude Code model is permission-based and read-only: it asks before changes or commands. Constant approvals slow work and cause approval fatigue, so users stop reading what they approve. Anthropic replaces per-action approval with fixed boundaries. Claude works freely inside them and asks only when it must leave them.

Anthropic claims, from internal usage, that sandboxing "safely reduces permission prompts by 84%". No method is shown, so treat this as a vendor claim.

## Key points

- **Two boundaries, both required.** Filesystem isolation limits which directories Claude can read and change. Network isolation limits which servers it can reach. Without network isolation, a compromised agent can exfiltrate files such as SSH keys. Without filesystem isolation, it can escape the sandbox and get network access.
- **Sandboxed bash tool.** A new sandbox runtime, released as a beta research preview and open-sourced. It can sandbox arbitrary processes, agents, and MCP servers. Enforcement uses Linux bubblewrap and macOS Seatbelt. The limits cover every subprocess a command spawns.
- **Filesystem rule.** Read and write in the current working directory. Changes outside it are blocked.
- **Network rule.** Internet access goes only through a unix domain socket to a proxy outside the sandbox. The proxy enforces allowed domains and asks the user about new ones. Teams can customize the proxy for arbitrary outbound rules.
- **Escape behavior.** An attempt to go outside the limits notifies the user, who can allow it.
- **Claude Code on the web.** Each session runs in an isolated cloud sandbox. Git credentials and signing keys never enter it. A custom proxy handles all git actions. The git client inside the sandbox holds only a scoped credential. The proxy checks that credential and the content of the operation (for example, push only to the configured branch). Then it attaches the real token and forwards the request to GitHub.
- Anthropic claims that even a successful prompt injection stays isolated, so a compromised Claude Code cannot steal SSH keys or call an attacker's server.
- Start with the `/sandbox` command.

## Practical takeaways

- Run `/sandbox` and set allowed directories and domains for the agent.
- Put real credentials outside the agent's environment. Use a proxy that holds the token and checks each operation, as in the git proxy design.
- Allow only the domains the project needs. Review each new domain request.
- Use the open-source sandbox runtime for your own agents and MCP servers.

## Entities

[[anthropic]], [[claude-code]], [[github]]

## Concepts

[[agent-sandboxing]], [[agent-permissions-and-approvals]], [[prompt-injection]], [[secrets-management]], [[coding-agent-security]]

## Notable claims & data

- The 84% reduction in permission prompts is an internal figure with no method.
- Later Anthropic posts add auto mode on top of this sandbox: see [[anthropic-eng-claude-code-auto-mode]].

## Connections

- Extended by the enterprise settings in [[anthropic-securing-coding-agents-enterprise]] (`failIfUnavailable`, `sandbox.enabled`).
- Parallel OpenAI designs: [[openai-inside-the-codex-sandbox]] and [[openai-codex-windows-sandbox]].
