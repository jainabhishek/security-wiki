---
title: "CycloneDX specification (v1.7, ECMA-424 2nd edition)"
type: source
created: 2026-12-16
updated: 2026-12-16
author: OWASP CycloneDX / Ecma TC54
date: 2025-12
source_url: https://cyclonedx.org/specification/overview/
source_path: raw/cyclonedx-specification.md
source_id: S060
publisher: OWASP CycloneDX / Ecma TC54
evidence: standard
edition: CycloneDX 1.7 (released 2025-10-21); ECMA-424 published 2025-12-10
models: []
as_of:
status:
superseded_by: []
tags: [sbom, cyclonedx, ecma-424, vex, standard]
---

# CycloneDX specification (v1.7, ECMA-424 2nd edition)

> The overview page of CycloneDX 1.7, the OWASP and Ecma standard for software bills of materials (SBOM), VEX, and related supply chain records.

## Summary

The CycloneDX overview page states that version 1.7 was released on 2025-10-21 and that Ecma International published it as ECMA-424 on 2025-12-10. The format covers software, hardware, machine learning models, services, cryptographic assets, and configuration. It comes in JSON, XML, and Protobuf. The page lists the object model and file-name rules. It does not hold the full schema; the schema documents are on linked pages. The manifest notes a later v1.7.2 tag (2026-09-17) from GitHub, which this page does not mention.

## Key points

- Object model parts: BOM metadata, components, services, dependencies, compositions, vulnerabilities, formulation, annotations, definitions, declarations, citations, extensions.
- Compositions mark each aggregate as complete, incomplete, incomplete first-party only, incomplete third-party only, or unknown. This tells a reader how far to trust the list.
- The vulnerabilities part carries exploitability data, so one document can act as a VEX.
- The formulation part records declared and observed build steps.
- Media types: `application/vnd.cyclonedx+json` and `+xml` are registered with IANA. The Protobuf type (`application/x.vnd.cyclonedx+protobuf`) is not.
- Conventional file names: `bom.json`, `bom.xml`, `*.cdx.json`, `*.cdx.xml`. The in-toto predicate type is `https://cyclonedx.org/bom`.

## Practical takeaways

1. Generate a CycloneDX 1.7 JSON SBOM in CI for each release, and store it as `bom.json` or `*.cdx.json` next to the artifact.
2. Fill the `compositions` data, so readers know when the SBOM is incomplete.
3. Use the `vulnerabilities` section to publish VEX statements that say which known CVEs do not affect your product.
4. Attach the SBOM to the build as an attestation with predicate type `https://cyclonedx.org/bom`.
5. Pin the spec version in your tools. Check whether your tools support 1.7 before you require it from suppliers.

## Entities

[[owasp]] · [[openssf]] · [[osv]] · [[github]]

## Concepts

[[sbom]] · [[software-supply-chain-security]] · [[vulnerability-management]] · [[signing-and-provenance]]

## Notable claims & data

- 1.7 release date 2025-10-21; Ecma publication date 2025-12-10 (both stated by the page).
- The manifest records a v1.7.2 tag on 2026-09-17, checked through the GitHub releases API, not from this page.

## Connections

- Alternative format to [[spdx-specification-v3-0-1]]; both express SBOMs.
- Its attestation predicate links to in-toto use in [[slsa-specification-v1-2]].
