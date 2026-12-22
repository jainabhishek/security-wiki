---
title: Secure development lifecycle
type: concept
created: 2026-12-16
updated: 2026-12-22
tags: [sdlc, ssdf, governance, process, devsecops]
---

# Secure development lifecycle

> A secure development lifecycle (SDL) is the set of security practices that a software team runs from design to release and after release, with named owners and recorded evidence.

## Definition

An SDL is a list of security practices tied to the stages of building software. The stages are plan, code, test, build, release, and operate. The list says what each stage must produce, such as a threat model, a review, a scan result, or a signed artifact.

Three frameworks define the common vocabulary:

- The NIST Secure Software Development Framework (SSDF) has four groups: Prepare the Organization (PO), Protect the Software (PS), Produce Well-Secured Software (PW), and Respond to Vulnerabilities (RV) ([[nist-sp-800-218-rev-1-ssdf-version]]). The SSDF states outcomes. It does not say how to reach them ([[nist-sp-800-218-rev-1-ssdf-version]]).
- Microsoft's SDL is a vendor process that is about 20 years old. Microsoft says it now runs as a "continuous SDL" that measures controls on every change ([[microsoft-evolving-microsoft-security-development-lifecycle-continuous]]).
- OWASP SAMM is a maturity model with five business functions and 15 practices: Governance, Design, Implementation, Verification, and Operations ([[owasp-samm]]).

Edition status as of 2026-12-16:

- SSDF SP 800-218 version 1.1 (2022-02-03) is the final text ([[nist-secure-software-development-framework]]).
- SSDF version 1.2 (SP 800-218 Rev. 1) is an initial public draft from 2025-12-17. Comments closed 2026-01-30 ([[nist-sp-800-218-rev-1-ssdf-version]]).
- SP 800-218A, the profile for generative AI and dual-use foundation models, is final (2024-07-26) ([[nist-secure-software-development-framework]]).

## Why it matters

A company that sells software has to show how it builds it. Buyers, regulators, and attackers all test the process, not only the product.

- The CISA form asks a producer to attest that it "presently makes consistent use of" four groups of SSDF-derived practices. The groups cover secure environments, trusted source code supply chains, provenance, and automated vulnerability checks with a disclosure program ([[cisa-secure-software-development-attestation-form]]). Under OMB M-26-05, agencies may choose to use the form. A false statement may violate 18 U.S.C. 1001 ([[cisa-secure-software-development-attestation-form]]).
- The UK Software Security Code of Practice lists 14 principles in four themes. Principle 1.1 asks a vendor to follow a secure development framework. The code says it reflects the SSDF and the EU Cyber Resilience Act ([[gov-software-security-code-practice]]).
- NIST SP 800-204D names SOLORIGATE (SolarWinds) and Log4Shell as its examples of supply chain failure, and it maps pipeline controls to SSDF tasks ([[nist-sp-800-204d-strategies-integration-software-supply]]).
- Code volume now strains the process. Anthropic reports that its engineers ship on average 8x as much code per quarter as in 2021 to 2025, and that Claude writes about 80% of the code it merges (`vendor-claim`) ([[anthropic-securing-ai-native-sdlc]]).
- ENISA says frontier AI shortens the time from vulnerability discovery to exploitation. It lists the need for a stronger secure SDLC as one of seven structural challenges (`standard`) ([[enisa-s-view-cybersecurity-frontier-ai-era]]).
- Practices decay without upkeep. Microsoft reports that in 2023 its SDL added 6 requirements, retired 6, and majorly updated 19 (`vendor-claim`) ([[microsoft-evolving-microsoft-security-development-lifecycle-continuous]]).

## What to do

This checklist suits a software company of 20 to 200 people. Steps come in order of value.

