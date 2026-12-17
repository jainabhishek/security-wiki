# Staged publishing for npm packages — npm Docs (raw capture)

> Source: https://docs.npmjs.com/staged-publishing/
> Publisher: npm Docs · Date: living page (page footer: last edited 2026-11-10)
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200, condensed paraphrase).

## Overview (no heading)

- Staged publishing adds an approval step before a package goes live on the npm registry.
- Instead of `npm publish`, a maintainer runs `npm stage publish`. This sends the package to a staging area.
- A maintainer must then review the staged package and approve it with two-factor authentication (2FA). 2FA works in the CLI or on npmjs.com.
- It works for new and existing packages. For a package that does not exist yet, npm publishes a public placeholder version `0.0.0-stage`. The staged version and its contents stay private until approval.
- Requirements: npm CLI 11.15.0 or later, Node 22.14.0 or higher.

## How staged publishing works

Three steps: stage a package, review a staged package, approve a staged package.

## Prerequisites

- Publish access to the package.
- 2FA enabled on the npm account.

## Stage a package

- Go to the package root and run `npm stage publish`.
- `npm stage publish` does not require 2FA.

## Review a staged package

- CLI: `npm stage list [<package-spec>]` lists staged packages you can access.
- CLI: `npm stage view <stage-id>` shows details of one staged package.
- CLI: `npm stage download <stage-id>` downloads the staged tarball for inspection.
- Web: the Staged Packages tab on npmjs.com.

## Approve a staged package

- CLI: `npm stage approve <stage-id>` publishes the package to the live registry.
- Web: review the package in the Staged Packages tab, then click Approve.
- Both routes prompt for 2FA.

## Approve or reject staged packages in batches

- On npmjs.com, a maintainer can approve or reject many staged versions with one confirmation and one 2FA challenge. Each batch applies one action to all selected versions.
- The page says batch actions are rolling out gradually and may not be on every account yet.
- Select versions: open the Staged Packages tab in account settings. The list shows package names, versions, dist-tags, publishers, and SHASUMs. Use Add to batch, Filter by package, Load more. Selected versions show under Batched; others under Available.
- Batch limits: up to 100 package versions per batch; one version per package; Approve is disabled while a selected version is still in automated validation.
- Confirm: Approve (N) publishes the selected versions. Reject (N) removes them without publishing. A dialog lists every package and version.
- Progress statuses: Waiting, Processing, Succeeded, Failed.
- Batch actions are independent. If one version fails, others can succeed. Successful actions are not rolled back.
- If the dialog shows an expired authorization or an unconfirmed result, refresh and check state before starting a new batch. A Retry option checks completion again.

## Using staged publishing with trusted publishers

- With trusted publishing (OIDC) from CI/CD, a pipeline can stage a package. A maintainer must still review and approve it with 2FA.
- Related pages: "Trusted publishing for npm packages", "Generating provenance statements".
