---
title: "Inside the Codex sandbox"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Michael Bolin
date: 2026-11-18
source_url: https://openai.com/index/inside-the-codex-sandbox/
source_path: raw/openai-inside-the-codex-sandbox.md
source_id: H18
publisher: OpenAI (Engineering news)
evidence: docs
edition: Codex permission profiles, `config.toml` and `requirements.toml`, November 2026
models: []
as_of:
status:
superseded_by: []
tags: [codex, sandbox, permission-profiles, seatbelt, bubblewrap, mxc, network-proxy]
---

# Inside the Codex sandbox

> OpenAI explains how the Codex sandbox works on macOS, Linux, and Windows: permission profiles, a network proxy, OS-level enforcement, and admin-enforced limits.

## Summary

OpenAI uses defense in depth: training and alignment first, then harness protections. The Codex sandbox lets Codex work in the user's existing environment within filesystem and network limits. It does not use VMs or containers. A laptop is a bespoke dev environment, and Docker cannot run, for example, the native iOS toolchain on a Mac. Codex uses each OS's own sandboxing and applies it to the whole process tree.

## Key points

- **Built-in `:workspace` profile.** Writes allowed in the workspace. `.git` and `.codex` read-only (blocks edits to `.codex/config.toml` and `.git/hooks`). Broad reads, subject to OS permissions, so sensitive files elsewhere (for example API keys in config) can stay readable. Network off, which blocks exfiltration and also dependency downloads.
- **Residual risk example.** An agent could plant code in an ignored `node_modules/prettier`, and the editor's format-on-save would run it outside the sandbox.
- **Per-command override.** Field `sandbox_permissions`: `use_default`, `with_additional_permissions`, or `require_escalated` (run outside the sandbox with a `justification`). The model requests; the harness decides, by prompting the user or routing to auto-review.
- **Config.** Named profiles under `[permissions]` in `config.toml`; `default_permissions = "dev"`; `extends = ":workspace"`. Filesystem values: `read`, `write`, `deny`. Example denies `**/*.env` and `secrets` under `":workspace_roots"`. Inherited read-only paths: `.agents`, `.aws`, `.codex`, `.git`. Tables merge recursively across config files; arrays replace wholesale.
- **Network.** Three options: none (default for `:workspace`), full direct (default for `:danger-full-access`), or through a proxy that filters by domain. With `[features] network_proxy = true`, rules under `[permissions.dev.network.domains]` allow or deny exact and wildcard names. Deny beats allow. Unmatched domains need approval or are blocked.
- **Admin limits.** `requirements.toml` with `allowed_permission_profiles` (for example `":danger-full-access" = false`). Cloud requirements outrank `/etc/codex/requirements.toml`.
- **Testing a profile.** `codex sandbox --permission-profile <name> -- <cmd>`. Example: writing a malicious formatter config into `.vscode/settings.json` under `dev` fails on macOS with "Operation not permitted".
- **MCP servers.** Codex does not sandbox stdio MCP server start commands. Wrap them: `codex sandbox --permission-profile memory-mcp -- npx --offline @modelcontextprotocol/server-memory@1.0.0`, with network disabled.
- **Network proxy.** Crate `codex-network-proxy` runs HTTP and SOCKS5 proxies. Programs that ignore the proxy settings are blocked by the OS sandbox. The proxy resolves DNS only after the host is allowed, because DNS lookups can leak data. Broad wildcards or DNS-service access can still allow DNS exfiltration.
- **macOS.** Seatbelt through `/usr/bin/sandbox-exec` with SBPL profiles that start `(deny default)`. OpenAI notes `sandbox-exec` is deprecated and plans to keep using it.
- **Linux.** bubblewrap plus seccomp-bpf through `codex-linux-sandbox`. Flags include `--unshare-net`, `--unshare-ipc`, `--unshare-pid`. `no_new_privs` is set. Deny globs expand to concrete paths at launch, so new matching paths are not covered. A per-thread host bridge relays proxy traffic into the isolated network namespace.
- **Windows.** OpenAI is replacing the earlier sandbox with Microsoft's MXC library. The old one needed admin setup, was slow on ACLs, and left persistent host state. MXC translation: egress is default deny except loopback; more specific paths override ancestors; the stricter rule wins for aliases.

## Practical takeaways

- Use `:workspace` as the base profile. Add deny entries for `**/*.env`, `secrets`, and key directories.
- Use `requirements.toml` to set `":danger-full-access" = false` for all users.
- Turn on `network_proxy` and write explicit allow and deny domain rules. Avoid broad wildcards.
- Wrap each stdio MCP server in `codex sandbox --permission-profile <name>`.
- Test each profile with `codex sandbox` against a command that should fail.
- Remember that deny globs cover only paths that exist at launch.
- Keep editor and format-on-save tools in mind: code planted in the workspace may run outside the sandbox.

## Entities

[[openai]], [[codex]], [[microsoft]]

## Concepts

[[agent-sandboxing]], [[agent-permissions-and-approvals]], [[coding-agent-security]], [[mcp-security]], [[agent-configuration-attacks]]

## Notable claims & data

- The post says the Windows sandbox is being replaced. The earlier design is in [[openai-codex-windows-sandbox]] (2026-05-13).
- No escape-test results are reported.

## Connections

- Replaces in part [[openai-codex-windows-sandbox]].
- Admin settings in use: [[openai-running-codex-safely]], [[openai-securing-persistent-agents-openclaw]].
- Anthropic's equivalent: [[anthropic-eng-claude-code-sandboxing]].
- Related manifest sources: [[openai-codex-docs-sandbox-md]], [[openai-sandbox]].
