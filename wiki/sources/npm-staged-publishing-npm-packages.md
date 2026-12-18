---
title: Staged publishing for npm packages
type: source
created: 2026-12-16
updated: 2026-12-16
author: npm Docs
date: living page (last edited 2026-11-10)
source_url: https://docs.npmjs.com/staged-publishing/
source_path: raw/npm-staged-publishing-npm-packages.md
source_id: S092
publisher: npm Docs
evidence: docs
edition: npm CLI 11.15.0 or later, Node 22.14.0 or higher
tags: [npm, package-registry, publishing, 2fa, trusted-publishing]
---

# Staged publishing for npm packages

> The npm documentation page for `npm stage publish`, a registry feature that holds a new package version in a staging area until a maintainer approves it with 2FA.

## Summary

Staged publishing splits "upload" from "go live". A maintainer or a CI job runs `npm stage publish`. npm stores the package version in a staging area. The version is not public. A person with publish access then reviews it and approves it with two-factor authentication (2FA). Only after approval does the version appear on the registry. The feature needs npm CLI 11.15.0 or later and Node 22.14.0 or higher. It also works together with trusted publishing (OIDC) from CI/CD: the pipeline stages, a human approves.

## Key points

- `npm stage publish` does not require 2FA. Approval does, in the CLI (`npm stage approve <stage-id>`) and on npmjs.com.
- Review commands: `npm stage list [<package-spec>]`, `npm stage view <stage-id>`, `npm stage download <stage-id>` (to inspect the tarball).
- A new package gets a public placeholder version `0.0.0-stage`. The staged version and its contents stay hidden until approval.
- Prerequisites: publish access to the package and 2FA on the account.
- Batch approve or reject on npmjs.com: up to 100 versions, one version per package, one 2FA challenge. The page says batch actions are rolling out gradually.
- Batch actions are independent. A failed version does not roll back the successful ones. Approve is disabled while automated validation of a selected version runs.
- With trusted publishing, a CI pipeline can stage, and a maintainer must still approve with 2FA.

## Practical takeaways

- For packages you publish to npm, move the release job from `npm publish` to `npm stage publish`. Keep the approval step with a human who has 2FA.
- In the approval step, run `npm stage download <stage-id>` and compare the tarball with the expected build before you run `npm stage approve <stage-id>`.
- Combine this with trusted publishing: the CI job holds no long-lived token, and a stolen CI credential can stage a version but cannot publish it.
- Check that your runners have npm CLI 11.15.0 or later and Node 22.14.0 or higher before you change the workflow.
- Limit the set of accounts that can approve. Require 2FA on each one.

## Entities

npm (the registry) has no entity page in the plan. Related: [[github]] (npm is a GitHub service).

## Concepts

[[package-registry-security]], [[signing-and-provenance]], [[ci-cd-security]], [[software-supply-chain-security]], [[repository-access-control]].

## Notable claims & data

- Batch limit: 100 package versions, one version per package, one 2FA challenge per batch.
- Placeholder version for a new package: `0.0.0-stage` (public).
- The page is `docs` evidence: it states how the registry behaves. It gives no data on how many attacks the feature stops.

## Connections

- Extends [[owasp-software-supply-chain-security-cheat-sheet]], which recommends strong access control and review before release.
