---
title: Software bill of materials (SBOM)
type: concept
created: 2026-12-16
updated: 2026-12-21
tags: [sbom, spdx, cyclonedx, vex, inventory]
---

# Software bill of materials (SBOM)

> A machine-readable list of the components inside a piece of software, with enough data to match each component to vulnerabilities, licenses, and its origin.

## Definition

An SBOM lists the components of one software version. CISA's 2026 minimum elements document splits an SBOM into data fields (SBOM metadata and component data) and practices and processes ([[cisa-2026-minimum-elements-software-bill-materials]]).

Two formats are in wide use: SPDX and CycloneDX ([[cisa-2026-minimum-elements-software-bill-materials]]).

- **CycloneDX 1.7.** Released 2025-10-21 and published by Ecma International as ECMA-424 on 2025-12-10. It comes in JSON, XML, and Protobuf. It also carries vulnerability and exploitability data, so one document can act as a VEX ([[cyclonedx-specification]]).
- **SPDX 3.0.1.** A Linux Foundation and OMG standard with nine profiles. Core plus Software is the baseline for SBOM exchange. The Security profile carries vulnerabilities and four VEX statement types ([[spdx-specification-v3-0-1]]). The page read shows no release date. The manifest records 2024-12-17 ([[spdx-specification-v3-0-1]]).

A VEX (vulnerability exploitability exchange) statement says whether a known CVE affects a product. The four SPDX VEX states are affected, fixed, not affected, and under investigation ([[spdx-specification-v3-0-1]]).

## Why it matters

An SBOM answers one question fast: which of our builds contain this component? That question decides how quickly you react when a library is compromised or has a new CVE.

- **Law and procurement ask for it.** The CISA document says it creates no new requirements. It notes that the EU Cyber Resilience Act (Regulation (EU) 2024/2847) requires an SBOM in technical documentation ([[cisa-2026-minimum-elements-software-bill-materials]]). CISA's Product Security Bad Practices asks vendors to keep an SBOM and scan each component ([[cisa-product-security-bad-practices]]). CISA's Secure by Demand guide tells buyers to ask for an SBOM in a standard machine-readable format, including open source ([[cisa-secure-demand-guide-software-customers-can-drive]]).
- **Responders need an inventory.** FIRST's multi-party coordination guidelines tell teams to keep an SBOM or dependency inventory, so they know which upstream bugs affect them and whom to tell downstream ([[first-guidelines-practices-multi-party-vulnerability-coordination-disc]]). Project Zero names a missing component inventory with owners as a cause of slow emergency fixes ([[project-zero-fix-bug-fix]]).
- **It has limits.** NIST SP 800-204D says SBOMs alone cannot do vulnerability management. They list the components to focus on ([[nist-sp-800-204d-strategies-integration-software-supply]]). CISA's document says a signature shows the SBOM is as the author made it. It does not show that the SBOM is accurate or complete ([[cisa-2026-minimum-elements-software-bill-materials]]).
- **AI adds components.** NIST SP 800-218A suggests tracking model provenance in an SBOM or with SLSA ([[nist-sp-800-218a-secure-software-development-practices]]). Microsoft's guidance says to add plugins, MCP servers, and prompt templates to your SBOM and pin their versions ([[microsoft-taxonomy-failure-modes-agentic-ai-systems-v2]]). OWASP's agentic list suggests an AIBOM for models, prompts, and tools ([[owasp-top-10-agentic-applications-2026]]). CISA and G7 partners issued separate AI SBOM minimum elements in May 2026. This wiki has not captured that document ([[cisa-2026-minimum-elements-software-bill-materials]]). Eight-nation guidance (March 2026) says to require and maintain an AIBOM and an SBOM for AI and ML systems ([[nsa-ai-ml-supply-chain-risks-mitigations]], p.6).

## What to do

