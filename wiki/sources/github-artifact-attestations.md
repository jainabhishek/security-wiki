---
title: "Artifact attestations"
type: source
created: 2026-12-16
updated: 2026-12-16
author: GitHub
date: unknown
source_url: https://docs.github.com/en/actions/concepts/security/artifact-attestations
source_path: raw/github-artifact-attestations.md
source_id: S090
publisher: GitHub Docs
evidence: docs
edition: Living page, read 2026-12-16; describes SLSA v1.0
tags: [attestations, provenance, sigstore, slsa, github-actions]
---

# Artifact attestations

> GitHub documentation for signed build provenance on Actions builds, which gives SLSA v1.0 Build Level 2 and, with reusable workflows, Level 3.

## Summary

An artifact attestation is a signed claim about how a build was made. It names the workflow, repository, organization, environment, commit SHA, and triggering event, with data from the OIDC token. It can include an SBOM. GitHub signs it through Sigstore. Public repositories use the Sigstore Public Good Instance and a public transparency log. Private repositories use GitHub's own instance, which has no transparency log. GitHub says attestations alone give SLSA v1.0 Build Level 2, and reusable workflows can reach Build Level 3. The docs warn that an attestation does not prove an artifact is secure.

## Key points

- Contents: workflow link; repository, organization, environment, commit SHA, trigger; OIDC token data; optional SBOM.
- SLSA v1.0 Build Level 2 from attestations alone. Build Level 3 needs a shared reusable workflow that isolates the build from the calling workflow.
- Public repositories write a copy of the bundle to a public immutable transparency log. Private repositories do not.
- Sign releases, binaries, packages, and manifests that carry content hashes. Do not sign frequent test builds or individual source or documentation files.
- Verify with `gh attestation verify`. Attestations without verification give no benefit.
- An attestation links to source and build instructions. You still define and check your own policy.

## Practical takeaways

- Add attestation generation to the release workflow for each artifact you ship.
- Add `gh attestation verify` to the deploy step or install script, and fail if it does not pass.
- Move builds into one shared reusable workflow owned by a security or platform team to aim for SLSA Build Level 3.
- Decide in writing what policy a verified attestation must meet, such as the expected repository and workflow.
- Remember private repositories get no public transparency log.

## Entities

[[github]], [[sigstore]], [[slsa]].

## Concepts

[[signing-and-provenance]], [[sbom]], [[ci-cd-security]], [[software-supply-chain-security]].

## Notable claims & data

- GitHub calls attestations "unfalsifiable". That is the vendor's wording and depends on the signing and verification setup.
- Evidence label `docs`: describes product behavior as of the read date.

## Connections

Implements the evidence generation that [[nist-sp-800-204d-strategies-integration-software-supply]] asks for in CI. Answers CICD-SEC-9 in [[owasp-top-10-ci-cd-security-risks]]. Pairs with [[github-immutable-releases]] for release integrity.
