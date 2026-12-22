---
title: Concise Guide for Developing More Secure Software
type: source
created: 2026-12-16
updated: 2026-12-22
author: OpenSSF Best Practices Working Group
date: 2023-06-14
source_url: https://best.openssf.org/Concise-Guide-for-Developing-More-Secure-Software
source_path: raw/openssf-concise-guide-developing-more-secure-software.md
source_id: S012
publisher: OpenSSF Best Practices WG
evidence: community-guide
edition: Living page; byline 2023-06-14, text edited after 2024 (mentions polyfill.io 2024 and cooldowns)
status:
tags: [openssf, developer-checklist, dependencies, cooldown, signing, sbom]
---

# Concise Guide for Developing More Secure Software

> A one-page OpenSSF checklist of about 30 practices for developers: MFA, CI scanning, dependency care, secrets, review, disclosure, signing, SBOMs, and memory-safe languages.

## Summary

The guide is a list of short items, each with a link. It covers accounts, pipeline checks, dependency choice and updates, secrets, code review, vulnerability reporting, signed releases, SBOMs, SLSA, memory-safe languages, source package hygiene, and asset loading on websites. It is a living page. The byline date is 2023-06-14, but the text mentions 2024 events and update cooldowns, so later edits exist. The page names no edit dates. It is guidance from a working group, not a measured study.

## Key points

- MFA for every privileged developer, including anyone who can commit or accept changes.
- Evaluate a package before you add it: need, name (typosquatting), and source repository.
- Update after a cooldown: a delay of "typically ~3 days" for components with no known vulnerability. The page claims that cooldowns counter "the vast majority" of malicious package releases. It gives no data on this page.
- Scan dependencies with Dependabot, GitLab dependency scanning, or other software composition analysis tools, and update vulnerable ones quickly.
- Block secrets with detection tools. Require review through protected branches or a GitHub ruleset.
- Sign important releases (for example with `cosign`). Publish security advisories and get a CVE ID.
- Publish and consume an SBOM (SPDX or CycloneDX). Raise your SLSA level.
- A third-party code audit may cost USD 50,000 or more, according to the page.
- Source packages should contain only what is in version control, so generated files such as `configure` are rebuilt by recipients. The page cites the xz utils attack.
- Production websites should load JavaScript, CSS, and media only from domains you control. The page cites the 2024 polyfill.io case.

## Practical takeaways

- Set a dependency update cooldown of about 3 days in your update bot (for example the cooldown setting in Dependabot or Renovate), except for security fixes.
- Turn on branch protection or a ruleset that requires one review before merge on every main branch.
- Turn on secret scanning and push protection in your Git host.
- Require MFA for all organization members. Prefer hardware keys or passkeys for admins.
- Publish a `SECURITY.md` with a contact address and a reporting process.
- Sign release artifacts and container images with `cosign` in CI.
- Host third-party JavaScript yourself, or use Subresource Integrity, instead of loading it from another domain.
- Add `OpenSSF Scorecard` to CI for repositories on GitHub and review its findings.

## Entities

[[openssf]], [[openssf-scorecard]], [[sigstore]], [[dependabot]], [[slsa]], [[owasp-asvs]]

## Concepts

[[secure-development-lifecycle]], [[dependency-management]], [[secrets-management]], [[repository-access-control]], [[signing-and-provenance]], [[sbom]], [[memory-safety]], [[coordinated-vulnerability-disclosure]], [[ci-cd-security]], [[package-registry-security]]

## Notable claims & data

- The "about 3 days" cooldown and its "vast majority" effect are the working group's own statements. Check the `cooldowns.dev` site before you cite the effect size.
- The USD 50,000 audit cost is a rough figure on the page, with no source.

## Connections

- [[github-workflow-dependency-lockfiles]] and [[github-disrupting-supply-chain-attacks-npm-github-actions]] describe GitHub features and attacks behind several items.
- [[owasp-application-security-verification-standard-5-0]] is the ASVS the guide tells developers to implement.
- [[gov-software-security-code-practice]] states vendor duties that these developer practices meet.
