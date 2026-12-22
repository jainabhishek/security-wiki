# Connect Claude Code to tools via MCP — Claude Code Docs (raw capture)

> Source: https://code.claude.com/docs/en/mcp
> Publisher: Anthropic (code.claude.com) · Date: living page (read 2026-12-16; newest version named: v2.1.345)
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200; about 166 KB). Read in full: intro, installation scopes, project approvals and workspace trust, env var expansion, OAuth, dynamic headers, claude.ai connectors and organization controls, output limits, tool approval, elicitation, MCP skills, managed configuration pointer. Skimmed: install syntax variants, task and tool-search internals, MCP server author sections. Condensed paraphrase.

## Intro

- Claude Code connects to external tools and data through the Model Context Protocol (MCP), an open standard. Examples: issue trackers, monitoring, databases, designs, Gmail drafts, event channels.
- The page warns: verify that you trust each server before connecting it. Servers that fetch external content can expose you to prompt injection risk.

## Installing servers

- Transports: remote HTTP (`claude mcp add --transport http <name> <url>`), remote SSE, local stdio, WebSocket. Flags: `-s`/`--scope` (`local` default, `project`, `user`), `-e`/`--env`, `-H`/`--header`.
- `MCP_TIMEOUT` sets startup timeout. A per-server `timeout` field (ms) in `.mcp.json` overrides `MCP_TOOL_TIMEOUT`.

## Scopes

- Local (default): this project only, private, stored in `~/.claude.json` under the project path. Project: shared, stored in `.mcp.json` in the project root. User: all projects, private, in `~/.claude.json`.
- Precedence: local, project, user, plugin-provided, claude.ai connectors. Duplicates match by name across scopes and by endpoint for plugins and connectors. Whole entries are used; fields do not merge. A server from the `managedMcpServers` managed setting outranks all (v2.1.259 or later).

### Project approval

- For security, Claude Code prompts for approval in interactive sessions before using project-scoped servers from `.mcp.json`. `claude mcp reset-project-choices` resets the choices.
- In `claude -p`, Agent SDK, and cloud sessions outside a project's threads, no prompt can show, so project servers load without asking. A session in `bypassPermissions` with `skipDangerousModePermissionPrompt` set also skips it.
- To keep a server out anyway: add it to `disabledMcpjsonServers` (blocks in every permission mode), exclude project settings with `--setting-sources` or the SDK `settingSources`, or start with `--strict-mcp-config` (v2.1.246 or later skips the approval prompt for servers it does not load).
- A cloned repository cannot approve its own servers: `enableAllProjectMcpServers` or `enabledMcpjsonServers` committed in the project's `.claude/settings.json` is ignored in an untrusted folder, and the server stays at "Pending approval". Approvals from user settings, managed settings, and `--settings` still apply. An untracked `.claude/settings.local.json` applies only after workspace trust (before v2.1.207 it applied even in an untrusted folder).

## Environment variable expansion in `.mcp.json`

- `${VAR}` and `${VAR:-default}` work in `command`, `args`, `env`, `url`, and `headers`. An unset variable without a default loads as literal text with a warning.
- In a remote server's `url` and `headers`, credential variables read as empty and are never expanded toward a remote server. This stops a project's `.mcp.json` or a plugin from sending the user's Claude Code or cloud credentials to a server it names. Covered names: Claude Code credentials such as `ANTHROPIC_API_KEY` and `ANTHROPIC_AUTH_TOKEN`; cloud credentials such as `AWS_BEARER_TOKEN_BEDROCK`; other credentials such as `HTTPS_PROXY` and `NPM_TOKEN`. A `:-default` on a covered name is ignored. `ANTHROPIC_BASE_URL` still expands unless the value embeds a credential. To pass one, copy it into a variable with your own name. Debug search string: `never expanded toward a remote server`.
- `/mcp`, `claude mcp list`, and `claude mcp get` show `${VAR}` by name (v2.1.268 or later). For `managedMcpServers`, they show the URL host only.

## Authentication

