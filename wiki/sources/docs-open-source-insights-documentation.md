---
title: "Open Source Insights (deps.dev) documentation"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Google
date: unknown
source_url: https://docs.deps.dev/
source_path: raw/docs-open-source-insights-documentation.md
source_id: S086
publisher: Google
evidence: docs
tags: [dependency-management, deps-dev, osv, scorecard, api]
---

# Open Source Insights (deps.dev) documentation

> Documentation for a Google service that builds dependency graphs for open source packages and attaches licenses, advisories, and OpenSSF Scorecard results.

## Summary

Open Source Insights, at deps.dev, indexes Cargo, Go, Maven, npm, NuGet, PyPI, and RubyGems, plus GitHub, GitLab, and Bitbucket projects, and OSV advisories. It resolves the full dependency graph without installing code. You can use the website, an HTTP and gRPC API (v3, with a stability promise, and v3alpha, experimental), or a BigQuery public dataset. The capture reads the landing page, the API overview, the v3 API reference, and the FAQ. The page shows no date.

## Key points

- Example: `curl 'https://api.deps.dev/v3/systems/npm/packages/%40colors%2Fcolors'`.
- `GetVersion` returns licenses and advisories that affect that version directly. It does not list advisories that affect its dependencies.
- `GetDependencies` returns a resolved dependency graph.
- `GetProject` can return an OpenSSF Scorecard: `overallScore` (0 to 10), per-check scores, and the Scorecard version and commit. A negative check score means the check did not run.
- `GetAdvisory` returns OSV advisory data, including CVE aliases.
- Coverage limits: PyPI wheels and sdists only; Go only modules fetched through proxy.golang.org; Maven covers Maven Central plus Jenkins, Gradle Plugins, and Google registries.
- The graph can differ from a lock file because the service resolves versions from the package definition.

## Practical takeaways

- Use the deps.dev site or API to check a new package before you add it: its dependents, advisories, license, and Scorecard result.
- Query `GetProject` in a script to flag new dependencies with a low Scorecard score.
- Use the BigQuery dataset for organization-wide questions, such as which of your dependencies share a risky transitive package.
- Do not treat a clean result as proof of safety. The service reports known advisories and Scorecard checks only.

## Entities

[[google]], [[osv]], [[openssf-scorecard]].

## Concepts

[[dependency-management]], [[software-supply-chain-security]], [[vulnerability-management]], [[sbom]].

## Notable claims & data

- Coverage exceptions in the API page limit what "all packages" means (see Key points).
- The manifest says this page was fetched with WebFetch. `tools/fetch_text.py` returned the text, so the page needs no JavaScript.

## Connections

Uses data from [[scorecard-openssf-scorecard]]. Advisories link to [[openssf-principles-package-repository-security]], which names the OSV format for malicious-package advisories.
