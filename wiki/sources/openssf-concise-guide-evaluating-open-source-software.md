---
title: "Concise Guide for Evaluating Open Source Software"
type: source
created: 2026-12-16
updated: 2026-12-21
author: OpenSSF Best Practices Working Group
date: 2025-03-28
source_url: https://best.openssf.org/Concise-Guide-for-Evaluating-Open-Source-Software
source_path: raw/openssf-concise-guide-evaluating-open-source-software.md
source_id: S064
publisher: OpenSSF Best Practices WG
evidence: community-guide
edition: 2025-03-28 (structure refactor 2025-04-23)
models: []
as_of:
status:
superseded_by: []
tags: [dependency-vetting, openssf, checklist, typosquatting]
---

# Concise Guide for Evaluating Open Source Software

> An OpenSSF checklist of questions to ask before a team adds an open source dependency.

## Summary

The guide is a checklist in eight groups: initial assessment, maintenance and sustainability, security practices, usability and security, adoption and licensing, practical testing, code evaluation, and further resources. It asks whether you need the dependency, whether it is the real project, whether anyone maintains it, whether it follows security practice, and whether it behaves safely when you install and run it. The guide says that any named tool is only an example, and that even good projects fail some questions. It is guidance from a foundation working group. The wiki labels it `community-guide`, because it is not a formal standard like NIST or OWASP Top 10.

## Key points

- Every new dependency adds attack surface, including its own transitive dependencies. Avoid one when an existing component works.
- Check authenticity: fork relation, foundation link, creation date, popularity. A more popular package with a similar name suggests typosquatting.
- Maintenance thresholds the guide gives: commits within 12 months and a release within 12 months; more than one maintainer if possible.
- Look up the project on deps.dev for its OpenSSF Scorecard score and known vulnerabilities.
- Test the dependency in an isolated environment. Look for install scripts that read `~/.ssh` or environment variables, and for obfuscated code that runs.
- Check recent commits for code that an attacker added late.

## Practical takeaways

1. Add a dependency review step to pull requests that change a manifest. Use the guide as the review checklist.
2. Require two answers before approval: whether you can avoid the dependency, and whether it is the real project.
3. Check each candidate on deps.dev for its Scorecard score, last release date, and known vulnerabilities.
4. Install new packages first in a throwaway container with no secrets and no network access to internal systems.
5. Read the install scripts (`postinstall` and similar) of new packages.
6. Reject packages with no license, or an unclear one.

## Entities

[[openssf]] · [[openssf-scorecard]] · [[osv]] · [[github]]

## Concepts

[[dependency-management]] · [[software-supply-chain-security]] · [[package-hallucination]] · [[package-registry-security]] · [[vulnerability-management]] · [[static-analysis]]

## Notable claims & data

- Thresholds: 12 months of activity, 12 months since last release.
- The guide cites "Backstabber's Knife Collection" (arXiv 2005.09535) for the malicious code check.
- Version history: initial version 2023-11-21; refactor 2025-04-23. The page header date is 2025-03-28.

## Connections

- The typosquatting checks relate to invented names in [[pypi-incident-report-litellm-telnyx-supply-chain-attacks]] (a different attack: compromise of real packages) and are complemented by cooldowns described there.
- Scorecard and provenance data pair with [[google-introducing-oss-rebuild-open-source-rebuilt-last]].
