# CycloneDX specification (v1.7, ECMA-424 2nd edition) — Specification Overview (raw capture)

> Source: https://cyclonedx.org/specification/overview/
> Publisher: OWASP CycloneDX / Ecma TC54 · Date: 1.7 released 2025-10-21; Ecma standard published 2025-12-10 (manifest also notes a v1.7.2 tag on 2026-09-17, taken from GitHub, not from this page)
> Captured: 2026-12-16 via `tools/fetch_text.py` (full page read; condensed paraphrase). The page is an overview, not the full schema.

## Specification details (as the page states them)

- Title: CycloneDX. Current version: 1.7. Documentation formats: JSON, XML, Protobuf.
- Release date: 2025-10-21.
- Developed by the OWASP Foundation and Ecma International. Standard: ECMA-424. Published 2025-12-10. Technical committee: TC54.
- Media types: `application/vnd.cyclonedx+json`, `application/vnd.cyclonedx+xml` (both registered with IANA), and `application/x.vnd.cyclonedx+protobuf` (not registered). A version parameter is allowed, for example `application/vnd.cyclonedx+xml; version=1.7;`.

## The object model

The page says the model covers software, hardware, cryptographic assets, and operational configuration. Its parts:

- BOM metadata: supplier, manufacturer, the target component, the tools that made the BOM, and the license of the BOM document.
- Components: first-party and third-party inventory. Can describe software, hardware devices, machine learning models, source code, and configurations, with license, copyright, pedigree, and provenance.
- Services: external APIs the software calls, with endpoint URIs, authentication needs, trust boundary crossings, data classification, and flow direction.
- Dependencies: direct and transitive relationships between components and services.
- Compositions: how complete an aggregate is. Values: complete, incomplete, incomplete first-party only, incomplete third-party only, unknown.
- Vulnerabilities: known and newly disclosed vulnerabilities, and exploitability. The page says this supports VEX and vulnerability disclosure.
- Formulation: how something was built or deployed. Declared formulas and observed formulas, with workflows, tasks, and steps.
- Annotations: notes that can be signed and verified.
- Definitions: machine-readable standards and requirements. OWASP ASVS, MASVS, SCVS, and SAMM are available in CycloneDX form.
- Declarations: conformance to standards, with attestations, claims, counter-claims, evidence, confidence, and signatories. The page calls this the basis for "compliance-as-code".
- Citations: who contributed which data, and when.
- Extensions: extension points through the model.

## File names and predicate type

- Conventional file names: `bom.json`, `bom.xml`. Also recognized: `*.cdx.json`, `*.cdx.xml`.
- OWASP recognizes `https://cyclonedx.org/bom` as the official in-toto predicate type for all CycloneDX BOM kinds (SBOM, SaaSBOM, HBOM).
