# SPDX Specification v3.0.1 — Linux Foundation (raw capture)

> Source: https://spdx.github.io/spdx-spec/v3.0.1/
> Pages read: https://spdx.github.io/spdx-spec/v3.0.1/ · https://spdx.github.io/spdx-spec/v3.0.1/front/introduction/ · https://spdx.github.io/spdx-spec/v3.0.1/scope/ · https://spdx.github.io/spdx-spec/v3.0.1/terms-and-definitions/ · https://spdx.github.io/spdx-spec/v3.0.1/conformance/ · https://spdx.github.io/spdx-spec/v3.0.1/serializations/ · https://spdx.github.io/spdx-spec/v3.0.1/model/Core/Core/ · https://spdx.github.io/spdx-spec/v3.0.1/model/Software/Software/ · https://spdx.github.io/spdx-spec/v3.0.1/model/Security/Security/ · https://spdx.github.io/spdx-spec/v3.0.1/model/Build/Build/. Class, property, and vocabulary names below come from the specification's navigation list on the index page. The individual class pages were not read.
> Publisher: Linux Foundation (SPDX) · Date: 2024-12-17 (release date from the GitHub releases API, per the manifest; the pages show copyright 2010-2024)
> Captured: 2026-12-16 via `tools/fetch_text.py` (condensed paraphrase).

## Introduction

- Organizations use and reuse open source packages. Accurate identification of software supports vulnerability remediation (know which version runs) and license compliance. SPDX is a data exchange format so the analysis of packages can be shared.
- Origin: the Linux Foundation SPDX group and the OMG/CISQ Tool-to-Tool effort merged in early 2021. SPDX 2.3 shipped in August 2022. SPDX 3.0 release candidate 1: May 2023. Release candidate 2: February 2024. 3.0.1 fixes documentation gaps and minor model errors since 3.0.0.
- SPDX 3.0 renames the name from "Software Package Data Exchange" to "System Package Data Exchange". Scope grows from software, security, and licensing to data sets, AI models, and build information.

## Scope (chapter 1)

An open standard for bill of materials (BOM) information. It defines a data model and several serialization formats. Metadata covers: software composition (Packages, Files, Snippets); build information; AI models; datasets; creator, supplier, and distributor identity; provenance and integrity; licenses and copyrights (including a curated list of licenses and exceptions); security vulnerabilities, defects, and quality data; relationships between system elements; software usage and lifecycle; annotation and links between SPDX documents.

## Terms (chapter 4)

- "profile": a scope of usage targeting particular use cases (software, licensing, security, and so on). A profile names the SPDX namespaces, classes, and properties it uses, with any custom constraints.

## Conformance (chapter 5)

- Cardinality notation: `minCount`, `maxCount`, and forms such as `0..1`, `0..*`, `1..1`, `1..*` (`*` means unbounded).
- Nine profiles are the compliance points: Core, Software, Security, Licensing, Dataset, AI, Build, Lite, Extension. Core is mandatory. All others are optional. Conformance to one profile does not imply the others.
- Every compliance point means a tool can import and export documents in one of the defined serialization formats, with that profile's content.
- Core Profile: classes, properties, and vocabularies for all profiles. Required fields are minimal. Core plus Software gives the baseline for exchanging BOM information.
- Software Profile: referring to and conveying information about software.
- Security Profile: security-related information: software vulnerabilities, their severity, and how a vulnerability may affect a specific software element, including whether a fix exists.
- Licensing Profile: license details and the SPDX License Expression syntax tied to the SPDX License List. Two forms: SimpleLicensing and ExpandedLicensing.
- Dataset Profile: names, versions, sources, metadata, and licensing of datasets used in AI or other applications.
- AI Profile: the inventory of software components and dependencies of an AI system, with versions, licenses, and security and ethics references.
- Build Profile: how software is generated and transformed: inputs, outputs, procedures, environments, actors, and evidence.
- Lite Profile: the minimum information for license compliance in the supply chain (the SBOM, package lists with licenses, relationships).
- Extension Profile: structured extension of Elements without local subclassing, for communities and for gaps in SPDX coverage. Defines the abstract Extension class.
- Trademark: a file must follow the SPDX Trademark License to be called an SPDX document. Official copyright text and a non-verbatim notice are given. License: Community Specification License 1.0.

