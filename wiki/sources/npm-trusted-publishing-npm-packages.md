---
title: "Trusted publishing for npm packages"
type: source
created: 2026-12-16
updated: 2026-12-16
author: npm Docs contributors
date: living (page last edited 2026-10-06)
source_url: https://docs.npmjs.com/trusted-publishers/
source_path: raw/npm-trusted-publishing-npm-packages.md
source_id: S072
publisher: npm Docs
evidence: docs
edition: living page as read on 2026-12-16; npm CLI 11.5.1+ and Node 22.14.0+; dist-tags need npm CLI 11.21.0+
models: []
as_of:
status:
superseded_by: []
tags: [npm, trusted-publishing, oidc, provenance, staged-publishing]
---

# Trusted publishing for npm packages

> npm's documentation for publishing from CI with OIDC instead of long-lived tokens, including staged publishing, provenance, and limits.

## Summary

Trusted publishing lets one named workflow publish a package using a short-lived OIDC token. It works for GitHub Actions (GitHub-hosted runners), GitLab.com shared runners, and CircleCI cloud. Each package holds up to 10 trusted publishers. A publisher always may run `npm stage publish`, and you choose whether it may also run `npm publish` or `npm dist-tag`. Staged publishing needs a maintainer to approve each release with 2FA. After setup, npm advises turning on "Require two-factor authentication and disallow tokens". Provenance attestations are created by default for public repositories and public packages, not for CircleCI. The page states several date-based defaults for new configurations (2026-05-20 and 2026-09-03). It is product documentation, so the label is `docs`.

## Key points

- Needs npm CLI 11.5.1 or later and Node 22.14.0 or higher. Self-hosted runners are not supported.
- GitHub setup requires `permissions: id-token: write`. Workflow filename must match exactly, with extension, and `repository.url` in `package.json` must match the repository.
- A new configuration must finish a first successful publish within 2 days or it expires. npm does not validate a configuration when you save it.
- Configurations created before 2026-05-20 allow `npm publish` only. After 2026-09-03 new ones allow `npm stage publish`, and direct `npm publish` is a choice.
- Stage-only publisher plus "disallow tokens" is the strongest setup described.
- Provenance is automatic for OIDC publishing from a public repository of a public package (GitHub Actions and GitLab only).
- Use a read-only token for installing private dependencies. Do not use publish tokens in CI.
- `npm stage list`, `view`, `approve`, and `reject` need interactive proof of presence and cannot use OIDC.

## Practical takeaways

1. For each package you publish, add a trusted publisher on npmjs.com that names your release workflow file.
2. In the release workflow, set `id-token: write` and `contents: read`, and set `package-manager-cache: false`.
3. Allow only `npm stage publish` on the publisher, and require a maintainer with 2FA to approve each release.
4. In package settings, choose "Require two-factor authentication and disallow tokens", then revoke old automation tokens.
5. Add a GitHub environment with required reviewers and tag protection rules for release tags.
6. Use read-only granular tokens for `npm ci` when you have private dependencies.
7. Check `repository.url` in `package.json` matches your repository exactly.
8. Audit trusted publisher configurations each quarter.

## Entities

[[github]] · [[openssf]] · [[sigstore]]

## Concepts

[[package-registry-security]] · [[signing-and-provenance]] · [[ci-cd-security]] · [[secrets-management]] · [[software-supply-chain-security]] · [[repository-access-control]]

## Notable claims & data

- Limits: 10 trusted publishers per package; 2 days to finish the first publish.
- Date-based defaults: before 2026-05-20, 2026-09-03 (see the raw capture).
- Page footer: last edited 2026-10-06, 16 contributors.

## Connections

- Implements the plan announced in [[github-strengthening-supply-chain-security-preparing-next-malware]] (bulk OIDC, more providers, staged publishing).
- Same model on PyPI: [[pypi-trusted-publishers-security-model-considerations]] and [[pypi-incident-report-litellm-telnyx-supply-chain-attacks]].
- Provenance link: [[slsa-specification-v1-2]].