1. **Write the baseline down and use the SSDF v1.1 group names.** Use PO, PS, PW, and RV as the headings of your secure development policy. Assign one owner per group ([[nist-sp-800-218-rev-1-ssdf-version]]). Cite v1.1 when a customer asks for "the SSDF" ([[nist-secure-software-development-framework]]).
2. **Name one senior owner for software security.** The UK code calls this person the Senior Responsible Owner. Put the name in your security policy ([[gov-software-security-code-practice]]). CISA asks makers to lead from the top and to report progress to the board ([[cisa-secure-design-shifting-balance-cybersecurity-risk-principles]]).
3. **Require MFA and conditional access on the source host, the CI system, and the artifact registry.** Keep build environments apart from developer machines. Log who and what can sign in to them ([[cisa-secure-software-development-attestation-form]], [[gov-software-security-code-practice]]).
4. **Run automated checks on every change and before every release.** Use SAST, secret scanning, and dependency scanning. Keep the run records ([[cisa-secure-software-development-attestation-form]]). NISTIR 8397 lists eleven minimum verification techniques as a floor ([[nist-guidelines-minimum-standards-developer-verification-software]]).
5. **Add the NISTIR 8397 items you lack.** The list includes threat modeling, a hardcoded-secrets check, fuzzing, a web scanner for web services, and at least 80% statement coverage ([[nist-guidelines-minimum-standards-developer-verification-software]]). Treat the 80% as a floor. The report calls statement coverage the weakest common criterion ([[nist-guidelines-minimum-standards-developer-verification-software]]).
6. **Track every finding as a work item with an owner and a due date.** Measure the share resolved on time ([[microsoft-evolving-microsoft-security-development-lifecycle-continuous]]).
7. **Store evidence for each control.** Keep the scan run, the review, and the approval, so you can show what happened to an auditor or customer ([[microsoft-evolving-microsoft-security-development-lifecycle-continuous]]).
8. **Publish a vulnerability disclosure policy and a contact.** Use a `SECURITY.md` file and a `security.txt` file at `/.well-known/security.txt`. State the reply time you promise ([[gov-software-security-code-practice]], [[openssf-concise-guide-developing-more-secure-software]]).
9. **Keep an SBOM and build provenance for each release.** This meets the "provenance" group of the attestation form ([[cisa-secure-software-development-attestation-form]]). Make CI sign build evidence from a component that developers cannot edit ([[nist-sp-800-204d-strategies-integration-software-supply]]).
10. **Run a yearly SAMM self-assessment.** Score the 15 practices and raise two or three. For a small company, start with Secure Build, Secure Deployment, Defect Management, and Incident Management ([[owasp-samm]]).
11. **Review the practice list once a year.** Retire items that no longer help. The SSDF v1.2 draft adds this as PO.6, with a review of past "won't fix" decisions ([[nist-sp-800-218-rev-1-ssdf-version]], [[microsoft-evolving-microsoft-security-development-lifecycle-continuous]]).
12. **If you ship updates, add a staged rollout, a rollback path, and a block on older vulnerable versions.** The v1.2 draft calls this PS.4. Treat it as direction, not as final text ([[nist-sp-800-218-rev-1-ssdf-version]]).
13. **Add AI to the lifecycle.** Add prompts, tool output, retrieved documents, memory, and model or plugin updates to the threat model. Give each agent its own identity. Log agent actions. Write down how you stop an agent ([[microsoft-sdl-evolving-security-practices-ai-powered]]). Gate merges in CI and require each automated finding to carry a proof ([[anthropic-securing-ai-native-sdlc]]).
14. **If you train or fine-tune models, read SP 800-218A.** Record the source and hash of every training dataset. Put model weights under the same access control as source code ([[nist-sp-800-218a-secure-software-development-practices]]).
15. **Ask a lawyer before anyone signs a federal attestation.** Check OMB M-26-05 and your contract first ([[cisa-secure-software-development-attestation-form]]).

## Evidence

- `standard`: the SSDF, SP 800-218A, SP 800-204D, NISTIR 8397, the CISA attestation form, and the UK code are government documents. They state requirements and recommendations. They report no measured results ([[nist-secure-software-development-framework]], [[gov-software-security-code-practice]]).
- `standard`: OWASP SAMM is listed as a standard. This wiki holds only its structure and one 2026-10-14 blog post. It does not describe the levels or questions ([[owasp-samm]]).
- `vendor-claim`: Microsoft's 92% on-time resolution and 77% onboarding rise come from pilots with no baseline or sample size ([[microsoft-evolving-microsoft-security-development-lifecycle-continuous]]). The Anthropic figures (8x, 80%, 16% to 54% review comments) have no method ([[anthropic-securing-ai-native-sdlc]]).
- `community-guide`: the OpenSSF concise guide is a working-group list. It is not a measured study ([[openssf-concise-guide-developing-more-secure-software]]).
- No source here shows that following an SDL lowers the number of shipped vulnerabilities. The sources describe practices and attest to them. They do not measure outcomes.

## Tools and standards

- [[nist-ssdf]], [[nist]], [[cisa]], [[owasp]], [[openssf]], [[ncsc-uk]], [[enisa]], [[microsoft]]
- [[slsa]] for provenance. [[openssf-scorecard]] to check source settings. [[codeql]] for scan results.
- Standards and source pages: [[owasp-samm]], [[owasp-application-security-verification-standard-5-0]], [[etsi-en-304-223-v2-1-1]], [[nist-ai-risk-management-framework]].