## Model and serializations (chapter 6)

- The data model is based on RDF. Any RDF serialization works: JSON-LD 1.1, Turtle, N-Triples, RDF/XML. A JSON-LD context file gives a simpler JSON-LD form.
- Canonical serialization: one deterministic, normalized JSON form (RFC 8259) with these rules: no line breaks; double-quoted key names; no whitespace outside strings; lowercase `true`, `false`, `null`; base 10 integers with no leading zeros; UTF-8 strings; arrays in brackets; objects ordered by name with unique ASCII names.
- An `SpdxDocument` element stands for a collection of elements across serialization formats. The serialized bytes are an Artifact. A Relationship of type `serializedInArtifact` links them. A serialization must not hold more than one `SpdxDocument`.
- JSON-LD: documents must reference the global context `https://spdx.org/rdf/3.0.1/spdx-context.jsonld` at the top level with `"@context"`. The context aliases `spdxId` for `@id` and `type` for `@type`.
- JSON-LD conformance needs two validations: structural (against the SPDX JSON Schema at `https://spdx.org/schema/3.0.1/spdx-json-schema.json`) and semantic (against the OWL ontology with SHACL shapes at `https://spdx.org/rdf/3.0.1/spdx-model.ttl`).

## Profile sections

- Core (namespace `https://spdx.org/rdf/3.0.1/terms/Core`): "the basis for all SPDX profiles." Classes in the navigation: Agent, Annotation, Artifact, Bom, Bundle, CreationInfo, DictionaryEntry, Element, ElementCollection, ExternalIdentifier, ExternalMap, ExternalRef, Hash, IndividualElement, IntegrityMethod, LifecycleScopedRelationship, NamespaceMap, Organization, PackageVerificationCode, Person, PositiveIntegerRange, Relationship, SoftwareAgent, SpdxDocument, Tool. Vocabularies: AnnotationType, ExternalIdentifierType, ExternalRefType, HashAlgorithm, LifecycleScopeType, PresenceType, ProfileIdentifierType, RelationshipCompleteness, RelationshipType, SupportType.
- Software (namespace `.../terms/Software`): "everything having to do with software"; concepts related to software artifacts. Classes: ContentIdentifier, File, Package, Sbom, Snippet, SoftwareArtifact. Vocabularies: ContentIdentifierType, FileKindType, SbomType, SoftwarePurpose.
- Security (namespace `.../terms/Security`): captures security-related information. Classes: CvssV, EpssVulnAssessmentRelationship, ExploitCatalogVulnAssessmentRelationship, SsvcVulnAssessmentRelationship, VexAffectedVulnAssessmentRelationship, VexFixedVulnAssessmentRelationship, VexNotAffectedVulnAssessmentRelationship, VexUnderInvestigationVulnAssessmentRelationship, VexVulnAssessmentRelationship, VulnAssessmentRelationship, Vulnerability. Vocabularies: CvssSeverityType, ExploitCatalogType, SsvcDecisionType, VexJustificationType.
- Build (namespace `.../terms/Build`): a Software Build converts inputs (source, config files, build environments, tools) to outputs using build tools. The profile adds the Element subclass `Build`. Required relationship types from Core: `hasInput`, `hasOutput`, `invokedBy` (Build to the invoking Agent). Optional: `hasHost`, `configures`, `ancestorOf`, `descendantOf`, `usesTool`. All Build relationships are scoped to the "build" `LifecycleScopeType`. `hasInput` may point to a config file or tool when its nature is unknown at creation.

## Annexes listed on the index

License matching guidelines and templates; Package URL (PURL) specification; RDF model; SPDX license expressions; SPDX Lite. Not read.
