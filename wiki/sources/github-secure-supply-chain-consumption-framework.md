---
title: "Secure Supply Chain Consumption Framework (S2C2F)"
type: source
created: 2026-12-16
updated: 2026-12-16
author: OpenSSF Supply Chain Integrity WG, S2C2F project (led by Microsoft staff)
date: unknown
source_url: https://github.com/ossf/s2c2f
source_path: raw/github-secure-supply-chain-consumption-framework.md
source_id: S088
publisher: OpenSSF / Microsoft
evidence: community-guide
edition: Specification v1.1 (change record dated 2022-10-19)
tags: [open-source-consumption, maturity-model, s2c2f, dependencies]
---

# Secure Supply Chain Consumption Framework (S2C2F)

> An OpenSSF framework that lists eight practices and 4 maturity levels for safely consuming open source dependencies.

## Summary

S2C2F covers how an organization takes in open source: ingest, scan, inventory, update, audit, enforce, rebuild, and fix upstream. It has 4 maturity levels and numbered requirements such as ING-2, SCA-4, and ENF-1. It ties each requirement to real incidents (colors v1.4.1, event-stream, ua-parser-js, left-pad). The listed specification changes end at v1.1 on 2022-10-19. The repository is living. The capture reads the repository page, the README, and the full specification. The spec is not a formal standards-body standard, so it takes the `community-guide` label.

## Key points

- Level 1: package caching, inventory, scanning, updating. Level 2: ingestion configuration, automated updates, incident response. Level 3: malware scanning, curated feed, source mirror. Level 4: rebuild OSS on trusted infrastructure. The spec calls Level 4 aspirational.
- The spec says aim to patch vulnerable OSS in under 72 hours, citing SaltStack (exploited within 3 days of announcement).
- ENF-1: configure package source files (`.npmrc`, `pip.conf`, `nuget.config`, `pom.xml`) with source mapping or one upstream feed, pinned versions, and lock files, to stop dependency confusion.
- ING-3: keep a deny list of known malicious packages.
- UPD-3: show vulnerabilities in pull requests, with two-person review as a prerequisite.
- AUD-3: validate signature or hash of consumed OSS (Level 2).
- Fix It + Upstream: a last resort for a team that cannot wait for an upstream fix. Contact the maintainer first.
- The spec maps its requirements to six other specifications, including NIST SP 800-218 and OWASP SCVS.

## Practical takeaways

- Put a caching proxy (Artifactory, Azure Artifacts, or similar) in front of all package registries (ING-2).
- Lock your package source configuration in the repo and use lock files (ENF-1).
- Keep an automated inventory of dependencies, or generate SBOMs (INV-1), and write a short OSS incident plan (INV-2).
- Turn on automated update pull requests and show vulnerability results in pull requests (UPD-2, UPD-3).
- Set a patch target of 72 hours for exploited dependency vulnerabilities.
- Do Level 4 (rebuild) only for your most critical dependencies.

## Entities

[[openssf]], [[microsoft]], [[nist-ssdf]].

## Concepts

[[dependency-management]], [[software-supply-chain-security]], [[sbom]], [[signing-and-provenance]], [[package-registry-security]], [[vulnerability-management]], [[incident-response]].

## Notable claims & data

- The 72-hour target is the framework authors' guidance, based on one incident (SaltStack CVE-2020-11651). It is not measured data.
- Time-scoped: the specification is from 2022. Attacks since then (AI agents installing packages, install-time malware campaigns) are not covered.

## Connections

The CNCF paper [[cncf-software-supply-chain-security-best-practices-v2]] recommends S2C2F for ingesting OSS. Complements [[openssf-what-dependency-firewall]], which adds minimum-age and install-time checks.
