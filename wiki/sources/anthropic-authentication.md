---
title: Authentication (Claude Code docs)
type: source
created: 2026-12-16
updated: 2026-12-22
author: Anthropic
date: living page (read 2026-12-16)
source_url: https://code.claude.com/docs/en/iam
source_path: raw/anthropic-authentication.md
source_id: S031
publisher: Anthropic (code.claude.com)
evidence: docs
edition: Claude Code docs as read 2026-12-16 (settings named need v2.1.212 to v2.1.318)
tags: [claude-code, credentials, managed-settings, authentication]
---

# Authentication (Claude Code docs)

> Anthropic's documentation of how Claude Code logs in, which credential wins when several exist, and which managed settings limit login by organization or provider.

## Summary

The page describes the login methods for Claude Code: claude.ai accounts, the Claude Console, cloud providers, and a self-hosted gateway. For teams, it explains how an administrator restricts which account and which provider a developer can use. It also lists where Claude Code stores credentials and the order in which it picks a credential when several are present.

## Key points

- Managed settings `forceLoginMethod` and `forceLoginOrgUUID` restrict logins to your organization. `allowedProviders` (v2.1.285 or later) restricts which services a machine can reach.
- These keys do not cover every path. `claude setup-token` and `/install-github-app` enforce only `forceLoginMethod`. Saved Console credentials are not checked at startup. Separately, `forceLoginOrgUUID` makes Claude Code refuse sessions that use `ANTHROPIC_API_KEY`, `ANTHROPIC_AUTH_TOKEN`, or `apiKeyHelper`.
- Server-managed settings reach a developer only after login. So login restrictions must come from device management.
- Credential precedence: cloud provider variables, `ANTHROPIC_AUTH_TOKEN`, `ANTHROPIC_API_KEY`, `apiKeyHelper`, `CLAUDE_CODE_OAUTH_TOKEN`, profile or federation credentials, then `/login` OAuth.
- Storage: macOS Keychain (fallback file), `~/.claude/.credentials.json` with mode `0600` on Linux, a profile-protected file on Windows.
- `apiKeyHelper` supports short-lived, vault-issued tokens.

## Practical takeaways

- Deploy `forceLoginMethod` and `forceLoginOrgUUID` in managed settings through device management (MDM), not only server-managed settings.
- Add `allowedProviders` (for example `["anthropic", "bedrock"]`) so a machine cannot send code to another provider.
- For rotating keys, use `apiKeyHelper` with a vault. Use it only on machines without `forceLoginOrgUUID`, because Claude Code refuses `apiKeyHelper` sessions when that key is set. Do not hard-code `ANTHROPIC_API_KEY` in shell profiles.
- For CI, use `claude setup-token` output in `CLAUDE_CODE_OAUTH_TOKEN`, and treat it as a long-lived secret. Remember it is not limited by `forceLoginOrgUUID`.
- Run `claude auth status --text` to find expiring logins before unattended sessions fail.

## Entities

[[anthropic]], [[claude-code]]

## Concepts

[[agent-identity-and-credentials]], [[secrets-management]], [[coding-agent-security]], [[repository-access-control]]

## Notable claims & data

- Anthropic documents that a credential in `ANTHROPIC_API_KEY` outranks a subscription login once approved.
- The page states the limits of `forceLoginOrgUUID` itself (no check on saved Console credentials).

## Connections

Related Claude Code configuration sources in the wiki: [[anthropic-hooks-reference]], [[anthropic-choose-permission-mode]].
