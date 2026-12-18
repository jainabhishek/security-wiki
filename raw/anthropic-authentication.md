# Authentication (Claude Code docs) — Anthropic (raw capture)

> Source: https://code.claude.com/docs/en/iam (redirects to https://code.claude.com/docs/en/authentication)
> Publisher: Anthropic (code.claude.com) · Date: living page, read 2026-12-16
> Captured: 2026-12-16 via `tools/fetch_text.py` (condensed paraphrase). The page is long; the sections on login, team setup, login restriction, credential storage, and precedence were read. The tail on profiles and federation was read only in part.

## Log in to Claude Code
- Run `claude`. A browser opens for login on first launch. Login is skipped when `ANTHROPIC_API_KEY` is set and approved, or when `claude auth login` ran earlier.
- Account types: Claude Pro/Max/Ultra, Claude for Teams or Enterprise, Claude Console, cloud providers (Amazon Bedrock, Google Cloud Agent Platform, Microsoft Foundry), a self-hosted Claude apps gateway (corporate SSO), and the Enterprise Admin Console.
- `/logout` logs out. `CLAUDE_CONFIG_DIR` gives each account its own settings, history, and login (example alias `claude-work`).
- The login prompt can still appear because of: expired sign-in, `forceLoginOrgUUID`, `forceLoginMethod`, or a version older than v2.1.290.

## Team authentication
- Claude for Teams: self-service, SSO, server-managed settings. Claude for Enterprise adds domain capture, role-based permissions, and the compliance API.
- Claude Console: bulk invite or SSO. Roles: "Claude Code" (can create only Claude Code API keys) and "Developer" (any API key).
- Keyless Console sign-in (v2.1.242 or later): option "(recommended)" stores an OAuth token as an Anthropic profile and creates no API key. Option "(legacy)" creates an API key. Unset `ANTHROPIC_API_KEY` before keyless sign-in.
- To stop the keyless option on managed machines, deploy `forceLoginOrgUUID` in managed settings. Claude Code then refuses sessions that use `ANTHROPIC_API_KEY`, `ANTHROPIC_AUTH_TOKEN`, or `apiKeyHelper`. Claude Code also refuses a session when a profile and an API key both exist.

## Restrict login to your organization
- Set `forceLoginMethod` (`"claudeai"`, `"console"`, `"gateway"`) and `forceLoginOrgUUID` (one ID or an array) in managed settings. Claude Code exits at startup if the claude.ai login belongs to an unlisted organization.
- Limits: Claude Code does not check the organization of a saved Console credential at startup. `claude setup-token` and `/install-github-app` enforce only `forceLoginMethod`, so they can mint a token in another organization. Gateway sign-in is not checked against `forceLoginOrgUUID`.
- A developer gets server-managed settings only after login, so these keys cannot redirect a first login. Deploy them with device management. From v2.1.212 every login path applies `forceLoginMethod`.
- `allowedProviders` (v2.1.285 or later) lists the services a managed machine may use, for example `["anthropic", "bedrock"]`. `"customEndpoint"` allows a gateway. A list set only in server-managed settings is a convenience, not enforcement.

## Credential management
- macOS: encrypted Keychain; if the write fails, `~/.claude/.credentials.json` with mode `0600`. Linux: `~/.claude/.credentials.json`, mode `0600`. Windows: `%USERPROFILE%\.claude\.credentials.json`, protected by profile directory ACLs.
- `CLAUDE_CONFIG_DIR` moves the file and keys the Keychain entry to that directory.
- `apiKeyHelper` runs a script that returns a key (for rotating or vault-issued tokens). A warning shows after 10 seconds. Failure after three attempts gives "Your apiKeyHelper script is failing".
- `claude auth status --text` shows `Sign-in ends:` (v2.1.318 or later). A warning shows when a login is near its end. Unattended sessions disconnect when the login ends.

## Authentication precedence (first match wins)
1. Cloud provider credentials (`CLAUDE_CODE_USE_BEDROCK`, `CLAUDE_CODE_USE_VERTEX`, `CLAUDE_CODE_USE_FOUNDRY`).
2. `ANTHROPIC_AUTH_TOKEN` (Bearer header).
3. `ANTHROPIC_API_KEY` (`X-Api-Key` header; asked once in interactive mode; always used with `-p`).
4. `apiKeyHelper` output.
5. `CLAUDE_CODE_OAUTH_TOKEN` (long-lived token from `claude setup-token`, for CI).
6. Anthropic profile and federation credentials (`ANTHROPIC_PROFILE`; Workload Identity Federation with `ANTHROPIC_FEDERATION_RULE_ID` and `ANTHROPIC_ORGANIZATION_ID`).
7. Subscription OAuth from `/login`.
- A gateway sign-in replaces items 2 to 7. Cloud sessions always use subscription credentials.
- A stale `ANTHROPIC_API_KEY` from a disabled organization can break login. Run `unset ANTHROPIC_API_KEY` and check `/status`.