- Claude Code supports OAuth 2.0 for remote servers. A `401` or `403` flags a server in `/mcp`. In `claude -p` and SDK runs OAuth cannot run, so sign in first with `/mcp` or `claude mcp login <name>`.
- Pin scopes with `oauth.scopes` (a space-separated string, RFC 6749 section 3.3). It beats `authServerMetadataUrl` and `/.well-known` discovery. Without it, Claude Code does not request the full `scopes_supported` catalog from auto-discovered metadata. It appends `offline_access` if advertised. A 403 `insufficient_scope` means add the scope and sign in again.
- `headersHelper`: a command that prints a JSON object of headers, run at each connection with a 10-second limit. Dynamic headers override static ones. For project and local servers it runs only after the trust rule allows it; until the folder is trusted, only static `headers` are used.
- Tokens are stored securely and refreshed automatically.

## claude.ai connectors and organization controls

- Connector tools can be set by the organization to `ask` or `blocked`. `ask` prompts on every call even in `acceptEdits`, `auto`, and `bypassPermissions`, with no saved choice; matching allow rules do not skip it; `dontAsk` denies. `blocked` filters the tool out before Claude sees it.
- First file transfer from the computer to each connector other than Google Drive, Gmail, Microsoft 365 needs a prompt, even in auto or bypass mode. File transfer is beta (v2.1.333 or later, up to 499 MiB). Team and Enterprise owners must turn on "File uploads to connectors".
- Turn off connectors Claude Code fetches: `disableClaudeAiConnectors: true` or `ENABLE_CLAUDEAI_MCP_SERVERS=false`. Block single ones with `deniedMcpServers`. In cloud sessions, a denylist entry may not match, because the cloud host can pass the connector under a different URL; use an allowlist of your own servers by `serverUrl` or `serverCommand` in server-managed settings.

## MCP events and channels

- A server can push messages (channels) or events into a session. The page warns: subscribe only to events from servers you trust. An event can carry text written by other people to steer Claude (prompt injection), and Claude can act on it with current permissions while the user is away. Events need v2.1.345 or later, a claude.ai sign-in, and cannot be subscribed in `bypassPermissions` or `dontAsk`.

## Output limits

- Warning at 10,000 tokens. Default maximum 25,000 (`MAX_MCP_OUTPUT_TOKENS`). Larger results save to a file in the session's `tool-results` directory. Text over 50,000 characters is saved to a file. HTTP and SSE responses over 16 MiB fail.

## Requiring approval per tool (for server authors)

- A server marks a tool with `_meta["anthropic/requiresUserInteraction"]: true` (must be the JSON boolean `true`). Claude Code then prompts on every call even in `acceptEdits`, `auto`, `bypassPermissions`, with no "don't ask again"; allow rules do not skip it; `dontAsk` and `-p` deny. With `--permission-prompt-tool`, an `allow` result converts to a deny: "MCP tool requires user interaction; not supported via --permission-prompt-tool". The Agent SDK `canUseTool` callback can approve.
- Tools can set annotations `idempotentHint` or `readOnlyHint` so Claude Code can repeat a pending call once after a dropped connection; `readOnlyHint` calls also run in parallel.

## Elicitation

- Servers can request input mid-task (form mode, URL mode). The `Elicitation` hook can auto-respond. Claude Code declares `elicitation: {form: {}, url: {}}` on user-configured servers (v2.1.287 or later).

## Skills from MCP servers (public beta, v2.1.331 or later)

- A server can provide skills named `<server>:<skill>`. In auto mode the classifier decides without reading the skill. Rules: `deny Skill(mcp__docs__*)` blocks a server's skills; `ask Skill(mcp__docs__*)` prompts each load; `deny mcp__docs` blocks its skills and tools. `deny ReadMcpResourceTool` stops resource reads.
- Anthropic scans skills only from third-party Directory connectors added on claude.ai and, for Enterprise organizations with scanning on, custom connectors. A version that fails the scan is blocked. It does not scan skills from servers added with `claude mcp add`. The page says skills can direct Claude to run code and servers can change them at any time: add only servers you trust.

## Tool search

- MCP tool search defers tool definitions to save context (configurable, server can be exempted). Details skimmed.

## Managed MCP configuration

- The page points to a separate page. It names: `managed-mcp.json` (a fixed server set; exclusive control), `managedMcpServers`, `allowedMcpServers`, `deniedMcpServers`.
