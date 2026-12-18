---
title: "SPDX Specification v3.0.1"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Linux Foundation and SPDX contributors
date: 2024-12-17
source_url: https://spdx.github.io/spdx-spec/v3.0.1/
source_path: raw/spdx-specification-v3-0-1.md
source_id: S065
publisher: Linux Foundation (SPDX)
evidence: standard
edition: SPDX 3.0.1
models: []
as_of:
status:
superseded_by: []
tags: [sbom, spdx, standard, vex, profiles, json-ld]
---

# SPDX Specification v3.0.1

> The SPDX 3.0.1 standard for exchanging bill of materials data: nine profiles, an RDF data model, JSON-LD serialization, and Security profile classes for vulnerability and VEX data.

## Summary

SPDX 3.0.1 is the Linux Foundation and OMG data exchange standard that now stands for "System Package Data Exchange". It covers software, build information, AI models, datasets, licenses, provenance, and security data. Its data model is RDF, usually serialized as JSON-LD. Conformance works by profile: Core (mandatory), Software, Security, Licensing, Dataset, AI, Build, Lite, and Extension. Core plus Software is the baseline for software BOM exchange. The Security profile carries vulnerabilities, CVSS, EPSS, SSVC, exploit-catalog data, and four VEX statement types. The Build profile records a build with `hasInput`, `hasOutput`, and `invokedBy` relationships. This capture read the introduction, scope, conformance, serialization, and the profile description pages. It took class names from the index navigation and did not read the class-by-class reference. The release date comes from the manifest note.

## Key points

- Nine profiles; Core is mandatory; conformance to one does not imply another.
- Core plus Software is the baseline profile pair for SBOM exchange.
- Serialization: any RDF format (JSON-LD, Turtle, N-Triples, RDF/XML); a canonical JSON form exists with fixed rules (no line breaks, name-ordered objects, lowercase literals).
- JSON-LD documents must reference `https://spdx.org/rdf/3.0.1/spdx-context.jsonld` as `@context`, and may use `spdxId` and `type`.
- JSON-LD conformance: structural validation against `https://spdx.org/schema/3.0.1/spdx-json-schema.json`, and semantic validation against the OWL ontology (`https://spdx.org/rdf/3.0.1/spdx-model.ttl`) with SHACL shapes.
- A serialization holds at most one `SpdxDocument`.
- Security profile classes: `Vulnerability`, `CvssV`, `EpssVulnAssessmentRelationship`, `ExploitCatalogVulnAssessmentRelationship`, `SsvcVulnAssessmentRelationship`, and VEX classes `VexAffectedVulnAssessmentRelationship`, `VexFixedVulnAssessmentRelationship`, `VexNotAffectedVulnAssessmentRelationship`, `VexUnderInvestigationVulnAssessmentRelationship`.
- Software profile classes: `Package`, `File`, `Snippet`, `Sbom`, `SoftwareArtifact`, `ContentIdentifier`.
- Build profile: `Build` element with `hasInput`, `hasOutput`, `invokedBy` required; `hasHost`, `configures`, `ancestorOf`, `descendantOf`, `usesTool` optional; scope "build".
- Lite profile: minimum data for license compliance.

## Practical takeaways

1. If you choose SPDX 3.0.1 for an SBOM, produce at least the Core and Software profiles, in JSON-LD with the global `@context`.
2. Add the Security profile when you need to publish VEX statements (affected, fixed, not affected, under investigation) with your SBOM.
3. Validate each SBOM in CI against the SPDX JSON Schema, and against the OWL and SHACL model if your tool supports it.
4. Add the Build profile when you also want to record inputs, outputs, and the invoking agent for a build.
5. State in your supplier contracts which profiles you require. Conformance to one profile does not include the others.
6. Check that your tools support 3.0.1. Many tools still read SPDX 2.x.

## Entities

[[openssf]] · [[nist]] · [[cisa]]

## Concepts

[[sbom]] · [[software-supply-chain-security]] · [[vulnerability-management]] · [[signing-and-provenance]]

## Notable claims & data

- SPDX 2.3 shipped August 2022; 3.0 RC1 May 2023; RC2 February 2024; 3.0.1 fixes documentation and minor model errors (as the introduction states).
- Release date 2024-12-17 and the later 3.1 release candidate come from the manifest note (GitHub releases API), not from the pages read.
- The Security profile conformance text says the profile supports exchange of vulnerability severity and fix availability.

## Connections

- Peer SBOM format to [[cyclonedx-specification]] (CycloneDX also carries VEX and build "formulation" data).
- The Build profile and SLSA provenance overlap in purpose: [[slsa-specification-v1-2]].
- Vulnerability data from [[google-osv-open-source-vulnerabilities]] can be attached through the Security profile.
