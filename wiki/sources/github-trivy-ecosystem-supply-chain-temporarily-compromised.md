---
title: "Trivy ecosystem supply chain temporarily compromised (GHSA-69fq-xp46-6x23, CVE-2026-33634)"
type: source
created: 2026-12-16
updated: 2026-12-21
author: Aqua Security (advisory published by itaysk)
date: 2026-03-21
source_url: https://github.com/aquasecurity/trivy/security/advisories/GHSA-69fq-xp46-6x23
source_path: raw/github-trivy-ecosystem-supply-chain-temporarily-compromised.md
source_id: S058
publisher: Aqua Security (GitHub Security Advisory)
evidence: advisory
edition: Trivy v0.69.4 to v0.69.6; trivy-action before 0.35.0; setup-trivy before 0.2.6
models: []
as_of:
status:
superseded_by: []
tags: [supply-chain, incident, github-actions, trivy, tag-hijacking, credential-theft]
---

# Trivy ecosystem supply chain temporarily compromised (GHSA-69fq-xp46-6x23, CVE-2026-33634)

> Aqua Security's advisory on how an attacker turned the Trivy scanner, its GitHub Actions, and its Docker images into credential stealers in March 2026.

## Summary

Aqua Security reports that on 2026-03-19 an attacker with stolen credentials released a malicious Trivy v0.69.4, force-pushed 76 of 77 tags in `trivy-action`, and replaced all 7 tags in `setup-trivy`. On 2026-03-22 the attacker also pushed malicious Docker Hub images v0.69.5 and v0.69.6. The advisory gives exposure windows (3 to 12 hours), lists who is and is not affected, explains the root cause, and tells users how to check and clean up. The advisory has severity Critical, CVE-2026-33634, and CWE-506 (Embedded Malicious Code). This is the maintainer's own advisory, so the label is `advisory`. The timeline comes from Aqua's own audit logs, and outsiders cannot check it.

## Key points

- Root cause: an earlier compromise (late February 2026) was followed by a credential rotation that was not atomic. The attacker may have used a valid token to take the newly rotated secrets during a rotation window of a few days.
- Tag hijacking: mutable tags in `trivy-action` and `setup-trivy` let one force-push change what every user's workflow ran.
- The stealer ran before the real scan. It read `Runner.Worker` memory through `/proc/<pid>/mem` and swept 50+ file paths for cloud, SSH, Kubernetes, Docker, and `.env` secrets.
- Safe by design: SHA pins to a safe commit, image digests, source builds, and releases under GitHub immutable releases (v0.69.3, `trivy-action` 0.35.0) were not affected.
- Verification: `cosign verify-blob` and `cosign verify` with the Sigstore bundle show v0.69.2 was signed 2026-03-01, before the attack.
- Cleanup: rotate all reachable secrets, audit runs from 2026-03-19 to 2026-03-20, and search for repositories named `tpcp-docs`.

## Practical takeaways

1. Pin every third-party action to a full commit SHA, and pin container images by digest.
2. Turn on immutable releases for the repositories where you publish releases or actions.
3. When you rotate credentials after an incident, revoke all of them at the same time. The non-atomic rotation may have given the attacker a second chance here.
4. Search your organization for repositories that match known attacker patterns (here, `tpcp-docs-*`) and review workflow logs inside the exposure window.
5. Verify signed release artifacts with `cosign verify-blob` against the expected workflow identity and OIDC issuer.
6. Give CI jobs only short-lived, narrow credentials, so a stealer on a runner finds little.

## Entities

[[github]] · [[sigstore]] · [[osv]]

## Concepts

[[software-supply-chain-security]] · [[ci-cd-security]] · [[signing-and-provenance]] · [[secrets-management]] · [[incident-response]] · [[dependency-management]] · [[repository-access-control]]

## Notable claims & data

- Aqua reports exposure windows: v0.69.4 about 3 hours; `trivy-action` about 12 hours; `setup-trivy` about 4 hours; Docker Hub images about 10 hours.
- C2 host `scan.aquasecurtiy.org` (typosquat) and IP `45.148.10.212`.
- The advisory page date is 2026-03-21, but the text describes events on 2026-03-22 and 2026-03-23, so the page changed after that date. The manifest note says the exact day was not parsed. The CVE publication date of 2026-03-23 comes from a search, not from this page.

## Connections

- Its stolen API token led to the `litellm` and `telnyx` malware: see [[pypi-incident-report-litellm-telnyx-supply-chain-attacks]].
- Motivates the roadmap in [[github-what-s-coming-github-actions-2026-security]].
- Mutable-tag risk and the SHA-pin fix appear in [[github-secure-use-reference]] and [[openssf-concise-guide-evaluating-open-source-software]].
