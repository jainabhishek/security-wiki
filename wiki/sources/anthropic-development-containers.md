---
title: Development containers (Claude Code docs)
type: source
created: 2026-12-16
updated: 2026-12-22
author: Anthropic
date: living page (read 2026-12-16)
source_url: https://code.claude.com/docs/en/devcontainer
source_path: raw/anthropic-development-containers.md
source_id: S125
publisher: Anthropic (code.claude.com)
evidence: docs
edition: Claude Code docs as read 2026-12-16; Dev Container Feature `claude-code:1.0`
tags: [claude-code, devcontainer, sandbox, egress-firewall, managed-settings, bypass-permissions]
---

# Development containers (Claude Code docs)

> The Anthropic page on running Claude Code inside a dev container, with a plain statement of what the container does and does not protect when permission prompts are off.

## Summary

The page shows how to install Claude Code in a dev container with the Claude Code Dev Container Feature. It covers persisting sign-in with a named volume and `CLAUDE_CONFIG_DIR`, enforcing policy with `/etc/claude-code/managed-settings.json`, limiting network egress with a firewall script, and running with `--dangerously-skip-permissions`. It opens with a warning: with that flag, a dev container does not stop a malicious project from exfiltrating anything reachable inside it, including the Claude Code credentials in `~/.claude`.

## Key points

- Anthropic's warning: a dev container with `--dangerously-skip-permissions` does not prevent exfiltration of anything accessible inside the container, including `~/.claude` credentials. Use trusted repositories only.
- Do not mount `~/.ssh` or cloud credential files into the container. Use repository-scoped or short-lived tokens. For Bedrock, Google Cloud, or Foundry, prefer workload identity. The page also lists a Codespaces secret and `containerEnv`. Note from this wiki: never write a credential value in `devcontainer.json`, because teams commit that file.
- The feature tag `:1.0` pins the install script, not the Claude Code release. The feature installs the latest release and auto-updates unless `DISABLE_AUTOUPDATER=1`.
- To pin the version, install `@anthropic-ai/claude-code@X.Y.Z` with npm in the Dockerfile.
- `/etc/claude-code/managed-settings.json` has the highest precedence on Linux. A Dockerfile in the repo can be edited by anyone with write access, so use server-managed settings or MDM for policy engineers cannot bypass.
- Egress control: the reference `init-firewall.sh` needs `NET_ADMIN` and `NET_RAW`. Anthropic says these are not required, and teams can use their own network controls.
- Claude can modify any file in the bind-mounted workspace, so edits appear on the host.
- `permissions.disableBypassPermissionsMode: "disable"` in managed settings blocks the flag for engineers.
- `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC=1` also disables feature-flag evaluation, so Remote Control and similar features stop working.
- The reference container is "a working example rather than a maintained base image".

## Practical takeaways

- Use a dev container for any session that runs without prompts. Run as a non-root `remoteUser`.
- Add an egress allowlist (firewall or proxy) before you allow `--dangerously-skip-permissions`. Allow only inference, authentication, your package registry, and your Git host.
- Keep secrets out of the container. Use short-lived, repository-scoped tokens, and avoid bind-mounting `~/.ssh`, `~/.aws`, or `~/.config/gcloud`.
- Treat the bind-mounted workspace as writable by the agent. Review diffs on the host before you commit.
- Use a separate named volume per project (`${devcontainerId}`) so one repo's agent state does not leak into another.
- Deliver managed settings by server-managed settings or MDM, and set `permissions.disableBypassPermissionsMode` to `"disable"` for non-container machines.
- Pin the Claude Code version in the Dockerfile for reproducible builds, and set `DISABLE_AUTOUPDATER=1`.
- Do not open untrusted repositories in a container that holds your credentials volume.

## Entities

[[claude-code]], [[anthropic]], [[github]].

## Concepts

[[agent-sandboxing]], [[agent-identity-and-credentials]], [[agent-permissions-and-approvals]], [[coding-agent-security]], [[secrets-management]].

## Notable claims & data

- Anthropic states that dev containers give "substantial protections" but are not immune to all attacks.
- No measurements. `docs` evidence.

## Connections

- Complements [[anthropic-sandbox-runtime]] (the OS-level sandbox) and [[anthropic-choose-permission-mode]] (bypass mode advice: containers or VMs only).
- Compare [[openai-inside-the-codex-sandbox]] and [[geminicli-sandboxing-gemini-cli]].