1. **Generate an SBOM for every release in CI.** Use SPDX or CycloneDX at a current format version. Store it next to the release artifact. CISA says not to accept new SBOMs in deprecated format versions ([[cisa-2026-minimum-elements-software-bill-materials]], [[cyclonedx-specification]]).
2. **Check the tool output against the CISA element list.** Look for tool name and version, generation context, component hash, license, SBOM version, timestamp, and Package-URL (PURL) or CPE identifiers ([[cisa-2026-minimum-elements-software-bill-materials]]). Version 2.1 (2026-07-29) adds ten elements to the 2021 NTIA list, including SBOM Author Signature ([[cisa-2026-minimum-elements-software-bill-materials]]).
3. **Include transitive dependencies.** CISA sets no minimum depth. Fail the build when a project with a lockfile produces an SBOM with no dependencies ([[cisa-2026-minimum-elements-software-bill-materials]]).
4. **Write "unknown" or "withheld", never blank.** A recipient may treat an SBOM with withheld essential data as incomplete ([[cisa-2026-minimum-elements-software-bill-materials]]). In CycloneDX, fill `compositions` so readers know when the list is incomplete ([[cyclonedx-specification]]).
5. **Sign the SBOM and attach it to the build.** Use Sigstore `cosign attest` with predicate type `https://cyclonedx.org/bom` for CycloneDX ([[cisa-2026-minimum-elements-software-bill-materials]], [[cyclonedx-specification]]). GitHub artifact attestations can include an SBOM ([[github-artifact-attestations]]). See [[signing-and-provenance]].
6. **Validate in CI.** For SPDX 3.0.1, validate against the JSON Schema, and against the OWL and SHACL model if your tool supports it ([[spdx-specification-v3-0-1]]). Check that your tools read 3.0.1, because many still read SPDX 2.x ([[spdx-specification-v3-0-1]]).
7. **Publish VEX statements.** Say which CVEs in a component do not affect your product ([[cisa-2026-minimum-elements-software-bill-materials]], [[cyclonedx-specification]]). Rank your own findings with EPSS and VEX, as ENISA advises ([[enisa-s-view-cybersecurity-frontier-ai-era]]).
8. **Scan the SBOM against OSV and KEV on every build.** Watch NVD, OSV, and the CISA KEV catalog ([[owasp-software-supply-chain-security-cheat-sheet]], [[google-osv-open-source-vulnerabilities]]).
9. **Ask suppliers for SBOMs.** Add the request, and the supplier's disclosure policy URL, to your vendor review form ([[cisa-secure-demand-guide-software-customers-can-drive]]). Pin the required SPDX profiles in contracts, because conformance to one profile does not include the others ([[spdx-specification-v3-0-1]]).
10. **Keep an inventory that includes build tools and runner images.** GitHub-hosted runner images ship SBOMs as release assets in `actions/runner-images` ([[github-secure-use-reference]]). Inventory build tools as part of build hardening ([[owasp-software-supply-chain-security-cheat-sheet]]).
11. **Add agent components.** List MCP servers, plugins, skills, and prompt templates with pinned versions ([[microsoft-taxonomy-failure-modes-agentic-ai-systems-v2]], [[owasp-top-10-agentic-applications-2026]]).
12. **Satisfy the buyer's questions.** ASVS 5.0 requirement 15.1.2 asks for an SBOM-style inventory and components from trusted, maintained repositories ([[owasp-application-security-verification-standard-5-0]]). If you sell to US agencies, check whether the buyer still asks for the CISA attestation form. OMB M-26-05 makes its use optional ([[cisa-secure-software-development-attestation-form]]).

## Evidence

- `standard`: the CISA minimum elements v2.1 (2026-07-29), CycloneDX 1.7 (ECMA-424), SPDX 3.0.1, and ASVS 5.0 define the format and the fields ([[cisa-2026-minimum-elements-software-bill-materials]], [[cyclonedx-specification]], [[spdx-specification-v3-0-1]], [[owasp-application-security-verification-standard-5-0]]).
- `community-guide`: OWASP and OpenSSF guides advise publishing and consuming SBOMs ([[owasp-software-supply-chain-security-cheat-sheet]], [[openssf-concise-guide-developing-more-secure-software]]).
- No source here measures how many incidents an SBOM prevented or how fast it sped up a response. The case for SBOMs rests on standards and on logic: a list is the first step in finding what is affected.
- The capture of the CISA document did not read Appendices A and B. Field wording in the appendix may differ ([[cisa-2026-minimum-elements-software-bill-materials]]).
- The SPDX capture read the profile pages, not the class-by-class reference ([[spdx-specification-v3-0-1]]).

## Tools and standards

- Formats: SPDX 3.0.1 ([[spdx-specification-v3-0-1]]) and CycloneDX 1.7 ([[cyclonedx-specification]]).
- Entities: [[osv]], [[sigstore]], [[slsa]], [[cisa]], [[openssf]], [[github]].
- Standards: [[owasp-asvs]], [[nist-ssdf]].

