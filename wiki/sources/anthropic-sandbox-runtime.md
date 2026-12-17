---
title: sandbox-runtime (srt)
type: source
created: 2026-12-16
updated: 2026-12-16
author: Anthropic
date: 2026-12-16 (repository read; last push per manifest)
source_url: https://github.com/anthropics/sandbox-runtime
source_path: raw/anthropic-sandbox-runtime.md
source_id: S126
publisher: Anthropic (github.com/anthropics)
evidence: docs
edition: main branch at 2026-12-16 (README names v0.0.76 and v0.0.79; beta research preview)
tags: [sandbox, srt, bubblewrap, seatbelt, egress-allowlist, mcp, anthropic]
---

# sandbox-runtime (srt)

> The open-source Anthropic tool that wraps any process in OS-level filesystem and network limits without a container, and the tool behind the Claude Code Bash sandbox.

## Summary

`srt` starts a command with default-deny rules for writes and for network, and default-allow for reads. It uses Seatbelt (`sandbox-exec`) on macOS, `bubblewrap` on Linux, and a dedicated local account with Windows Filtering Platform rules on Windows (alpha). All network traffic goes through proxies on the host that apply a domain allowlist and denylist. The README says both filesystem and network isolation are needed: without the first, a process can steal SSH keys; without the second, it can reach anything. The README includes its own list of security limitations, which is the most useful part for a risk review. It is a beta research preview.

## Key points

- Defaults with no settings file: no network, writes only to default paths, reads everywhere. An invalid or empty settings file stops `srt`; it does not fall back to defaults.
- Reads use deny-then-allow (`allowRead` beats `denyRead`). Writes use allow-only (`denyWrite` beats `allowWrite`). Network uses allow-only, with `deniedDomains` checked first.
- Some paths are always write-blocked even inside allowed paths: `.bashrc`, `.zshrc`, `.profile`, `.gitconfig`, `.gitmodules`, `.mcp.json`, `.ripgreprc`, `.vscode/`, `.idea/`, `.claude/commands/`, `.claude/agents/`, `.git/hooks/`, `.git/config`.
- The credentials block (`credentials.envVars`, `credentials.files`) can deny a secret or mask it so the real value is swapped in by the proxy only for allowed hosts.
- Network filtering checks the domain only. The README says it does not inspect traffic. It names `github.com` as a domain that can allow exfiltration, and domain fronting as a possible bypass.
- `allowUnixSockets` for `/var/run/docker.sock` effectively gives the sandbox the host.
- Weakening options: `enableWeakerNestedSandbox` ("considerably weakens security"), `enableWeakerNetworkIsolation`, `allowAppleEvents` (a sandboxed command can launch apps outside the sandbox).
- Install `srt` outside any allowed write path. A copy in a writable `node_modules/` can be rewritten by a sandboxed command.
- On Linux, `allowWrite` and `denyWrite` accept literal paths only. `denyRead` globs expand when the command starts, so files created later are not covered.
- The ask callback allows only on the exact value `true`. A release after 0.0.79 changed truthy values from allow to deny.
- Windows alpha gaps: Schannel clients fail, anonymous-token and derived-token threads escape the egress fence, system-service traffic and system-resolver DNS are not fenced.
- Sandboxing an MCP server: replace its `command` with `srt` and put the original command in `args`.

## Practical takeaways

- Wrap local MCP servers and agent shell commands with `srt`, or turn on the Claude Code Bash sandbox, which is built on it.
- Start from `allowedDomains` containing only your package registry, Git host, and model API. Add a `denyRead` for `~/.ssh`, `~/.aws`, and `.env` files, and `denyWrite` for `.env` and production config.
- Do not allow `/var/run/docker.sock`. Do not allow writes to directories on `$PATH` or to shell startup files.
- Keep `enableWeakerNestedSandbox` off unless an outer boundary (a container or VM) is also in place.
- Install `srt` globally, outside the project tree.
- Use `credentials` masking for API keys the agent needs to call allowed hosts, so the agent never reads the real value.
- Treat a broad domain such as `github.com` as an exfiltration route. Narrow it with the request rules (`allowWrite`, `denyWrite` with paths, which need `tlsTerminate`) where you can.
- Treat the Windows backend as alpha. Use a VM or dev container there for untrusted work.

## Entities

[[anthropic]], [[claude-code]], [[github]].

## Concepts

[[agent-sandboxing]], [[mcp-security]], [[coding-agent-security]], [[agent-identity-and-credentials]], [[secrets-management]], [[agent-configuration-attacks]].

## Notable claims & data

- Repository statistics on the read date: 904 commits, 7.6k stars, 700 forks.
- Windows WFP proxy port range default: 60080 to 60089.
- `mandatoryDenySearchDepth` default 3, range 1 to 10.
- The README is `docs` evidence. It publishes no escape-testing results or third-party audit. The listed limitations are the maintainer's own.

## Connections

- The OS-level layer under [[anthropic-choose-permission-mode]] (the page says modes decide whether Claude asks, and the sandbox decides what a running command can reach).
- Comparable designs: [[geminicli-sandboxing-gemini-cli]], [[openai-inside-the-codex-sandbox]], and the container route in [[anthropic-development-containers]].
