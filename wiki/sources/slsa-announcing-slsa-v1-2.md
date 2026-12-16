---
title: "Announcing SLSA v1.2"
type: source
created: 2026-12-16
updated: 2026-12-16
author: SLSA Community
date: 2025-11-24
source_url: https://slsa.dev/blog/2025/11/announce-slsa-v1.2
source_path: raw/slsa-announcing-slsa-v1-2.md
source_id: S062
publisher: SLSA community (slsa.dev)
evidence: standard
edition: SLSA v1.2
models: []
as_of:
status:
superseded_by: []
tags: [slsa, release-announcement, source-track]
---

# Announcing SLSA v1.2

> The SLSA community announces version 1.2 on 2025-11-24 and says the new Source Track is the main change.

## Summary

The post announces the release of SLSA v1.2. It names the Source Track as the major addition. The Source Track covers threats in the authoring, reviewing, and management of source code. v1.2 is backwards compatible with v1.1. The release ends the Community Specification maturation process, after release candidate feedback. Work continues on a Build Environment Track and a Dependency Track. The post is short and gives no level definitions.

## Key points

- Release date: 2025-11-24.
- New in v1.2: the Source Track.
- Compatibility: backwards compatible with v1.1.
- Future tracks in development: Build Environment Track, Dependency Track.

## Practical takeaways

1. If you target SLSA v1.1 Build levels, you do not need to change that work for v1.2.
2. Add source controls (reviews, protected branches) to your SLSA plan, since the Source Track now exists.
3. Watch the Build Environment and Dependency tracks. They are not finished, so do not require them from suppliers yet.

## Entities

[[slsa]] · [[openssf]]

## Concepts

[[signing-and-provenance]] · [[software-supply-chain-security]] · [[repository-access-control]]

## Notable claims & data

- Backwards compatibility with v1.1 is stated by the SLSA community, not tested by any outside party.
- Manifest says the capture method was WebFetch. Plain `fetch_text.py` also returned the full post.

## Connections

- The specification landing page is [[slsa-specification-v1-2]].
