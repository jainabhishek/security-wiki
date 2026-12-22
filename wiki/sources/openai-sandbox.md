---
title: Sandbox (Codex concepts)
type: source
created: 2026-12-16
updated: 2026-12-16
author: OpenAI
date: undated live docs, read 2026-12-16
source_url: https://developers.openai.com/codex/concepts/sandboxing
source_path: raw/openai-sandbox.md
source_id: S119
publisher: OpenAI Developers
evidence: docs
edition: Codex docs as read 2026-12-16
models: []
as_of:
status:
superseded_by: []
tags: [codex, sandbox, seatbelt, bubblewrap, approvals, config-toml]
---

# Sandbox (Codex concepts)

> The OpenAI concept page that explains what the Codex sandbox limits, how approvals sit on top of it, and which sandbox modes and policies exist.

## Summary

The sandbox is the boundary that lets Codex run commands on its own. It applies to every spawned command, including `git`, package managers, and test runners. Enforcement is native to each platform: Seatbelt on macOS, `bubblewrap` (`bwrap`) with `seccomp` on Linux and WSL2, and a native sandbox on Windows.

Approval policy decides when Codex must ask, and the reviewer can be the user or an AI reviewer. Automatic review does not change the sandbox. It only reviews requests that cross it. The page names three sandbox modes (`read-only`, `workspace-write`, `danger-full-access`) and two policies (`on-request`, `never`).

## Key points

- Sandbox limits what Codex can do. Approval policy decides when it asks.
- The sandbox covers spawned commands, not only built-in file edits.
- Linux and WSL2 need `bubblewrap`. Without `bwrap` on `PATH`, Codex uses a bundled helper that needs unprivileged user namespaces.
- Ubuntu 24.04 can need the `bwrap-userns-restrict` AppArmor profile. A last resort is `sudo sysctl -w kernel.apparmor_restrict_unprivileged_userns=0`, which turns the restriction off globally.
- "Full access" is `danger-full-access` plus `approval_policy = "never"`. The lower-risk preset is `workspace-write` plus `on-request`.
- Writable roots and rules (allow, prompt, forbid command prefixes) give narrower exceptions than wider access.
- Cloud tasks have network settings in Settings > Data controls > Work network access. Off means only a managed allowlist of hostnames.
- Policy order in Work Cloud: OS-specific override, all-OS override, Global. MDM requirements beat Agent Security, which beats the device requirements file.
- The desktop app defaults to "Approve for me" when no setting applies.

## Practical takeaways

1. Install `bubblewrap` on every Linux machine and CI runner that runs Codex. Check the startup warning.
2. On Ubuntu 24.04, load the AppArmor profile instead of the global `sysctl` change.
3. Keep `workspace-write` plus `on-request` as the team default. Do not allow `danger-full-access` with `never` outside a disposable VM.
4. Use `sandbox_workspace_write.writable_roots` and command rules for exceptions. Do not widen the whole sandbox.
5. Choose the narrowest scope when approving, and use separate worktrees for separate repositories.
6. Set the cloud "Work network access" control to the managed allowlist unless a task needs the public internet.
7. Test local and cloud policies separately.

## Entities

[[openai]], [[codex]]

## Concepts

[[agent-sandboxing]], [[agent-permissions-and-approvals]], [[coding-agent-security]]

## Notable claims & data

- The page shows the model label "GPT-6 Astra Light" in a demo picker. The page makes no claim about the model.
- No performance or escape-rate data is given.

## Connections

[[openai-agent-approvals-security]] holds the detailed settings and the network proxy. [[openai-auto-review]] and [[openai-auto-review-agent-actions-without-synchronous-human]] cover the reviewer. [[anthropic-contain-claude-across-products]] describes Claude Code's equivalent sandbox (Seatbelt, bubblewrap, 84% fewer prompts).
