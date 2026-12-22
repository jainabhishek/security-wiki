---
title: "Software Supply Chain Security Best Practices v2"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Marina Moore (post); CNCF TAG Security (paper)
date: 2024-11-08
source_url: https://tag-security.cncf.io/blog/software-supply-chain-security-best-practices-v2/
source_path: raw/cncf-software-supply-chain-security-best-practices-v2.md
source_id: S082
publisher: CNCF TAG Security
evidence: community-guide
edition: v2 (announced 2024-11-08)
tags: [supply-chain, best-practices, in-toto, tuf, slsa, reproducible-builds]
---

# Software Supply Chain Security Best Practices v2

> The CNCF TAG Security white paper that lists supply chain controls by stage, from source code to deployment, with persona-based reading paths.

## Summary

The blog post announces v2 of the white paper and links to the paper text. v2 adds personas, VEX, audit data handling, and cryptographic proof that steps ran, and trims build-system detail. The paper groups its advice into Source Code, Materials, Build Pipelines, Artifacts, and Deployments and Distribution. The capture covers the post and the paper's scope, introduction, persona guidance, and main sections. Deployment sections were skimmed by heading.

## Key points

- The paper cites Juniper Research ($45 billion cost in 2023, over $80 billion projected by 2026) and Verizon DBIR 2024 (68 percent year-over-year growth in supply chain attacks). These come from other sources.
- Developer starting point: keep dependencies current, accept automated update PRs, and run `npm audit` or an equivalent.
- Source: independent two-party review (author cannot approve), secret scanning in pre-commit, pre-receive, or CI, MFA, SSH keys, short-lived machine credentials.
- Materials: SBOM and VEX from suppliers, SBOM generated at rebuild (SPDX or CycloneDX), restrict build machines to approved sources.
- Build: pipeline as code, single-use build workers, minimal network access, reproducible builds with comparison across separate builders, sign every step, use in-toto and SLSA with Open Policy Agent.
- Artifacts and deployment: TUF for signing and freshness, key rotation and revocation, admission controllers.

## Practical takeaways

- Require a second reviewer who is not the author on every protected branch.
- Add secret scanning at pre-commit and in CI.
- Run builds on single-use workers with minimal network access.
- Emit an SBOM and signed provenance for each release, and verify them at deploy time.
- Track the paper's list as a checklist for a first supply chain program. Start with dependency updates.

## Entities

[[openssf]], [[slsa]], [[sigstore]], [[nist-ssdf]].

## Concepts

[[software-supply-chain-security]], [[dependency-management]], [[sbom]], [[signing-and-provenance]], [[ci-cd-security]], [[secrets-management]], [[repository-access-control]].

## Notable claims & data

- The paper says the first white paper was referenced by NIST SSDF.
- Out of scope in the paper: threat modeling, hardware supply chain, incident response, compliance.

## Connections

Overlaps with [[nist-sp-800-204d-strategies-integration-software-supply]], [[openssf-principles-package-repository-security]], and [[github-secure-supply-chain-consumption-framework]], which the paper recommends for ingesting open source.
