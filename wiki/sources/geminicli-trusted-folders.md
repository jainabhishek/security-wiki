---
title: Trusted Folders (Gemini CLI)
type: source
created: 2026-12-16
updated: 2026-12-16
author: Gemini CLI documentation team
date: 2026-11-09 (last updated)
source_url: https://geminicli.com/docs/cli/trusted-folders/
source_path: raw/geminicli-trusted-folders.md
source_id: S131
publisher: Gemini CLI docs (geminicli.com)
evidence: docs
edition: Gemini CLI docs as updated 2026-11-09
tags: [gemini-cli, trusted-folders, workspace-trust, safe-mode, project-config, ci]
---

# Trusted Folders (Gemini CLI)

> The Gemini CLI documentation for the folder trust gate, which blocks project-level settings, hooks, MCP servers, and auto-approval until the user approves the folder.

## Summary

Trusted Folders makes Gemini CLI ask before it loads any project configuration from a folder. The feature is off by default. When on, a first-run dialog lists what the folder contains (commands, MCP servers, hooks, skills, setting overrides) and flags dangerous settings. The user picks Trust folder, Trust parent folder, or Don't trust. An untrusted folder runs in "safe mode": project settings, `.env` files, MCP connections, custom commands, extension changes, and tool auto-acceptance are all off. Headless runs in an untrusted folder fail unless a flag or environment variable overrides the check.

## Key points

- Disabled by default. Enable with `security.folderTrust.enabled: true` in the user `settings.json`.
- Decisions are stored in `~/.gemini/trustedFolders.json`. `GEMINI_CLI_TRUSTED_FOLDERS_PATH` moves the file.
- "Trust parent folder" trusts every subdirectory, which widens trust.
- Untrusted folder: no `.gemini/settings.json`, no `.env`, no MCP connections, no custom `.toml` commands, no extension management, no tool auto-acceptance, no automatic memory loading.
- The discovery dialog shows security warnings, such as auto-approved tools or a disabled sandbox.
- Headless runs: `FatalUntrustedWorkspaceError` unless `--skip-trust` or `GEMINI_CLI_TRUST_WORKSPACE=true`. Both trust the workspace for the whole session without prompting.
- Trust order: IDE signal first, then the trust file.
- With the macOS Seatbelt sandbox, trust is resolved before the sandbox starts.

## Practical takeaways

- Turn on `security.folderTrust.enabled` on every developer machine that uses Gemini CLI.
- Do not use "Trust parent folder" on a folder that holds clones of third-party or unreviewed repositories.
- In CI, do not set `GEMINI_CLI_TRUST_WORKSPACE=true` for jobs that check out pull request code from forks or unknown authors.
- Read the discovery list before you trust a folder. Look for hooks, MCP servers, and settings that auto-approve tools.
- Review `~/.gemini/trustedFolders.json` from time to time and remove old entries.
- Pair folder trust with the sandbox in [[geminicli-sandboxing-gemini-cli]].
- Confirm which product your team uses: the page banner says unpaid tier users moved to Antigravity CLI on 2026-06-18.

## Entities

[[gemini-cli]], [[google]].

## Concepts

[[agent-configuration-attacks]], [[agent-permissions-and-approvals]], [[coding-agent-security]], [[mcp-security]], [[agent-sandboxing]].

## Notable claims & data

- No measurements. `docs` evidence.
- The control is opt-in. This is a difference from tools that gate project config by default.

## Connections

- Same idea as the Claude Code workspace trust dialog described in [[anthropic-hooks-reference]] and [[anthropic-connect-claude-code-tools-mcp]].
- Matches the OWASP advice in [[owasp-securing-agentic-applications-v2]] to treat repo-level config as untrusted until approved.
