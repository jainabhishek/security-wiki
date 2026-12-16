---
title: 2026 Minimum Elements for a Software Bill of Materials (SBOM)
type: source
created: 2026-12-16
updated: 2026-12-16
author: CISA and 17 partner agencies
date: 2026-07-29
source_url: https://www.cisa.gov/sites/default/files/2026-07/2026_cisa_sbom_minimum_elements_508c.pdf
source_path: raw/cisa-2026-minimum-elements-software-bill-materials.md
source_id: S054
publisher: CISA and partners
evidence: standard
edition: Version 2.1, 2026-07-29 (replaces NTIA 2021 minimum elements)
status:
tags: [sbom, cisa, spdx, cyclonedx, vex, minimum-elements]
---

# 2026 Minimum Elements for a Software Bill of Materials (SBOM)

> The 2026 CISA-led update of the minimum data an SBOM must hold, with 10 new data elements, a signature element, and rules for coverage, unknowns, and formats.

## Summary

CISA and 17 partner agencies published version 2.1 on 2026-07-29. It replaces the 2021 NTIA minimum elements. An SBOM has two parts: data fields (SBOM metadata and component data) and practices and processes. The update adds ten elements, such as SBOM Author Signature, component hash, and component license. It renames "Supplier Name" to Component Producer. It asks authors to say "unknown" or "withheld" instead of leaving fields empty. It names SPDX and CycloneDX as the widely used formats. The document says it creates no new requirement. It refines what organizations should request and generate. Appendices A and B were not read separately.

## Key points

- Version history: 1.0 (2021-07-12, NTIA), 2.0 (2025-08-22, draft), 2.1 (2026-07-29, final).
- New elements: SBOM Author Signature, Data Format Name, Data Format Version, Generation Context, Tool Name, Tool Version, SBOM Version, Component Hash Value, Component Hash Algorithm, Component License.
- Component Identifiers should use CPE or Package-URL (PURL) and may add commit hashes, OmniBOR, or SWHID.
- Coverage: all components, including transitive dependencies, with no minimum depth.
- Frequency: one SBOM per software version or update, plus revisions after corrections.
- Unknown data must be marked "unknown" or "withheld". The recipient may treat an SBOM with withheld essential data as incomplete.
- Formats: SPDX and CycloneDX. Do not accept new SBOMs in deprecated format versions.
- Signature: use a NIST-approved or equivalent algorithm and existing signing infrastructure.
- Generation Context records whether the SBOM came from source ("before build") or from a binary ("after build").
- The Access Controls element is removed. Access limits must not block sharing between authorized parties.
- Out of scope: extra elements for AI and SaaS. CISA and G7 partners issued separate AI SBOM minimum elements in May 2026.
- VEX and CSAF advisories can narrow the set of components at risk.

## Practical takeaways

- Generate an SBOM for every release in CI, in SPDX or CycloneDX, using a current format version. Store it with the release artifact.
- Check your SBOM tool's output against the element list: tool name and version, generation context, hashes, PURL identifiers, license, timestamp, SBOM version.
- Record transitive dependencies. Fail the build if the SBOM lists no dependencies for a project that has a lockfile.
- Sign each SBOM (for example with Sigstore `cosign attest`) as part of the release.
- Mark unknown fields as unknown in the SBOM. Do not leave them blank.
- Publish VEX statements when a CVE in a component does not affect your product.
- When customers ask you for an SBOM, point to these elements. When you buy software, ask for SBOMs with these elements.

## Entities

[[cisa]], [[nist]], [[sigstore]]

## Concepts

[[sbom]], [[software-supply-chain-security]], [[signing-and-provenance]], [[vulnerability-management]], [[dependency-management]]

## Notable claims & data

- The document says it "does not create new requirements". Legal duties come from other texts, for example the EU Cyber Resilience Act (Regulation (EU) 2024/2847), which the document cites as requiring an SBOM in technical documentation.
- The manifest lists the co-authors as "CISA and partners". The PDF names NSA, FBI, and 15 foreign agencies.
- Element definitions come from the body text. Appendix A (the table) may differ in wording.

## Connections

- [[owasp-application-security-verification-standard-5-0]] requires an SBOM-style inventory in 15.1.2.
- [[cisa-product-security-bad-practices]] asks vendors to provide an SBOM to customers (item 6).
- [[openssf-concise-guide-developing-more-secure-software]] advises publishing and consuming SBOMs in SPDX or CycloneDX.
- [[nist-sp-800-218a-secure-software-development-practices]] suggests tracking model provenance in an SBOM.