## Related concepts

- [[threat-modeling]], [[secure-coding]], [[secure-code-review]], [[secure-by-design]]
- [[static-analysis]], [[fuzzing]], [[vulnerability-management]]
- [[software-supply-chain-security]], [[sbom]], [[signing-and-provenance]], [[ci-cd-security]]
- [[coordinated-vulnerability-disclosure]], [[incident-response]]
- [[coding-agent-security]], [[llm-application-security]]
- [[overview]] gives the wiki's thesis and a map of every concept page.

## Contradictions / open questions

- **Is the federal attestation form required?** The CISA landing page now cites OMB M-26-05 and says agencies "may choose" to use the form. The PDF text still describes the older M-22-18 requirement ([[cisa-secure-software-development-attestation-form]], form dated 2024-05-14, page read 2026-12-16). Check the contract, not the form.
- **Is SSDF v1.2 in force?** No. The NIST project page (updated 2026-10-06) still lists v1.1 as the final version and v1.2 as a draft from 2025-12-17 ([[nist-secure-software-development-framework]], [[nist-sp-800-218-rev-1-ssdf-version]]).
- **Formal methods.** NISTIR 8397 (2021-10) puts formal proof outside its scope ([[nist-guidelines-minimum-standards-developer-verification-software]]). The SSDF v1.2 draft (2025-12-17) adds an example that mentions formal methods "where appropriate" ([[nist-sp-800-218-rev-1-ssdf-version]]). The two documents do not conflict on a requirement, but they differ in stance.
- **Microsoft's SDL for AI is a plan.** The 2026-02-03 post names six topics for new guidance and says it will publish them "in the coming months" ([[microsoft-sdl-evolving-security-practices-ai-powered]]). This wiki has no later source that shows the guidance. The Windows post of 2026-07-09 says Microsoft is updating the SDL for AI-enabled attacks ([[blogs-evolving-windows-vulnerability-management-meet-speed-ai]]).
- **Scope of the AI profile.** SP 800-218A cites OWASP LLM Top 10 v1.1 and Executive Order 14110. The wiki did not check whether that order is in force ([[nist-sp-800-218a-secure-software-development-practices]]).
- **Gap.** The wiki holds no BSIMM source and no source that measures SDL outcomes.

## Appears in

- [[anthropic-securing-ai-native-sdlc]]
- [[aws-lean-verified-software-development]]
- [[blogs-evolving-windows-vulnerability-management-meet-speed-ai]]
- [[cisa-case-memory-safe-roadmaps]]
- [[cisa-secure-demand-guide-software-customers-can-drive]]
- [[cisa-secure-design-shifting-balance-cybersecurity-risk-principles]]
- [[cisa-secure-software-development-attestation-form]]
- [[engineering-llms-key-mutation-testing-better-compliance]]
- [[enisa-s-view-cybersecurity-frontier-ai-era]]
- [[etsi-en-304-223-v2-1-1]]
- [[first-psirt-services-framework-1-1]]
- [[github-guide-coordinated-vulnerability-disclosure-open-source-projects]]
- [[github-push-protection]]
- [[gov-software-security-code-practice]]
- [[microsoft-evolving-microsoft-security-development-lifecycle-continuous]]
- [[microsoft-incident-response-ai-systems]]
- [[microsoft-sdl-evolving-security-practices-ai-powered]]
- [[ncsc-vibe-coding-spectrum-approach-ai-assisted-software]]
- [[nist-ai-risk-management-framework]]
- [[nist-ai-rmf-generative-ai-profile]]
- [[nist-guidelines-minimum-standards-developer-verification-software]]
- [[nist-secure-software-development-framework]]
- [[nist-sp-800-204-security-strategies-microservices-based]]
- [[nist-sp-800-204c-implementation-devsecops-microservices-based]]
- [[nist-sp-800-204d-strategies-integration-software-supply]]
- [[nist-sp-800-218-rev-1-ssdf-version]]
- [[nist-sp-800-218a-secure-software-development-practices]]
- [[openai-s-frontier-governance-framework]]
- [[openssf-concise-guide-developing-more-secure-software]]
- [[openssf-secure-oss-project-guide-openssf-baseline-badge]]
- [[owasp-application-security-verification-standard-5-0]]
- [[owasp-ci-cd-security-cheat-sheet]]
- [[owasp-samm]]
- [[owasp-secrets-management-cheat-sheet]]
- [[owasp-secure-code-review-cheat-sheet]]
- [[owasp-threat-modeling-cheat-sheet]]
- [[owasp-vulnerability-disclosure-cheat-sheet]]
