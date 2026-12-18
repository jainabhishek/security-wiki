# Development containers — Claude Code Docs (raw capture)

> Source: https://code.claude.com/docs/en/devcontainer
> Publisher: Anthropic (code.claude.com) · Date: living page (read 2026-12-16)
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200; whole page read; condensed paraphrase).

## Intro and warning

- A dev container (containers.dev) gives every engineer an identical isolated environment. With Claude Code installed in it, commands Claude runs execute inside the container. File edits appear in the local repository.
- Anthropic's warning: no system is immune to all attacks. With `--dangerously-skip-permissions`, a dev container does not stop a malicious project from exfiltrating anything reachable inside the container, including the Claude Code credentials in `~/.claude`. Use dev containers only with trusted repositories, and monitor Claude's activity.
- Do not mount host secrets such as `~/.ssh` or cloud credential files into the container. Prefer repository-scoped or short-lived tokens.
- Works with VS Code, GitHub Codespaces, JetBrains IDEs, Cursor.

## Add Claude Code

- Use the Claude Code Dev Container Feature: `.devcontainer/devcontainer.json` with `"features": {"ghcr.io/anthropics/devcontainer-features/claude-code:1.0": {}}` and an image such as `mcr.microsoft.com/devcontainers/base:ubuntu`. The `:1.0` tag pins the install script, not the Claude Code release. The feature installs the latest Claude Code, which auto-updates by default.
- If the Node.js install fails, add `ghcr.io/devcontainers/features/node:1` first.
- Rebuild the container, run `claude`, sign in. For Bedrock, Google Cloud's Agent Platform, or Foundry, pass credentials as environment variables through `containerEnv`, a Codespaces secret, or workload identity, not by mounting credential files from the host.

## Persist authentication and settings

- Claude Code stores its token, user settings, and session history in `~/.claude`, and account details, personal MCP servers, and per-project trust in `~/.claude.json`.
- Mount a named volume at `~/.claude` and set `CLAUDE_CONFIG_DIR` to the same path (example `source=claude-code-config,target=/home/node/.claude,type=volume`, `containerEnv: {"CLAUDE_CONFIG_DIR": "/home/node/.claude"}`). Use `${devcontainerId}` in the volume name to isolate state per project.
- In Codespaces, carry authentication with `ANTHROPIC_API_KEY` or a `CLAUDE_CODE_OAUTH_TOKEN` from `claude setup-token`, stored as a Codespaces secret.

## Enforce organization policy

- Claude Code reads `/etc/claude-code/managed-settings.json` on Linux at the highest precedence. Copy it in from the Dockerfile.
- Anyone with write access to the repository can change that Dockerfile step. For policy engineers cannot bypass by editing repository files, deliver managed settings through server-managed settings or MDM.
- `containerEnv` examples: `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC: "1"` (also disables feature-flag evaluation, so Remote Control and similar features stop working) and `DISABLE_AUTOUPDATER: "1"`.
- To pin a version, install with `npm install -g @anthropic-ai/claude-code@X.Y.Z` in the Dockerfile instead of the feature, and set `DISABLE_AUTOUPDATER=1`.
- Put MCP servers at project scope in `.mcp.json`. Add remote server domains to the network allowlist.

## Restrict network egress

- Limit outbound traffic to the domains Claude Code needs (see the network access requirements page). The reference container has `init-firewall.sh`, which limits egress to allowed destinations. It needs `NET_ADMIN` and `NET_RAW` capabilities through `runArgs`. These are not required for Claude Code itself; use your own network controls instead if you prefer.

## Run without permission prompts

- The container runs Claude Code as a non-root user, so `--dangerously-skip-permissions` is possible. The CLI rejects the flag as root, so check `remoteUser`.
- Skipping prompts removes review. Claude can still change any file in the bind-mounted workspace (visible on the host) and reach anything the container's network policy allows. Pair the flag with egress restrictions.
- Alternatives: auto mode (classifier review). Block the flag organization-wide with `permissions.disableBypassPermissionsMode: "disable"` in managed settings.

## Reference container

- `anthropics/claude-code` `.devcontainer/` has `devcontainer.json` (volume mounts, `runArgs` capabilities, VS Code extensions, `containerEnv`), a Dockerfile, and `init-firewall.sh`. Anthropic calls it a working example, not a maintained base image.

## Next steps (links named)

- Set up Claude Code for your organization; server-managed settings; monitor usage and audit activity (OpenTelemetry); network access requirements; telemetry opt-out; the `.claude` directory; sandbox environments (compares dev containers with the built-in Bash sandbox, custom containers, VMs); security model; permission modes.
