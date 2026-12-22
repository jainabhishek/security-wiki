---
title: "What Is a Dependency Firewall?"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Nicholas Thomson (Aikido Security), published on the OpenSSF blog
date: 2026-07-28
source_url: https://openssf.org/blog/2026/07/28/what-is-a-dependency-firewall/
source_path: raw/openssf-what-dependency-firewall.md
source_id: S079
publisher: OpenSSF
evidence: community-guide
tags: [dependency-management, supply-chain, malicious-packages, ai-agents]
---

# What Is a Dependency Firewall?

> A guest explainer on the OpenSSF blog that defines an install-time check for open source packages and lists what it should inspect.

## Summary

The author, a content writer at the security vendor Aikido, defines a dependency firewall as a checkpoint that evaluates packages before install. It targets the moment when install scripts can already run with access to credentials and source code. The post lists seven checks (known malware, package age, typosquatting, dependency confusion, unclaimed names, install-script behavior, maintainer and obfuscation signals), says where to enforce them, and gives a rollout order: monitor, then block high-confidence detections, then widen. It treats AI coding agents as installers that need the same policy as people. The post has no measurements.

## Key points

- Install hooks in npm (`preinstall`, `install`, `postinstall`) run automatically.
- A minimum package age of 24 to 72 hours gives registries and researchers time to catch bad releases. The post calls age a risk reducer, not proof of safety. Keep an exception path for urgent patches.
- Dependency confusion defenses: scoped private names, reserved public names, separate private and public resolution, pinned registry sources, provenance checks.
- Enforce on workstations, in CI/CD (before install scripts run, and fail the build), in container builds, and in AI coding environments.
- Decide per risk to block, warn, quarantine, or require approval.
- A dependency firewall does not replace lockfiles, SBOMs, SCA, code review, or build isolation.

## Practical takeaways

- Set a minimum release age of 24 to 72 hours for new package versions in your package manager or proxy, with a documented urgent-patch exception.
- Use scoped names for private packages and reserve them on public registries.
- Run the install-time check in CI before `npm install` scripts execute. Make a failed check stop the build.
- Give coding agents the same package policy as people, with logs of every install request and approval for new or suspicious packages.
- Roll out in monitor mode for a few weeks, then block only high-confidence detections.

## Entities

[[openssf]].

## Concepts

[[dependency-management]], [[software-supply-chain-security]], [[package-hallucination]], [[package-registry-security]], [[ci-cd-security]], [[coding-agent-security]], [[sbom]].

## Notable claims & data

- The post names the invented-package-name attack "slopsquatting". It gives no rates.
- Vendor-authored: the author works for a vendor of this product category. Treat the checklist as guidance, not an independent evaluation.

## Connections

Extends [[cncf-software-supply-chain-security-best-practices-v2]], which advises minimizing dependencies and watching for confusion and typosquatting. Related incident: [[pypi-token-exfiltration-campaign-github-actions-workflows]].
