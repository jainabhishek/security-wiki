# Trusted Folders — Gemini CLI docs (raw capture)

> Source: https://geminicli.com/docs/cli/trusted-folders/
> Publisher: Gemini CLI docs (geminicli.com) · Date: last updated 2026-11-09 (page footer "Last updated: Nov 9, 2026")
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200; the manifest said WebFetch, but the script returned the full text; whole page read; condensed paraphrase).
> The page banner repeats: unpaid tier and Google One users moved from Gemini CLI to Antigravity CLI on 2026-06-18.

## Purpose

- Trusted Folders is a security setting that controls which projects can use the full capabilities of Gemini CLI. It asks the user to approve a folder before the CLI loads any project-specific configuration from it.

## Enabling

- Disabled by default. Enable in the user `settings.json`: `{"security": {"folderTrust": {"enabled": true}}}`.

## Trust dialog

- First run in a folder shows three choices: Trust folder; Trust parent folder (trusts all subdirectories); Don't trust (restricted "safe mode"). The choice is saved in `~/.gemini/trustedFolders.json`.
- In the macOS Seatbelt sandbox the CLI cannot read or write that file, so it resolves trust before starting the sandbox. An existing decision applies without asking. A missing decision prompts in the terminal before the sandbox starts.

## Discovery phase

- Before the choice, the CLI scans the folder and lists: Commands (custom `.toml` definitions), MCP Servers, Hooks, Skills, and Setting overrides. The dialog flags Security Warnings (such as auto-approving tools or disabling the sandbox) and Discovery Errors (such as a malformed `settings.json`).

## Untrusted folder ("safe mode")

- Workspace `.gemini/settings.json` ignored. Project `.env` files ignored. Extension install, update, and uninstall blocked. Tool auto-acceptance disabled (always prompts, even if enabled globally). Automatic memory loading disabled. MCP servers do not connect. Custom commands from `.toml` files not loaded (project and global).

## Headless and CI

- With the feature on and an untrusted folder, a non-interactive run throws `FatalUntrustedWorkspaceError` and exits. Bypass: `--skip-trust` flag or `GEMINI_CLI_TRUST_WORKSPACE=true`, which trusts the workspace for the session. The page links to trust guidance for GitHub Actions in the `run-gemini-cli` repository.

## Other settings

- `GEMINI_CLI_TRUSTED_FOLDERS_PATH` moves the trust file (absolute path). `/permissions` changes the current folder's trust. The trust file lists all rules.
- Trust check order: IDE trust signal first (highest priority) when IDE integration is connected; then the local trust file `~/.gemini/trustedFolders.json`.
