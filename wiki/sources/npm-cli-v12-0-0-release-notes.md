---
title: "npm CLI v12.0.0 release notes"
type: source
created: 2026-12-22
updated: 2026-12-22
author: npm CLI maintainers
date: 2026-07-08
source_url: https://github.com/npm/cli/releases/tag/v12.0.0
source_path: raw/npm-cli-v12-0-0-release-notes.md
source_id: S411
publisher: npm (GitHub)
evidence: docs
edition: npm CLI v12.0.0
models: []
as_of:
status:
superseded_by: []
tags: [npm, install-scripts, dependencies, sbom, breaking-changes]
---

# npm CLI v12.0.0 release notes

> The release notes that state which install-time risks npm v12 blocks by default, and what breaks when you upgrade.

## Summary

npm released v12.0.0 on 2026-07-08. The release blocks the lifecycle scripts of dependencies unless the root package allows them. It also stops installs from git and from remote tarball URLs by default. The notes list other breaking changes, such as the removal of `npm shrinkwrap` and stricter command-line flags. The notes state how the product behaves, so the label is `docs`. They give no measurement of how many attacks the new defaults stop.

## Key points

- Dependency lifecycle scripts are blocked by default. The `allowScripts` policy in the root package permits them.
- `npm install-scripts approve` records approvals. `npm rebuild` then runs the approved scripts.
- `allow-git` and `allow-remote` default to "none".
- `npm-shrinkwrap.json` is no longer read, at the project root or inside dependency tarballs.
- Supported Node versions are `^22.22.2 || ^24.15.0 || >=26.0.0`.
- Unknown and abbreviated flags throw an error. Unknown `.npmrc` settings only warn, unless `strict-npmrc` is on.

## Practical takeaways

1. Check the Node version on each machine and CI image, then upgrade to npm v12.
2. After the first install, review each blocked script. Approve only the ones you need with `npm install-scripts approve`, then run `npm rebuild`.
3. Keep `allow-git` and `allow-remote` at "none". Replace git and URL dependencies with registry versions.
4. Rename a root `npm-shrinkwrap.json` to `package-lock.json` before you upgrade, because npm v12 ignores the old file.
5. Test CI scripts that parse `npm --json` output or pass abbreviated flags.
6. If you store CycloneDX SBOMs, expect the `name`, `bom-ref`, and `purl` of some components to change.

## Entities

[[github]] · [[cyclonedx-specification]]

## Concepts

[[dependency-management]] · [[package-registry-security]] · [[software-supply-chain-security]] · [[sbom]]

## Notable claims & data

- The npm registry listed 12.2.3 as the latest version on 2026-12-22.
- Note from this wiki, not from the release notes: the new default is not a sandbox. Review a script before you approve it.

## Connections

- Confirms the plan in [[github-disrupting-supply-chain-attacks-npm-github-actions]], which announced these defaults and gave no release date.
- [[npm-trusted-publishing-npm-packages]] covers the publisher side.
