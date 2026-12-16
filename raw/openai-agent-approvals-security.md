# Agent approvals & security (Codex docs) — OpenAI Developers (raw capture)

> Source: https://developers.openai.com/codex/agent-approvals-security
> Publisher: OpenAI Developers · Date: undated live docs, read 2026-12-16
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200, full text read; site navigation menu skipped; condensed paraphrase).

## Overview

- By default the Codex agent runs with network access off. Locally, an OS-enforced sandbox limits file and network access. Approval settings decide when Codex needs permission and who reviews the request. (Codex Security, the repository-scanning product, is a separate page.)
- Two layers: sandbox mode (what Codex can do technically) and approval policy (when it needs approval to run a command, use the network, or act outside the sandbox; a human or Auto-review answers).
- Sandbox by surface: Codex Cloud (Legacy) uses isolated OpenAI containers with a two-phase runtime: setup may use the network to install dependencies; the agent phase runs offline unless internet access is enabled; cloud secrets exist only during setup and are removed before the agent phase. Codex CLI and the IDE extension use OS-level enforcement; defaults: no network and writes limited to the workspace.
- `Auto` preset (`--sandbox workspace-write --ask-for-approval on-request`): Codex reads, edits, and runs commands in the working directory automatically; it asks to edit outside the workspace or to use the network. `read-only` mode (via `/permissions`) for planning.
- Codex also asks approval for app (connector) tool calls with side effects. A destructive annotation always requires approval, unless the tool advertises a read annotation, which takes priority.

## Retired `untrusted` approval policy

- `approval_policy = "untrusted"` is no longer supported and can stop the client from starting. Replace with `sandbox_mode = "read-only"` and `approval_policy = "on-request"` (or `codex --sandbox read-only --ask-for-approval on-request`). To keep the strict rule, omit `approval_policy` and set `[projects."/path/to/project"] trust_level = "untrusted"` in `~/.codex/config.toml`; this also disables project-local configuration. Managed `allowed_approval_policies` must include `untrusted` to permit it.

## Safety monitoring and paused tasks

- The page says GPT-6 Astra includes asynchronous safety monitoring in Codex and ChatGPT that can pause a task on potentially unsafe model behavior. A pause can come after the triggering activity, and it does not replace sandboxing, permissions, or review. Where the findings and resume flow exists, review before resuming. In Codex CLI and mobile, and with zero data retention, Modified Abuse Monitoring, or non-US data residency, full findings and resume are not available and the task ends. Safety monitoring checks model behavior over a task; automatic approval review checks single actions before they run.

## Network access

- In `workspace-write`, network stays off unless `[sandbox_workspace_write] network_access = true`. Enable the `network_proxy` feature to constrain command traffic by domain: `[features.network_proxy] enabled = true` and `domains = { "api.openai.com" = "allow", "example.com" = "deny" }`. For one run: `-c 'features.network_proxy=true' -c 'sandbox_workspace_write.network_access=true'`.
- Matrix: network off plus proxy on, nothing happens (network stays off); network on plus proxy off, unrestricted outbound; network on plus proxy on, outbound limited to the policy. The feature does not grant access by itself. Permission profiles (`default_permissions`, `[permissions.<name>.network]`) work the same way; omit the proxy feature and the allow rule restricts nothing.
- Admin `experimental_network` requirements in `requirements.toml` are separate and do not turn on network when the sandbox keeps it off. A managed command allowlist covers commands that use the managed proxy; full sandbox escalation, if allowed and approved, can bypass the proxy. Test ordinary and escalated commands.
- Domain rules: allowlist first. Exact hosts match themselves. `*.example.com` matches subdomains but not the apex. `**.example.com` matches both. Global `*` allow matches any public host not denied (treat as broad). `deny` always beats `allow`; global `*` is valid only for allow.
- Local and private destinations: `allow_local_binding = false` (default) blocks loopback, link-local, and private addresses. Exact local IP or `localhost` allow rules are exceptions; wildcards do not count. Hostnames that resolve to private IPs stay blocked.
- DNS rebinding: best-effort DNS and IP classification before allowing a hostname; failed or timed-out lookups and non-public results are blocked. This reduces but does not remove rebinding risk; enforce egress controls at a lower layer if hostile DNS is in scope.
- Dangerous settings: `dangerously_allow_non_loopback_proxy = true` (exposes proxy listeners) and `dangerously_allow_all_unix_sockets = true` (bypasses the Unix socket allowlist). Both default false.
- Defaults table for `network_proxy` (off by default): `enabled=false`; `domains` unset (no external destinations until `allow` rules); `unix_sockets` unset; `allow_local_binding=false`; `enable_socks5=true`; `enable_socks5_udp=true`; `allow_upstream_proxy=true`.
- The command proxy does not filter web search, app or connector calls, MCP server connections, browser or Computer Use activity, Codex cloud tasks, or the client's own model and authentication traffic. For managed users, combine with `allowed_web_search_modes`, approved `mcp_servers`, and feature requirements.
- Web search: `web_search = "cached"` (default, a pre-indexed OpenAI-maintained set, lowering live-content injection exposure), `"live"` (same as `--search`), `"disabled"`, and `"indexed"`. With `--yolo` or another full-access setting, web search defaults to live. Treat web results as untrusted.

## Defaults and recommendations

