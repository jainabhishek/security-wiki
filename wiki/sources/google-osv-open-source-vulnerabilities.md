---
title: "OSV - Open Source Vulnerabilities (Introduction to OSV)"
type: source
created: 2026-12-16
updated: 2026-12-16
author: OSV project (Google)
date: undated
source_url: https://google.github.io/osv.dev/
source_path: raw/google-osv-open-source-vulnerabilities.md
source_id: S074
publisher: OSV (Google open source project, osv.dev)
evidence: docs
edition: undated landing page as read on 2026-12-16
models: []
as_of:
status:
superseded_by: []
tags: [osv, vulnerability-database, osv-scanner, osv-schema]
---

# OSV - Open Source Vulnerabilities (Introduction to OSV)

> The introduction page of OSV: a vulnerability aggregator and API for open source packages, built on the OpenSSF Vulnerability format.

## Summary

OSV is a project that helps developers find known vulnerabilities in their open source dependencies and focus on those that pose real risk. The `osv.dev` infrastructure aggregates databases that use the OpenSSF Vulnerability format (`osv-schema`), serves an API, and uses bisection and version analysis to keep affected-version ranges correct. OSV-Scanner is the first-party tool that reads this data through the API. The page is a short landing page. It gives no coverage numbers, no list of ecosystems, and no API fields, so any claim about those needs another source.

## Key points

- Aim: show vulnerabilities that matter to your application and environment, and manage the rest sustainably.
- Role: aggregator of vulnerability databases in the OpenSSF Vulnerability format.
- Added value: accurate affected versions through bisection and version analysis.
- Tooling: OSV-Scanner uses the OSV.dev API.

## Practical takeaways

1. Run OSV-Scanner on lock files in CI to find known vulnerable dependencies.
2. Use the OSV API (see the linked API page) when you need a script to check a package and version.
3. Note that OSV records advisory IDs for malware too, as other captured sources cite `PYSEC-2026-2` and `PYSEC-2026-3` on osv.dev for the LiteLLM and telnyx incidents.

## Entities

[[osv]] · [[google]] · [[openssf]]

## Concepts

[[vulnerability-management]] · [[dependency-management]] · [[software-supply-chain-security]] · [[sbom]]

## Notable claims & data

- The page does not state a date, a version, or the number of covered databases.
- Point 3 above relies on [[pypi-incident-report-litellm-telnyx-supply-chain-attacks]], which links two OSV entries.

## Connections

- PyPI cites OSV for incident advisories: [[pypi-incident-report-litellm-telnyx-supply-chain-attacks]].
- Used for dependency vetting in [[openssf-concise-guide-evaluating-open-source-software]] (deps.dev) and for SBOM-based scanning with [[cyclonedx-specification]].
