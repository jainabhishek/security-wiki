# codex/docs/sandbox.md and the Codex "Agent approvals & security" page — OpenAI (raw capture)

> Source: https://github.com/openai/codex/blob/main/docs/sandbox.md
> Publisher: OpenAI (GitHub repository openai/codex) · Date: undated (live repo)
> Captured: 2026-12-16 via `tools/fetch_text.py` (condensed paraphrase).
> Pages read: https://github.com/openai/codex/blob/main/docs/sandbox.md (and its raw file; both are a 3-line stub); https://developers.openai.com/codex/security (redirects to learn.chatgpt.com; this is the "Codex Security" scanning product page, not the sandbox page; skimmed); https://developers.openai.com/codex/agent-approvals-security (redirects to https://learn.chatgpt.com/docs/agent-approvals-security; the page that holds the substance, read in full).

## The named file
- `docs/sandbox.md` has 3 lines. Its heading is "Sandbox & approvals". It only points readers to https://developers.openai.com/codex/security. That link now leads to the Codex Security (code scanning) product page, which says that for permissions and sandbox controls of Codex itself you should read "Agent approvals and security". So the substance below comes from that page.

## Two layers
- Sandbox mode: what Codex can do technically (where it writes, network access) when it runs model-written commands.
- Approval policy: when Codex needs permission to run a command, use the network, or act outside the sandbox. A reviewer is the user, or an AI reviewer ("Auto-review").
- Default: agent runs with network off. Locally an OS-enforced sandbox limits files and network. Defaults for CLI and IDE extension: no network, writes limited to the active workspace (current directory and temp directories such as `/tmp`; `/status` lists them).
- Presets: `Auto` is `--sandbox workspace-write --ask-for-approval on-request`. Codex edits and runs commands in the workspace on its own, and asks for edits outside it or commands needing network. `read-only` is for chat and planning (switch with `/permissions`). On launch Codex recommends `Auto` for version-controlled folders and `read-only` otherwise, and may start read-only until you trust the directory.
- Retired setting: `approval_policy = "untrusted"` is no longer supported and can stop clients from starting. Replace with `sandbox_mode = "read-only"` and `approval_policy = "on-request"`. To keep strict command approval, add `[projects."/path/to/project"] trust_level = "untrusted"` in `~/.codex/config.toml` (this also disables project-local config).
- Run without prompts: `--ask-for-approval never` (`-a never`) works with any sandbox mode. `--sandbox danger-full-access` or `--dangerously-bypass-approvals-and-sandbox` removes both; use caution. `approval_policy = { granular = { ... } }` keeps some prompt categories (sandbox approvals, execpolicy rules, MCP prompts, `request_permissions`, skill scripts) interactive and rejects the rest.
- Destructive app or MCP tool calls always need approval when the tool advertises a destructive annotation (a read annotation takes priority).
- Protected paths inside writable roots (recursive, read-only): `.git` (and the resolved target if it is a `gitdir:` pointer file), `.agents`, `.codex`, `.aws`.
- Codex Cloud (legacy): isolated OpenAI-managed containers; setup phase may use the network, the agent phase is offline by default; secrets exist only in setup and are removed before the agent phase.

## Network controls
- `workspace-write` keeps the network off unless `[sandbox_workspace_write] network_access = true`.
- `features.network_proxy` constrains command traffic by domain rules. It does nothing when the network is off; network on without the proxy is unrestricted. Domain rules are allowlist-first: exact hosts; `*.example.com` (subdomains only); `**.example.com` (apex and subdomains); `deny` always beats `allow`; global `*` allows any public host not denied. Example: `domains = { "api.openai.com" = "allow", "example.com" = "deny" }`.
- Defaults: `enabled=false`; `domains` unset (nothing allowed until you add rules); `unix_sockets` unset; `allow_local_binding=false` (blocks loopback, link-local, private destinations, even for hostnames that resolve to them); `enable_socks5=true`; `enable_socks5_udp=true`; `allow_upstream_proxy=true`; `dangerously_allow_non_loopback_proxy=false`; `dangerously_allow_all_unix_sockets=false`.
- DNS rebinding: best-effort check blocks failed lookups and non-public resolutions. It reduces but does not remove rebinding risk. If hostile DNS is in scope, enforce egress at a lower layer.
- The proxy does not filter web search, app or connector calls, MCP connections, browser or Computer Use, cloud tasks, or the client's model and authentication traffic. Managed users combine it with `allowed_web_search_modes`, approved `mcp_servers`, and feature requirements.
- Web search: default `web_search = "cached"` (OpenAI-maintained index, lowers prompt-injection exposure); `"live"` (also `--search`) or `"disabled"`. With `--yolo` or full access, search defaults to live. Treat web results as untrusted.
- Managed policy order for local execution: MDM and legacy managed-device requirements, then Agent Security, then the device's system requirements file. Approved full sandbox escalation can bypass the command proxy, so test ordinary and escalated commands.

## Monitoring and auto-review
- "GPT-6 Astra" includes asynchronous safety monitoring in Codex and ChatGPT. It can pause a task, possibly after the triggering activity, and does not replace sandboxing or review. Findings and resume are not available in Codex CLI and mobile, or with zero data retention, Modified Abuse Monitoring, or non-US data residency; the task ends.
- Auto-review: `approval_policy = "on-request"` with `approvals_reviewer = "auto_review"` sends eligible requests (outside-sandbox commands, network, app and MCP tools, `request_permissions`) to a reviewer agent that checks for data exfiltration, credential probing, persistent security weakening, and destructive actions. Low and medium risk can proceed; critical risk is denied; high risk needs user authorization and no deny rule. If the review fails or cannot be read, the action does not run. `approvals_reviewer = "user"` returns review to the user.
