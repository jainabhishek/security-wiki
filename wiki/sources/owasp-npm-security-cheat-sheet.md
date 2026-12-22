---
title: NPM Security Cheat Sheet
type: source
created: 2026-12-16
updated: 2026-12-16
author: OWASP Cheat Sheet Series
date: living
source_url: https://cheatsheetseries.owasp.org/cheatsheets/NPM_Security_Cheat_Sheet.html
source_path: raw/owasp-npm-security-cheat-sheet.md
source_id: S098
publisher: OWASP Cheat Sheet Series
evidence: community-guide
edition: living page, read 2026-12-16
tags: [owasp, npm, lockfile, ignore-scripts, trusted-publishing, slopsquatting, dependency-confusion]
---

# NPM Security Cheat Sheet

> OWASP's checklist of 13 practices for using and publishing npm packages, from lockfiles and install scripts to trusted publishing and AI-suggested package names.

## Summary

The sheet covers both sides of npm: installing dependencies safely and publishing packages safely. Its core controls are `npm ci` to enforce the lockfile, `ignore-scripts=true` to stop install-time code, scoped private names against dependency confusion, 2FA and OIDC trusted publishing for publishers, and an `npm view` check for AI-suggested package names.

## Key points

- Lockfile: `npm ci` or `yarn install --frozen-lockfile` abort on mismatch.
- Install scripts: set `ignore-scripts=true` in `.npmrc` (repository root in a monorepo). Allowlist with `@lavamoat/allow-scripts`.
- Publishing: `files` allowlist in `package.json`; `--dry-run`; `.npmignore` overrides `.gitignore` when both exist.
- Tokens: classic tokens are revoked. Use OIDC trusted publishing, which also produces provenance. Otherwise use granular, short-lived, read-only tokens.
- Artifact governance: SBOM with CycloneDX, Sigstore signing and verification (check issuer and workflow identity), a private mirror such as Verdaccio.
- Dependency confusion: scoped names, scoped registry in `.npmrc`, reserve names publicly.
- Slopsquatting: confirm AI-suggested packages with `npm view` and add the check to CI.
- Untrusted projects (fake job interview lure): open them only in a disposable VM with no credentials.
- README examples can teach insecure patterns, even when the library is safe.

## Practical takeaways

1. Use `npm ci` in CI. Fail builds when the lockfile and `package.json` differ.
2. Commit `ignore-scripts=true` in the root `.npmrc`. Allowlist the few packages that need scripts.
3. Publish through OIDC trusted publishing. Delete long-lived publish tokens.
4. Name internal packages `@yourorg/...` and map the scope to your private registry in `.npmrc`.
5. Add a CI step that runs `npm view` on each new dependency, and review the diff of `package.json` for AI-added packages.
6. Require 2FA for every npm account that can publish. Run `npm token list` on a schedule.
7. Give candidates and contractors a rule: run unknown projects only in a throwaway VM.

## Entities

[[owasp]], [[sigstore]], [[github]]

## Concepts

[[dependency-management]], [[package-registry-security]], [[package-hallucination]], [[signing-and-provenance]], [[sbom]], [[secrets-management]], [[software-supply-chain-security]]

## Notable claims & data

- Documentation-example risk is attributed to packages with combined weekly downloads above 195 million. The sheet does not name the packages.

## Connections

Related dependency guidance: [[owasp-vulnerable-dependency-management-cheat-sheet]].