## Related concepts

- [[software-supply-chain-security]]: the parent page.
- [[dependency-management]]: lockfiles are the input to SBOM generation.
- [[signing-and-provenance]]: signed SBOMs and build attestations.
- [[vulnerability-management]]: VEX, EPSS, and KEV decide what to fix first.
- [[coordinated-vulnerability-disclosure]] and [[incident-response]]: both start with "what do we ship?".
- [[mcp-security]]: MCP servers belong in the inventory.

## Contradictions / open questions

- **Required or optional.** The CISA document says it "does not create new requirements" ([[cisa-2026-minimum-elements-software-bill-materials]]). The EU Cyber Resilience Act requires an SBOM in technical documentation, according to the same document ([[cisa-2026-minimum-elements-software-bill-materials]]). The US attestation form is optional for agencies under OMB M-26-05, yet its PDF text still describes the older M-22-18 rule ([[cisa-secure-software-development-attestation-form]]). The legal duty depends on where you sell.
- **Co-authors.** The manifest says "CISA and partners". The PDF names NSA, FBI, and 15 foreign agencies ([[cisa-2026-minimum-elements-software-bill-materials]]).
- **CycloneDX version.** The overview page covers 1.7. The manifest records a later v1.7.2 tag dated 2026-09-17, which the page does not mention ([[cyclonedx-specification]]).
- **Signature scope.** CISA adds a signature element. CISA also says a signature does not check accuracy ([[cisa-2026-minimum-elements-software-bill-materials]]). NIST says SBOMs alone do not do vulnerability management ([[nist-sp-800-204d-strategies-integration-software-supply]]). Teams should not count an SBOM as a security control by itself.
- **Open question.** Format support differs by tool, and no source here compares tools. No source states whether SPDX 3.0.1 or CycloneDX 1.7 is better for a 20 to 200 person company.

## Appears in

[[nsa-ai-ml-supply-chain-risks-mitigations]] · [[cisa-memory-safe-languages-reducing-vulnerabilities-modern-software]] · [[cisa-2026-minimum-elements-software-bill-materials]] · [[cisa-product-security-bad-practices]] · [[cisa-secure-demand-guide-software-customers-can-drive]] · [[cisa-secure-design-shifting-balance-cybersecurity-risk-principles]] · [[cisa-secure-software-development-attestation-form]] · [[cncf-software-supply-chain-security-best-practices-v2]] · [[cyclonedx-specification]] · [[docs-open-source-insights-documentation]] · [[enisa-cra-single-reporting-platform-launched]] · [[enisa-s-view-cybersecurity-frontier-ai-era]] · [[first-common-vulnerability-scoring-system-v4-0]] · [[first-exploit-prediction-scoring-system]] · [[first-guidelines-practices-multi-party-vulnerability-coordination-disc]] · [[first-psirt-services-framework-1-1]] · [[github-artifact-attestations]] · [[github-secure-supply-chain-consumption-framework]] · [[github-secure-use-reference]] · [[google-introducing-oss-rebuild-open-source-rebuilt-last]] · [[google-osv-open-source-vulnerabilities]] · [[gov-code-practice-cyber-security-ai]] · [[microsoft-evolving-microsoft-security-development-lifecycle-continuous]] · [[microsoft-taxonomy-failure-modes-agentic-ai-systems-v2]] · [[microsoft-updating-taxonomy-failure-modes-agentic-ai-systems]] · [[ncsc-guidelines-secure-ai-system-development]] · [[nist-sp-800-204d-strategies-integration-software-supply]] · [[nist-sp-800-218a-secure-software-development-practices]] · [[openssf-concise-guide-developing-more-secure-software]] · [[openssf-principles-package-repository-security]] · [[openssf-security-focused-guide-ai-code-assistant-instructions]] · [[openssf-what-dependency-firewall]] · [[owasp-application-security-verification-standard-5-0]] · [[owasp-npm-security-cheat-sheet]] · [[owasp-practical-guide-secure-mcp-server-development]] · [[owasp-software-supply-chain-security-cheat-sheet]] · [[owasp-top-10-agentic-applications-2026]] · [[owasp-top-10-llm-applications-2026]] · [[owasp-vulnerable-dependency-management-cheat-sheet]] · [[project-zero-fix-bug-fix]] · [[slsa-specification-v1-2]] · [[spdx-specification-v3-0-1]]
