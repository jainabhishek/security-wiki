# Model Context Protocol (Codex docs) — OpenAI (raw capture)

> Source: https://developers.openai.com/codex/mcp (redirected to https://learn.chatgpt.com/docs/extend/mcp)
> Publisher: OpenAI Developers (ChatGPT Learn docs) · Date: undated (live docs)
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200, full page text read; navigation menus skipped) (condensed). This page is configuration documentation. It has no dedicated security section.

## Overview

- MCP lets ChatGPT and Codex use tools and data from other systems. Two paths: build a plugin (Plugin Creator plus Sites hosting), or connect an existing MCP server. A plugin packages an MCP connection for ChatGPT and can include skills.
- ChatGPT web uses remote MCP tools through plugins. The ChatGPT desktop app, Codex CLI, and IDE extension support MCP servers and share one MCP configuration per Codex host.

## Plugin path (ChatGPT Enterprise)

- Workspace settings, Permissions and roles: "Use plugins" is on by default. "Sites access", "Upload plugins", and "Create plugins with MCPs" (needed by the Site owner who publishes an MCP-backed plugin) are off by default.
- Authentication guidance: use the organization's approved method. Keep passwords, API keys, and other secrets out of chat. Sites handles sign-in between ChatGPT and the MCP server. The server still needs an approved connection to the system's API, which limits the records and actions it can reach.
- Sharing: needs "Share plugins" permission. Listing in the workspace directory needs "Publish plugins to workspace". Each person installs and connects with their own account. Record access depends on the server's API connection.
- GPT custom actions do not migrate to plugins. Rebuild them as a new Sites plugin. Tell the builder to leave credentials, secrets, and hidden instructions out of the rebuild prompt.
- A plugin marked Desktop only needs a supported desktop app. A remote MCP server alone does not make a plugin web-compatible.

## Supported MCP features on a Codex host

- STDIO servers (local process), environment variables, Streamable HTTP servers, bearer token authentication, OAuth (including Client ID Metadata Documents, CIMD, and Dynamic Client Registration, DCR), and ChatGPT session authentication for trusted first-party servers.
- Server `instructions` field: Codex reads it at initialization as server-wide guidance. Keep the first 512 characters self-contained.

## Where configuration lives

- `~/.codex/config.toml`, or project-scoped `.codex/config.toml` (trusted projects only). Desktop app: Settings, MCP servers, Add server, Restart. IDE: gear menu, MCP servers. CLI: `codex mcp add <name> --env VAR=VALUE -- <command>`, `codex mcp list`, `codex mcp login <name>` (`--no-browser` for headless terminals), `codex mcp --help`. TUI: `/mcp`.
- Example: `codex mcp add context7 -- npx -y @upstash/context7-mcp`.

## `config.toml` options (table `[mcp_servers.<name>]`)

- STDIO: `command` (required), `args`, `env`, `env_vars` (names to allow and forward; `source = "remote"` reads the remote executor environment), `cwd`.
- Streamable HTTP: `url` (required); `auth` (`oauth` is the default; `chatgpt` uses the ChatGPT session for the trusted first-party origin, with stored OAuth as a fallback); `bearer_token_env_var`; `http_headers`; `env_http_headers`; `http_headers_helper` (a local command that prints JSON headers; cached, refreshed once after a `401` or `403`; explicit bearer tokens and OAuth take precedence). If no credential source resolves, Codex can connect without authentication.
- Other: `environment_id` (default `local`), `startup_timeout_sec` (default `10`), `tool_timeout_sec` (default `60`), `enabled`, `required = true`, `startup_readiness` (`connection` by default, or `catalog`), `enabled_tools` (allow list), `disabled_tools` (deny list, applied after `enabled_tools`), `default_tools_approval_mode` (`auto`, `prompt`, `writes`, `approve`; `writes` prompts for tools not marked read-only), `tools.<tool>.approval_mode`, `tools.<tool>.output_token_limit`.
- `features.mcp_lazy_stdio_startup = false` starts servers with the thread. `mcp_optional_startup_grace_ms` defaults to `1000`.
- Plugin-provided MCP servers: launched from the plugin manifest; user config can set on/off state and tool policy under `plugins.<plugin>.mcp_servers.<server>` (fields `enabled`, `default_tools_approval_mode`, `enabled_tools`, per-tool `approval_mode`). Plugin `.mcp.json` can declare OAuth `clientId`, `callbackUrl`, `callbackPort`.

## OAuth details

- Pre-registered client: `codex mcp add example --url https://mcp.example.com --oauth-client-id my-client`, with `--oauth-client-secret "$MCP_CLIENT_SECRET"` for a confidential client. Codex saves the secret as `mcp_servers.example.oauth.client_secret` in `config.toml`. The page says to keep that file private and out of version control.
- Callback URL: register the exact URL that `codex mcp add` prints. Default `http://127.0.0.1/callback`; loopback ports vary under RFC 8252 section 7.3. `mcp_oauth_callback_url` and `mcp_oauth_callback_port` override. Non-local callback URLs bind to `0.0.0.0`.
- Issuer check: when the authorization server advertises `authorization_response_iss_parameter_supported: true` with a metadata `issuer`, Codex uses a stable callback. A mismatched `iss` is always rejected. A missing `iss` is rejected when issuer support is advertised. Neither exchanges the code. If issuer support is not advertised, Codex appends a server-specific callback ID.
- Scopes: set `mcp_servers.<name>.scopes` or run `codex mcp login <name> --scopes read,write`. Otherwise Codex uses the scopes in the `WWW-Authenticate` challenge, then the protected-resource metadata.
- Registration: Codex picks CIMD automatically when the server sets `client_id_metadata_document_supported: true`, lists `none` in `token_endpoint_auth_methods_supported`, and the callback is a supported loopback URL. Otherwise it uses DCR. A configured client ID skips registration. CIMD documents are at `https://chatgpt.com/oauth/codex/<callback_id>/client.json` (per server) or `https://chatgpt.com/oauth/codex/client.json` (stable, shared). Flag: `--oauth-client-registration cimd|dcr` (default `auto`).

## Work Cloud and enterprise notes

- In Local computer access with Work Cloud, the enterprise `mcp_servers` TOML requirement in Agent Security applies to local executors. Cloud containers keep Work Cloud policies. Local MCP servers may not be available in the cloud.
- Admin-defined MCP hooks can run on the cloud coordinator for supported lifecycle and tool events. Command hooks and hooks from local configuration or plugins are not supported with cloud orchestration. The page says MCP hooks do not give a complete Compliance API audit trail.
- In ChatGPT, workspace administrators control which plugins and tools are available. Web ChatGPT does not read local Codex config files.

## Example servers listed

OpenAI Docs MCP, Context7, Figma (local and remote), Playwright, Chrome DevTools, Sentry, GitHub MCP server.
