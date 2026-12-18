---
title: Software Supply Chain Security Cheat Sheet
type: source
created: 2026-12-16
updated: 2026-12-16
author: OWASP Cheat Sheet Series contributors
date: living page (no byline date; read 2026-12-16)
source_url: https://cheatsheetseries.owasp.org/cheatsheets/Software_Supply_Chain_Security_Cheat_Sheet.html
source_path: raw/owasp-software-supply-chain-security-cheat-sheet.md
source_id: S093
publisher: OWASP Cheat Sheet Series
evidence: community-guide
tags: [supply-chain, owasp, cheat-sheet, build, dependencies, code-signing]
---

# Software Supply Chain Security Cheat Sheet

> An OWASP cheat sheet that groups software supply chain (SSC) threats into four categories and lists a practice for each.

## Summary

The cheat sheet defines the software supply chain as every step that creates, changes, and checks software artifacts, from the IDE to the running system. It groups threats into source code, build environment, dependency, and deployment/runtime threats, using Google's categories. It then lists mitigations in four groups: general, source code, dependency, and build and runtime. The guidance is a starting point for developers, not a standard. It cites SolarWinds (2020) and Codecov (2021) as examples of threats that spread to many downstream users.

## Key points

- Four threat categories: source code, build environment, dependency, deployment and runtime.
- General controls: least privilege, separation of duties, MFA, credential rotation; logging of authentication and configuration changes with central monitoring; automated SAST, DAST, SCA, and image scanning.
- Source controls: peer review before merge (looking for malicious code, not only bugs), protected branches and merge policies, endpoint security on developer machines, vetted IDE plugins.
- Dependency controls: assess suppliers with the OpenSSF evaluation questions, build an SBOM in CI/CD, watch NVD, OSV, and the CISA KEV catalog, run SAST on open-source components, pin with lockfiles such as `package-lock.json`.
- Build controls: inventory build tools; harden and segment them; keep pipeline config in version control; require code signing; use a private artifact repository; generate provenance on the build platform; run ephemeral, isolated builds; limit user-controlled build parameters.
- Runtime controls: scan the final binary (binary composition analysis) and monitor deployed software for new vulnerabilities.
- The signing section carries post-quantum migration advice: keep trusted keys and algorithms updatable, test verification before switching signers, and re-sign or allow-list the digest of older artifacts until a set expiry.

## Practical takeaways

- Turn on protected branches and required reviews for every repository that builds shipped code.
- Store CI/CD config in the same repository flow as code, so each change gets review.
- Pin dependencies with a lockfile and commit it. Run an SCA scan and a KEV/OSV check on every build.
- Generate an SBOM in CI and keep it with each release.
- Build in ephemeral runners. Do not share build caches across trust levels.
- Have the CI platform, not a laptop, generate provenance for release artifacts.
- Scan the final artifact for secrets before release.
- Enable MFA on every account that can push code, change CI, or publish packages.

## Entities

[[owasp]], [[nist]], [[openssf]], [[slsa]], [[sigstore]], [[osv]], [[cisa]].

## Concepts

[[software-supply-chain-security]], [[dependency-management]], [[sbom]], [[signing-and-provenance]], [[ci-cd-security]], [[repository-access-control]], [[secure-code-review]], [[static-analysis]], [[vulnerability-management]].

## Notable claims & data

- The page gives no measurements. It is `community-guide` guidance.
- It defines provenance by quoting SLSA 1.0: verifiable information about where, when, and how something was produced.
- It says sophistication is not required to attack an SSC when the target has poor practices.

## Connections

- Related to [[npm-staged-publishing-npm-packages]], which adds a human approval step before registry release.
