---
title: "SLSA specification v1.2"
type: source
created: 2026-12-16
updated: 2026-12-22
author: SLSA community (OpenSSF)
date: 2025-11-24
source_url: https://slsa.dev/spec/v1.2/
source_path: raw/slsa-specification-v1-2.md
source_id: S061
publisher: OpenSSF (SLSA)
evidence: standard
edition: SLSA v1.2 (Approved)
models: []
as_of:
status:
superseded_by: []
tags: [slsa, provenance, build-track, source-track, vsa, attestation]
---

# SLSA specification v1.2

> The SLSA v1.2 specification: the Build Track levels L0 to L3, the new Source Track levels L1 to L4, provenance and VSA attestations, verification steps, and the threat model.

## Summary

SLSA v1.2 (status Approved, released 2025-11-24, backwards compatible with v1.1) defines levels of increasing supply chain assurance in two tracks. The Build Track covers how an artifact is built: L1 provenance exists, L2 a hosted platform signs the provenance, L3 a hardened platform isolates builds and keeps the signing key from build steps. The Source Track, new in v1.2, covers how a source revision is made: L1 version control, L2 preserved history plus Source Provenance, L3 enforced technical controls, L4 two-party review. Source Control Systems issue Source Verification Summary Attestations (Source VSAs). Verifiers check attestations against roots of trust and expectations. The capture read the Build Track pages, the Source Track requirements and verification pages, and the threat overview in full. It read the provenance schema and the threats page only in part (see the raw file header).

## Key points

- Build L0 none; L1 provenance exists (mistakes, documentation); L2 signed provenance from a hosted platform (tampering after the build); L3 hardened platform (tampering during the build).
- Build requirement IDs: producer duties (choose an appropriate build platform, follow a consistent build process, distribute provenance); platform duties (provenance Exists, Authentic, Unforgeable; Hosted; Isolated).
- Build L3 "Isolated" forbids reach to the signing key, cross-build influence, persistence between builds, cache poisoning, and unrecorded remote services. It does not stop a producer from running a risky build.
- Provenance predicate: `https://slsa.dev/provenance/v1` with `buildDefinition` (`buildType`, `externalParameters`, `internalParameters`, `resolvedDependencies`) and `runDetails` (`builder.id`, `metadata`). Unrecognized `externalParameters` should fail verification.
- Distribution: bind attestations to artifacts, publish in at least one place (source release, registry sidecar, or transparency log such as Rekor), keep them immutable.
- Source L1 version control; L2 history and provenance; L3 enforced controls with continuity; L4 two trusted persons agree to each change on a protected branch: the author plus one reviewer, or two reviewers.
- Source VSA fields: `subject.digest`, `subject.annotations.sourceRefs`, `resourceUri`, `verifiedLevels`, `verificationResult`. Organization properties must start with `ORG_SOURCE_`.
- Threat labels A to I: producer, modifying the source (B1 to B4), source code management, external build parameters, build process, artifact publication, distribution channel, package selection, usage.
- SLSA does not address malicious producers (A), typosquatting (H), or default credentials (I) directly.

## Practical takeaways

1. Pick a target Build level per product. Aim for Build L2 first: build on a hosted platform that signs provenance.
2. Ask your CI vendor for evidence of Build L3 isolation (ephemeral build environments, signing key outside build steps) before you claim L3.
3. Publish provenance beside every release artifact, and also record it in a transparency log such as Rekor.
4. When you consume artifacts, keep a map of trusted builder IDs to maximum Build level, check the `subject` digest and `predicateType`, and compare the source repository and `externalParameters` with your expectations.
5. For source, protect `main` and release branches: block force pushes, block tag moves and deletes, keep history, and require two trusted persons for each change on a protected branch: the author plus one reviewer, or two reviewers (the Source L4 control).
6. Remove rule exceptions for review (for example "docs only" exceptions), and deny bot accounts the right to review code.
7. Track when each branch control started. A gap in a control resets its continuity.
8. Use the "assessing build platforms" prompts when you evaluate a build vendor.

## Entities

[[slsa]] · [[openssf]] · [[sigstore]] · [[github]] · [[dependabot]]

## Concepts

[[signing-and-provenance]] · [[software-supply-chain-security]] · [[ci-cd-security]] · [[repository-access-control]] · [[sbom]] · [[dependency-management]] · [[secure-code-review]]

## Notable claims & data

- Release date 2025-11-24; v1.2 backwards compatible with v1.1 (SLSA community statement).
- Source Track levels were reorganized between RC1 and the final release (L2 history and provenance; L3 continuous technical controls).
- The Source VSA `verifiedLevels` list on the page names only `SLSA_SOURCE_LEVEL_0` to `SLSA_SOURCE_LEVEL_3`, while the track defines L1 to L4. The wiki records this as the page's wording, not as a resolved question.
- Build L3 does not cover compromise of the build platform itself, such as a malicious insider (verifying-artifacts page).
- Build Environment Track and Dependency Track are still in development.

## Connections

- Release announcement: [[slsa-announcing-slsa-v1-2]].
- OSS Rebuild produces SLSA provenance for existing packages: [[google-introducing-oss-rebuild-open-source-rebuilt-last]].
- npm and PyPI trusted publishing generate or support provenance: [[npm-trusted-publishing-npm-packages]] and [[pypi-trusted-publishers-security-model-considerations]].
- Source L4 maps to review and branch controls in [[owasp-ci-cd-security-cheat-sheet]].
- CycloneDX attestation predicate type: [[cyclonedx-specification]].
