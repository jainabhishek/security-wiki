---
title: "Push protection (about)"
type: source
created: 2026-12-16
updated: 2026-12-16
author: GitHub Docs
date: living (read 2026-12-16)
source_url: https://docs.github.com/en/code-security/secret-scanning/introduction/about-push-protection
source_path: raw/github-push-protection.md
source_id: S071
publisher: GitHub Docs
evidence: docs
edition: living page as read on 2026-12-16 (AI-detected secrets in public preview)
models: []
as_of:
status:
superseded_by: []
tags: [secret-scanning, push-protection, github, secrets]
---

# Push protection (about)

> GitHub's documentation of how push protection blocks pushes that contain secrets, which secret types and push surfaces it covers, and how bypasses and alerts work.

## Summary

Push protection checks each push for secrets and blocks it before the secret enters the repository. It covers four kinds of secret: partner patterns, generic patterns (private keys, connection strings), custom patterns, and AI-detected generic secrets such as passwords (public preview). It applies to command line pushes, GitHub UI commits, file uploads, REST API requests, and GitHub MCP server use on public repositories. Repository-level protection is off by default and needs GitHub Secret Protection. User-level protection is on by default but only for public repositories on GitHub.com. Bypass needs write access by default and creates an alert and an audit log entry. The URL in the manifest redirected to the concept page of the same name. The page is product documentation, so the label is `docs`.

## Key points

- Repository push protection: off by default; set by repository admin, organization owner, security manager, or enterprise owner.
- User push protection: on by default, public repositories only, no alert on bypass unless the repository level is also on.
- Bypass reasons: "used in tests" (closed alert), "false positive" (closed alert), "I'll fix it later" (open alert).
- Delegated bypass lets you limit who may bypass and who approves requests, and lets you exempt trusted actors.
- Generic patterns need an extra setting at repository and organization level.
- A free report on GitHub Team and Enterprise shows existing leaked secrets and how many push protection could have stopped.

## Practical takeaways

1. Enable push protection at the organization level for all repositories, and include generic patterns.
2. Turn on delegated bypass. Send bypass requests to the security team instead of allowing any writer to bypass.
3. Watch for bypass alerts. Treat an open "I'll fix it later" alert as a secret to rotate now.
4. Add custom patterns for your own token formats, such as internal API keys.
5. Run the free leaked-secret report first, to see the size of the problem before you roll out.
6. Try AI-detected secrets in a pilot repository; check its billing first.
7. Keep a local pre-commit scanner as a second layer, since push protection only sees pushes to GitHub.

## Entities

[[github]]

## Concepts

[[secrets-management]] · [[repository-access-control]] · [[secure-development-lifecycle]] · [[mcp-security]]

## Notable claims & data

- The page lists "Interactions with the GitHub MCP server (public repositories only)" as a covered push surface.
- The page claims AI detection finds unstructured secrets that no regular expression reliably matches (`docs`, GitHub's statement; no accuracy data given).
- The capture could not read the per-cell marks in the push surface table.

## Connections

- Complements detection and rotation guidance in [[owasp-secrets-management-cheat-sheet]].
- Pipeline-side secret handling is in [[owasp-ci-cd-security-cheat-sheet]].
- Stolen CI secrets in practice: [[github-trivy-ecosystem-supply-chain-temporarily-compromised]].