- On launch Codex detects version control. Version-controlled folders get `Auto`; non-version-controlled folders get `read-only`. It may start `read-only` until the directory is trusted. The workspace includes the current directory and temp directories such as `/tmp`; `/status` lists them.
- Protected paths inside writable roots (recursive, read-only): `<root>/.git` (directory or file; and the resolved path of a `gitdir:` pointer file), `<root>/.agents`, `<root>/.codex`, `<root>/.aws` when they exist as directories.
- Without approval prompts: `--ask-for-approval never` (`-a never`) works with all sandbox modes. For no sandbox and no prompts use `--sandbox danger-full-access` or `--dangerously-bypass-approvals-and-sandbox` (`--yolo`). A granular policy `approval_policy = { granular = { sandbox_approval, rules, mcp_elicitations, request_permissions, skill_approval } }` keeps some prompt categories interactive and rejects others.
- Automatic approval review: set `approvals_reviewer = "auto_review"` (default `"user"`) with an interactive approval policy such as `on-request` or granular. The reviewer checks requests to run outside the sandbox, use the network, or use app and MCP tools, and `request_permissions` prompts; a command rule can require review inside the sandbox. Policy checks for data exfiltration, credential probing, persistent security weakening, and destructive actions. Low and medium risk can proceed if policy allows; critical risk is denied; high risk needs enough user authorization and no deny rule. If a review cannot complete or be interpreted, the action does not run. Timeouts are reported separately. Decisions show as Auto-review approved, denied, or timed out. Admins can set a default reviewer or require manual or automatic review.
- Combinations: Auto preset; safe read-only browsing (`--sandbox read-only --ask-for-approval on-request`); read-only non-interactive CI (`--sandbox read-only --ask-for-approval never`); Auto-review mode (`--sandbox workspace-write --ask-for-approval on-request -c approvals_reviewer=auto_review`); dangerous full access (`--yolo`, marked "Elevated Risk"). For non-interactive use, `codex exec --sandbox workspace-write`.
- `config.toml` example: `approval_policy = "on-request"`, `sandbox_mode = "read-only"`, `allow_login_shell = false` (optional hardening), optional `[sandbox_workspace_write] network_access = true`. Profiles are files such as `~/.codex/full_auto.config.toml` selected with `codex --profile <name>`.
- Test the sandbox: `codex sandbox macos [--permissions-profile <name>] [--log-denials] [COMMAND]...`; `codex sandbox linux ...`; `codex sandbox windows ...`. Alias: `codex debug`, `codex sandbox seatbelt`, `codex sandbox landlock`.

## OS-level sandbox

- macOS: Seatbelt through `sandbox-exec -p` with a profile matching `--sandbox`. Linux: `bwrap` plus `seccomp` by default. Windows: MXC, with `elevated` and `unelevated` as legacy fallbacks; WSL2 uses the Linux sandbox; WSL1 was supported through Codex `0.114` and dropped from `0.115` when the Linux sandbox moved to `bwrap`. IDE extension setting: `"chatgpt.runCodexInWindowsSubsystemForLinux": true`. Windows `config.toml`: `[features] prefer_mxc = true` plus a fallback in `windows.sandbox`.
- In Docker the sandbox may fail if the container blocks the namespace, setuid `bwrap`, or `seccomp` operations. Then make the container the boundary and run `codex` with `--sandbox danger-full-access` inside it.
- Dev Containers: they give substantial but not complete protection. With `danger-full-access` or `--dangerously-bypass-approvals-and-sandbox` inside the container, a malicious project can exfiltrate anything available in the container, including Codex credentials. Use only with trusted repositories and monitor activity.

## Version control

- Work on a feature branch with a clean `git status`. Prefer patch workflows (`git diff`, `git apply`). Commit often. Treat Codex output like any PR: targeted verification, diff review, decisions in commit messages.

## Monitoring and telemetry (OpenTelemetry, opt-in, off by default)

- `[otel]` block: `environment` (`dev`, `staging`, `prod`), `exporter` (`none`, `otlp-http`, `otlp-grpc`), `log_user_prompt = false` (keep false unless policy permits storing prompts). `exporter = "none"` keeps instrumentation but sends nothing.
- Events: `codex.conversation_starts`, `codex.api_request`, `codex.sse_event`, `codex.websocket_request`, `codex.websocket_event`, `codex.user_prompt` (length; content redacted unless enabled), `codex.tool_decision` (approved or denied, source configuration or user), `codex.tool_result`. Metrics include `codex.api_request`, `codex.sse_event`, `codex.websocket.request`, `codex.websocket.event`, `codex.tool.call` with `.duration_ms`.
- Guidance: route telemetry only to collectors you control; set retention and access limits; treat tool arguments and outputs as sensitive; review `history.persistence` and `history.max_bytes` if you do not want transcripts under `CODEX_HOME`; with network off, OTel export cannot reach the collector unless allowed; review events for approval and sandbox changes.

## Managed configuration

- Enterprise admins set Codex security settings in Managed configuration (separate page). For local computer access with Work Cloud, local and cloud execution policies are separate: MDM and legacy managed-device requirements take precedence over Agent Security, which takes precedence over the device's system requirements file. Keep orchestrator controls such as approvals and web search in Global policy. Test local and cloud controls separately, and test an allowed and a blocked action in each execution environment.
