---
title: "Introducing OSS Rebuild: Open Source, Rebuilt to Last"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Matthew Suozzo
date: 2025-07-21
source_url: https://blog.google/security/introducing-oss-rebuild-open-source/
source_path: raw/google-introducing-oss-rebuild-open-source-rebuilt-last.md
source_id: S063
publisher: Google (Open Source Security Team)
evidence: vendor-claim
edition: OSS Rebuild launch (2025-07-21): PyPI, npm, Crates.io
models: []
as_of:
status:
superseded_by: []
tags: [oss-rebuild, reproducible-builds, slsa, provenance, google]
---

# Introducing OSS Rebuild: Open Source, Rebuilt to Last

> Google's open source security team launches a service that rebuilds popular PyPI, npm, and Crates.io packages and publishes SLSA provenance for the ones that reproduce.

## Summary

Google reports that OSS Rebuild guesses a build definition for an existing package, rebuilds it, compares the result with the published artifact after normalizing noise, and publishes SLSA provenance when they match. Google claims this meets SLSA Build Level 3 without any action by the maintainer. The post says the rebuild can show code that was never in the public repository, build environment compromise, and unusual behavior in builds such as the xz backdoor. The post gives no coverage numbers beyond "thousands of packages", so the label is `vendor-claim`.

## Key points

- Ecosystems: PyPI, npm, Crates.io.
- Output: SLSA Provenance, a build definition, and build observability data.
- Method: derive a declarative build, rebuild, compare "semantically", then attest.
- Detects three attack classes: unsubmitted source, build environment compromise, stealthy backdoors.
- Organizations can run their own instance from published infrastructure definitions.
- Language models are being tested to read build documentation and help reproduce hard packages.

## Practical takeaways

1. Install the CLI with `go install github.com/google/oss-rebuild/cmd/oss-rebuild@latest` and check packages you depend on: `oss-rebuild get npm <package> <version>`.
2. For a package with no OSS Rebuild result, treat its build as unverified and prefer a pinned, hash-locked version.
3. Use rebuilt provenance as one more input when you vet a new dependency. It does not prove the source code is benign.
4. If you publish packages, you do not need to change your release process to get OSS Rebuild coverage, according to Google.

## Entities

[[google]] · [[slsa]] · [[oss-fuzz]] · [[openssf-scorecard]] · [[openssf]]

## Concepts

[[signing-and-provenance]] · [[software-supply-chain-security]] · [[sbom]] · [[dependency-management]] · [[package-registry-security]]

## Notable claims & data

- Google claims SLSA Build Level 3 provenance for thousands of packages (`vendor-claim`).
- Google cites 77% of modern applications as open source components and a value above $12 trillion (third-party figures quoted by Google).
- Attack examples: solana/webjs (2024), tj-actions/changed-files (2025), xz-utils (2024).

## Connections

- Applies the provenance model in [[slsa-specification-v1-2]].
- Complements trusted publishing: [[pypi-trusted-publishers-security-model-considerations]] and [[npm-trusted-publishing-npm-packages]] attest the publisher, while OSS Rebuild attests a separate rebuild.
- Addresses the tj-actions pattern described in [[github-what-s-coming-github-actions-2026-security]].
