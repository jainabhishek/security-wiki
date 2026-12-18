---
title: "Immutable releases"
type: source
created: 2026-12-16
updated: 2026-12-16
author: GitHub
date: unknown
source_url: https://docs.github.com/en/code-security/concepts/supply-chain-security/immutable-releases
source_path: raw/github-immutable-releases.md
source_id: S091
publisher: GitHub Docs
evidence: docs
edition: Living page, read 2026-12-16
tags: [releases, integrity, git-tags, github]
---

# Immutable releases

> GitHub documentation for releases whose assets and Git tag cannot change after publication.

## Summary

When a repository or organization enables immutable releases, a published release locks its Git tag to one commit and locks its assets. Nobody can move or delete the tag while the release exists, and nobody can modify or delete the assets. GitHub also creates a release attestation (tag, commit SHA, and assets) that consumers can verify. After you delete an immutable release, you cannot reuse its tag name, and a new repository with the old name cannot reuse the old tags. Titles, release notes, and the pre-release and latest flags stay editable.

## Key points

- Locked: tag and assets. Not locked: title, notes, pre-release and latest flags.
- A release attestation is generated automatically.
- Protects against repository resurrection: tags from immutable releases stay unusable after the repository is deleted and recreated.
- Recommended order: create a draft, attach all assets, then publish.
- The release page shows "Immutable".

## Practical takeaways

- Enable immutable releases for repositories that publish binaries or archives.
- Change release workflows to create a draft, upload all assets, and then publish. A workflow that adds assets after publishing will fail.
- Verify downloads against the release attestation in install scripts and deploy jobs.
- Make a fix by publishing a new version, not by replacing assets.

## Entities

[[github]].

## Concepts

[[repository-access-control]], [[signing-and-provenance]], [[software-supply-chain-security]], [[package-registry-security]].

## Notable claims & data

- GitHub says immutability blocks injection of malware into current releases. This is a vendor claim about the feature's design.

## Connections

Complements [[github-artifact-attestations]]. The unpublish and name-reuse rules mirror Level 2 of [[openssf-principles-package-repository-security]].
