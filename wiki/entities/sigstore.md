---
title: Sigstore
type: entity
subtype: product
created: 2026-12-16
updated: 2026-12-22
tags: [signing, provenance, supply-chain, openssf]
---

# Sigstore

> An open-source system for signing software artifacts and checking those signatures, with keyless signing tied to an identity and a public transparency log.

## Overview

Sigstore lets a publisher sign an artifact without holding a long-lived key. The tools named in the sources are `cosign` (signs and verifies containers and other artifacts) and Rekor (the transparency log, which records an `IntegratedTime` for each entry) ([[openssf-concise-guide-developing-more-secure-software]], [[github-trivy-ecosystem-supply-chain-temporarily-compromised]]). The sources used here do not give a Sigstore version or a project history.

## Key facts

- GitHub artifact attestations use Sigstore. Public repositories use the Sigstore Public Good Instance and a public, immutable transparency log. Private repositories use GitHub's own instance, which has no transparency log and federates only with GitHub Actions ([[github-artifact-attestations]]).
- The OpenSSF guide tells you to sign important releases with standard tools, for example `cosign` ([[openssf-concise-guide-developing-more-secure-software]]).
- SLSA v1.2 lets a verifier set roots of trust that map a Sigstore identity (or a public key) to the maximum SLSA level it can attest. The example names `slsa-github-generator` ([[slsa-specification-v1-2]]). Source Level roots of trust can also use a Sigstore identity ([[slsa-specification-v1-2]]).
- Trivy incident (2026-03-19, advisory 2026-03-21): the advisory shows how to verify an earlier good release (v0.69.2) after the attack. You run `cosign verify-blob` with an expected certificate identity and issuer, then check the signing time (2026-03-01, before the attack) ([[github-trivy-ecosystem-supply-chain-temporarily-compromised]]).
- npm: the OWASP npm cheat sheet shows `sigstore.sign` and `sigstore.verify` with a check of both certificate issuer and identity ([[owasp-npm-security-cheat-sheet]]). npm trusted publishing on GitLab uses an ID token with audience `sigstore` ([[npm-trusted-publishing-npm-packages]]).
- OWASP lists Sigstore among code signing options, and warns that signing processes can be attacked ([[owasp-ci-cd-security-cheat-sheet]], [[owasp-top-10-ci-cd-security-risks]]).
- OWASP LLM Top 10 2026 points to model signing with OpenSSF Model Signing and Sigstore. It says signing proves origin and integrity, not safety ([[owasp-top-10-llm-applications-2026]]).
- OpenAI reports (`vendor-claim`) that Sigstore is among the first projects in its Patch the Planet program ([[openai-daybreak-tools-securing-every-organization-world]], [[openai-patch-planet-daybreak-initiative-support-open-source]]).

## Relationships

- Concepts: [[signing-and-provenance]], [[software-supply-chain-security]], [[ci-cd-security]], [[sbom]], [[package-registry-security]].
- Standards: SLSA ([[slsa-specification-v1-2]]).
- Neighbors: [[openssf-scorecard]] (its Signed Releases check is rated High), [[dependabot]].

## Appears in

- [[github-artifact-attestations]]
- [[github-trivy-ecosystem-supply-chain-temporarily-compromised]]
- [[slsa-specification-v1-2]]
- [[openssf-concise-guide-developing-more-secure-software]]
- [[npm-trusted-publishing-npm-packages]]
- [[owasp-npm-security-cheat-sheet]]
- [[owasp-ci-cd-security-cheat-sheet]]
- [[owasp-software-supply-chain-security-cheat-sheet]]
- [[owasp-top-10-ci-cd-security-risks]]
- [[owasp-top-10-llm-applications-2026]]
- [[openai-daybreak-tools-securing-every-organization-world]]
- [[openai-patch-planet-daybreak-initiative-support-open-source]]

## Contradictions / open questions

- Several source pages link to this page but their captured text does not name Sigstore: the CISA SBOM minimum elements, the CNCF supply chain guide, and the PyPI trusted publishers page. They are not listed above.
- Private repositories: GitHub's private Sigstore instance has no public transparency log ([[github-artifact-attestations]]). Public logs are what let others detect a signature made after a compromise. The sources do not discuss the trade-off.
- Signing proves who built an artifact, not that it is safe. OWASP says this for models ([[owasp-top-10-llm-applications-2026]]). The Trivy case shows a signing time is useful for checking an old release, not for trusting a new one.
- The SLSA v1.2 Source VSA `verifiedLevels` names levels 0 to 3, but the Source Track defines levels 1 to 4. The capture agents did not resolve this ([[slsa-specification-v1-2]]).
