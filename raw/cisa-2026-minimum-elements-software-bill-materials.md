# 2026 Minimum Elements for a Software Bill of Materials (SBOM) — CISA and partners (raw capture)

> Source: https://www.cisa.gov/sites/default/files/2026-07/2026_cisa_sbom_minimum_elements_508c.pdf (announcement: https://www.cisa.gov/news-events/news/cisa-and-partners-unveil-updated-software-bill-materials-resource-improves-transparency-security-and, dated 2026-07-29)
> Publisher: CISA with NSA, FBI, and 15 international agencies (listed below) · Date: 2026-07-29 (publication date in the PDF; version 2.1)
> Captured: 2026-12-16 via `tools/fetch_text.py` (23-page PDF through `tools/pdftext.swift`; condensed). Read in full through the Conclusion (page 16). Appendices A and B (pages 19-20), the data field table and the change list from 2021, were not read separately, because the body text covers each element.

## Status and version history

- TLP:CLEAR. The document updates and replaces the NTIA "Minimum Elements for a Software Bill of Materials" (2021).
- Version 1.0: 2021-07-12 (NTIA). Version 2.0: 2025-08-22 (draft for comment). Version 2.1: 2026-07-29 (final, after the request for comment).
- Co-authors: CISA, NSA, FBI, ASD's ACSC (Australia), Cyber Centre (Canada), NUKIB (Czechia), ANSSI (France), BSI (Germany), CERT-In (India), ACN (Italy), METI and NCO (Japan), NIS/NCSC and KISA (Korea), NCSC-NL, NCSC-NZ, NASK (Poland), NBU (Slovakia).
- Key actions: ask for SBOMs that meet the minimum elements; generate SBOMs that meet them; use tools to generate, ingest, and analyze SBOM data. Audience: organizations that produce, procure, or operate software.
- Context cited: the EU Cyber Resilience Act (Regulation (EU) 2024/2847) requires an SBOM in technical documentation; BSI TR-03183-2; CERT-In Technical Guidelines on Bill of Materials; METI guidance; "A Shared Vision of SBOM for Cybersecurity" (18 organizations). CISA and G7 partners released "Software Bill of Materials for AI - Minimum Elements" in May 2026 (footnote). BOD 26-02 on end-of-support edge devices (2026-02-05) is cited.

## Scope

- Applies to SBOMs for all software, including open source, AI software, and SaaS. Extra elements for AI and SaaS are out of scope.
- The minimum elements do not create new requirements. They refine how organizations generate and request SBOMs. Data storage and encoding details are out of scope.
- Two parts: Data Fields (SBOM Metadata and Component Data) and Practices and Processes. One format field can satisfy several elements.

## What changed from 2021

- New: SBOM Author Signature, SBOM Data Format Name, SBOM Data Format Version, SBOM Generation Context, SBOM Tool Name, SBOM Tool Version, SBOM Version, Component Hash Value, Component Hash Algorithm, Component License.
- Major updates: SBOM Author, Component Identifiers, Component Producer (replaces "Supplier Name", which was ambiguous), Component Version, Accommodation of Updates to SBOM Data, Coverage, Explicitly Identifying Unknown Information, Machine-Processable Data.
- Minor updates: SBOM Timestamp, Component Name, Component Dependency Relationship, Distribution and Delivery, Frequency.
- The Access Controls element is removed; access considerations moved into Distribution and Delivery.

## SBOM Metadata elements

- SBOM Author: full name of the entity that creates the SBOM data (the entity operating the tool, not the tool). Differs from Component Producer unless the same entity does both.
- SBOM Author Signature (new): a digital signature from the author, using an algorithm approved by an authority (NIST DSS, ISO/IEC 14888-4:2024, ENISA agreed mechanisms). Implement through existing software signing infrastructure and key management.
- SBOM Data Format Name and Version (new): do not use format versions that the maintainers declared deprecated.
- SBOM Generation Context (new): lifecycle phase and data available when generated, for example "before build" (from source) or "after build" (binary analysis).
- SBOM Timestamp: date and time of the last update; follow RFC 9557.
- SBOM Tool Name and Tool Version (new): if no version exists, state unknown.
- SBOM Version (new): identifier for a change from a prior SBOM. With Semantic Versioning, the major version of a published SBOM is "1". Update the version when you edit data about the component. For serial numbers use RFC 9562.

## Component Data elements

- Component Producer: one organization that created the component (open source: the original project or maintaining organization; if unclear, state unknown provenance).
- Component Name: human-readable; allow alternate names.
- Component Version: from the producer; state unknown if absent.
- Component Dependency Relationship: which component includes which; supports a dependency graph. Footnote: copied and pasted code is effectively a dependency, and the author may record it as a named internal fork.
- Component Hash Value and Algorithm (new): hash of the executable component artifact (hex ASCII); name the algorithm with IANA Hash Function Textual Names; use an algorithm approved by an authority such as NIST. If the artifact is not available, state unknown.
- Component Identifiers: at least one machine-processable identifier such as CPE or Package-URL (PURL, ECMA-427); may add UUID, commit hashes, OmniBOR, SWHID; include all that exist.
- Component License (new): license identifiers, for example SPDX license identifiers; note proprietary conditions; state unknown if not known.

## Practices and processes

- Accommodation of Updates: accept corrections; authors fix errors promptly; organizations may weigh errors in risk decisions.
- Coverage: list all components, including transitive dependencies, with no minimum depth. List separate instances separately. Non-code files may be left out, security-relevant files such as configuration may be included. A recipient should be able to conclude a new vulnerability does not apply if its component is not in the SBOM. Linked SBOMs can satisfy this if the recipient can reach them.
- Distribution and Delivery: make SBOMs promptly available; access controls may limit unauthorized parties but must not stop sharing between authorized parties or ingestion into trusted security tools. Delivery options: with installation, a version-specific URL, an API, or a public repository.
- Explicitly Identifying Unknown Information: say whether information is unknown to the author or withheld. Provide a way to ask about redacted security-related information. Recipients may treat an SBOM as incomplete if essential data is withheld.
- Frequency: one SBOM per software version or update, and a revised SBOM after corrections or new details.
- Machine-Processable Data: the two widely used formats are SPDX (ISO/IEC 5962:2021) and CycloneDX (ECMA-424). Accept any widely used, interoperable, machine-processable format. Do not accept SBOMs for new software in deprecated format versions.

## Discussion (open areas)

- SaaS: shared responsibility and frequent change complicate SBOMs; APIs with snapshots can help.
- AI software: may need model-card-like data; this document adds no AI elements.
- Validation: the signature shows the SBOM is as the author created it; accuracy and completeness checks are out of scope (use repositories or binary analysis to detect missing components).
- Correlation with advisories: VEX and CSAF documents state the vulnerability status of components and narrow the at-risk set.

## Conclusion

SBOM data is only data. Analysis tools turn it into risk insights. Vulnerability management tools that ingest SBOMs and map them to other data sources let organizations act faster.
