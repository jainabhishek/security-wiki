---
title: SLSA (Supply-chain Levels for Software Artifacts) v1.2
type: entity
subtype: other
created: 2026-12-16
updated: 2026-12-16
tags: [slsa, provenance, supply-chain, openssf, attestation]
---

# SLSA (Supply-chain Levels for Software Artifacts) v1.2

> An OpenSSF specification of levels of supply chain assurance for builds and source.

## Overview

SLSA v1.2 has status Approved and was released on 2025-11-24. It is backwards compatible with v1.1, a statement by the SLSA community ([[slsa-specification-v1-2]], [[slsa-announcing-slsa-v1-2]]). Evidence label: `standard`.

## Key facts

- Build Track: L0 none. L1 provenance exists. L2 a hosted platform signs the provenance. L3 a hardened platform isolates builds and keeps the signing key from build steps ([[slsa-specification-v1-2]]).
- Source Track (new in v1.2): L1 version control. L2 history and Source Provenance. L3 enforced technical controls. L4 two-party review of protected branches ([[slsa-specification-v1-2]]).
- Source Control Systems issue Source Verification Summary Attestations (Source VSAs). No VSA means Source Level 0 ([[slsa-specification-v1-2]]).
- Build L3 does not cover compromise of the build platform itself, such as a malicious insider ([[slsa-specification-v1-2]]).
- SLSA does not directly address a malicious producer, typosquatting, or default credentials ([[slsa-specification-v1-2]]).
- A Build Environment Track and a Dependency Track are still in development ([[slsa-announcing-slsa-v1-2]]).
- GitHub says artifact attestations alone give SLSA v1.0 Build L2, and reusable workflows can reach L3. That page describes v1.0, not v1.2 ([[github-artifact-attestations]]).
- Google reports that OSS Rebuild publishes SLSA provenance for rebuilt PyPI, npm, and Crates.io packages, and claims Build L3 without maintainer action. This is a `vendor-claim` ([[google-introducing-oss-rebuild-open-source-rebuilt-last]]).

## Relationships

- Maintained by [[openssf]]. Uses [[sigstore]] signing in GitHub's implementation ([[github-artifact-attestations]]).
- Concept pages: [[signing-and-provenance]], [[software-supply-chain-security]], [[ci-cd-security]], [[repository-access-control]], [[sbom]].
- The Source L4 control maps to branch and review rules ([[slsa-specification-v1-2]]).
- NIST SP 800-204D and the CNCF paper tie CI/CD tasks to SLSA ([[nist-sp-800-204d-strategies-integration-software-supply]], [[cncf-software-supply-chain-security-best-practices-v2]]).
- SP 800-218A names SLSA as one way to track model provenance ([[nist-sp-800-218a-secure-software-development-practices]]).

## Appears in

- [[slsa-specification-v1-2]]
- [[slsa-announcing-slsa-v1-2]]
- [[github-artifact-attestations]]
- [[google-introducing-oss-rebuild-open-source-rebuilt-last]]
- [[cncf-software-supply-chain-security-best-practices-v2]]
- [[nist-sp-800-204d-strategies-integration-software-supply]]
- [[openssf-concise-guide-developing-more-secure-software]]
- [[owasp-software-supply-chain-security-cheat-sheet]]
- [[owasp-top-10-ci-cd-security-risks]]
- [[ncsc-guidelines-secure-ai-system-development]]

## Contradictions / open questions

- The Source VSA `verifiedLevels` field lists `SLSA_SOURCE_LEVEL_0` to `SLSA_SOURCE_LEVEL_3`, but the Source Track defines L1 to L4. The spec pages read do not resolve this ([[slsa-specification-v1-2]]).
- The wiki read the threats page and the provenance schema only in part ([[slsa-specification-v1-2]]).
