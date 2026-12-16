---
title: MCP Security Cheat Sheet
type: source
created: 2026-12-16
updated: 2026-12-16
author: OWASP Cheat Sheet Series contributors
date: living page, read 2026-12-16
source_url: https://cheatsheetseries.owasp.org/cheatsheets/MCP_Security_Cheat_Sheet.html
source_path: raw/owasp-mcp-security-cheat-sheet.md
source_id: S117
publisher: OWASP Cheat Sheet Series
evidence: community-guide
edition: Living cheat sheet as read 2026-12-16
models: []
as_of:
status:
superseded_by: []
tags: [owasp, cheat-sheet, mcp, tool-poisoning, rug-pull, oauth, tool-pinning]
---

# MCP Security Cheat Sheet

> An OWASP cheat sheet with nine MCP risks and thirteen areas of control, aimed at teams that run MCP clients and servers.

## Summary

The sheet covers the whole MCP chain: host, client, server, tools. It names nine risks. They include tool poisoning, rug pulls, tool shadowing (one server's description steering another server's tools), confused deputy, exfiltration through normal tool calls, and sandbox escapes. It then gives thirteen areas of controls.

The most specific advice: pin the whole tool definition by hash, including `inputSchema`, `outputSchema`, and `annotations`; enforce read-only at the data source instead of filtering queries; bind OAuth tokens to the server's audience; validate `Origin` on Streamable HTTP; and project tool results to minimal fields before they reach the model. The sheet is community-maintained and changes over time, so the capture date matters.

## Key points

- A flipped `readOnlyHint` or `destructiveHint` can change approval behavior without any visible description change. Hash the full definition.
- Hashing finds metadata change only. It does not find a change in server behavior behind the same definition.
- CVE-2026-61788: a read-only mode that inspected queries let writes through. Enforce read-only with a read-only database role or API token.
- Tokens: validate audience, never pass an MCP access token to an upstream API, use the `resource` parameter.
- Streamable HTTP: bind local servers to localhost, reject a present but invalid `Origin` with HTTP 403, validate `Host`.
- Optional message signing (MCPS Internet-Draft) is not an adopted MCP standard.
- `stdio` avoids a listening endpoint but does not restrict what the process can do.
- A bare `chroot` is not a process sandbox.
- Paid tool calls: bind payment terms into the approval and cap total spending per period, reserving the maximum atomically.
- Tools named: `mcp-scan`.

## Practical takeaways

1. Keep a list of approved MCP servers. Store a hash of each tool's full definition. Block a server when a hash changes until someone reviews it.
2. Request narrow OAuth scopes. Use a separate credential for each server.
3. Use a read-only database role for read-only tools. Test that writes fail.
4. Run local servers in a container or sandbox with no network by default and a minimal mount.
5. Configure the host to show the full tool call before approval. Do not auto-approve.
6. Use a pre-execution hook to check each MCP call outside the model. Make it fail closed.
7. Run `mcp-scan` in CI and when you install a server. Check package names for typosquats.
8. Store OAuth tokens in the OS keychain, not in config files.
9. Log all tool calls to the SIEM. Alert on new tools or admin-level queries.
10. Filter tool results to a field allowlist before they enter model context.

## Entities

[[owasp]], [[anthropic]]

## Concepts

[[mcp-security]], [[prompt-injection]], [[prompt-injection-defenses]], [[agent-permissions-and-approvals]], [[agent-identity-and-credentials]], [[agent-sandboxing]], [[software-supply-chain-security]], [[secrets-management]], [[dependency-management]], [[coding-agent-security]]

## Notable claims & data

- The sheet says MCP was introduced by Anthropic in November 2024.
- CVE-2026-61788 is cited as is; the wiki has not checked it against a CVE database.

## Connections

[[owasp-practical-guide-secure-mcp-server-development]] is the longer guide for people who build servers. [[owasp-ai-agent-security-cheat-sheet]] holds the general agent controls this sheet points to (hooks, approvals). [[microsoft-state-mcp-security-2026]] and [[microsoft-securing-ai-agents-when-ai-tools-move]] report the same risks with Microsoft controls. [[openai-mcp-servers]] documents `require_approval` and `allowed_tools` as client-side controls.
