---
title: OSV (Open Source Vulnerabilities)
type: entity
subtype: dataset
created: 2026-12-16
updated: 2026-12-16
tags: [google, vulnerability-database, openssf, dependencies]
---

# OSV (Open Source Vulnerabilities)

> A Google open-source project. It is a vulnerability database and API for open-source packages, plus a common record format (the OSV schema).

## Overview

OSV helps developers find known vulnerabilities in third-party open-source dependencies. Its goal is to focus fixing on the ones that matter ([[google-osv-open-source-vulnerabilities]]). The `google/osv.dev` repository holds the service and its API. The service aggregates vulnerability databases that use the OpenSSF Vulnerability format, which the `ossf/osv-schema` repository defines ([[google-osv-open-source-vulnerabilities]]). It also keeps the affected versions in each entry accurate through bisection and version analysis ([[google-osv-open-source-vulnerabilities]]). OSV-Scanner is the first-party tool that uses the API ([[google-osv-open-source-vulnerabilities]]). The documentation page gives no date and no version.

## Key facts

- Google says the Gemini 3.5 Flash Cyber training data includes OSV.dev, with over 700,000 open-source vulnerabilities ([[deepmind-introducing-gemini-3-5-flash-cyber]], `vendor-claim`).
- Open Source Insights takes its security advisories from OSV. Advisory IDs in its API are OSV identifiers ([[docs-open-source-insights-documentation]]).
- OpenSSF Scorecard uses OSV for its Vulnerabilities check, rated High risk ([[scorecard-openssf-scorecard]]).
- The GitHub guide on coordinated disclosure tells maintainers to publish a machine-readable OSV schema JSON entry with the release ([[github-guide-coordinated-vulnerability-disclosure-open-source-projects]]).
- The OpenSSF principles for package repositories name the OSV schema as a format for malicious-package advisories at Level 3 ([[openssf-principles-package-repository-security]]).
- The OWASP supply chain cheat sheet tells you to watch NVD, OSV, and the CISA KEV catalog ([[owasp-software-supply-chain-security-cheat-sheet]]).
- The OWASP MCP server guide lists OSV-Scanner among software composition analysis tools to run in CI/CD, and says to break builds above your risk tolerance ([[owasp-practical-guide-secure-mcp-server-development]]).
- The OWASP dependency cheat sheet notes that Renovate can use `osvVulnerabilityAlerts` ([[owasp-vulnerable-dependency-management-cheat-sheet]]).
- Chrome's scanning pipelines ingest NVD, OSV, and Google feeds across more than 2,300 third-party dependencies ([[google-stronger-every-update-re-making-chrome-web]], `vendor-claim`).
- SEC-bench collected 38,201 CVE candidates from OSV, and kept 898 with sanitizer reports ([[arxiv-sec-bench-automated-benchmarking-llm-agents-real]]).
- A 2026 preprint on package-name hallucination queried OSV for malware records ([[arxiv-range-shrinks-threat-remains-re-evaluating-llm]]).

## Relationships

- Feeds [[dependabot]]-style tools and [[openssf-scorecard]]. The sources name OSV as a Scorecard input, and name Renovate, not Dependabot, as an OSV user.
- Related: [[oss-fuzz]] (both come from Google), [[sigstore]].
- Concepts: [[vulnerability-management]], [[dependency-management]], [[software-supply-chain-security]], [[coordinated-vulnerability-disclosure]], [[sbom]], [[signing-and-provenance]].

## Appears in

- [[google-osv-open-source-vulnerabilities]]
- [[docs-open-source-insights-documentation]]
- [[scorecard-openssf-scorecard]]
- [[github-guide-coordinated-vulnerability-disclosure-open-source-projects]]
- [[openssf-principles-package-repository-security]]
- [[owasp-software-supply-chain-security-cheat-sheet]]
- [[owasp-practical-guide-secure-mcp-server-development]]
- [[owasp-vulnerable-dependency-management-cheat-sheet]]
- [[google-stronger-every-update-re-making-chrome-web]]
- [[deepmind-introducing-gemini-3-5-flash-cyber]]
- [[arxiv-sec-bench-automated-benchmarking-llm-agents-real]]
- [[arxiv-range-shrinks-threat-remains-re-evaluating-llm]]

## Contradictions / open questions

- Several source pages link to this page but their captured text does not name OSV: the CycloneDX specification, the Trivy advisory, the OpenSSF evaluating guide, and the PyPI incident report. They are not listed above.
- The sources give no coverage numbers, no list of ecosystems, and no data-quality figures for OSV. The "700,000" count is Google's own statement about training data ([[deepmind-introducing-gemini-3-5-flash-cyber]]).
