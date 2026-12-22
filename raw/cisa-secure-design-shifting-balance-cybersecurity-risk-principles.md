# Secure-by-Design: Shifting the Balance of Cybersecurity Risk — Principles and Approaches for Secure by Design Software (raw capture)

> Source: https://www.cisa.gov/resources-tools/resources/secure-by-design (PDF of the October 2023 update: https://www.cisa.gov/sites/default/files/2023-10/SecureByDesign_1025_508c.pdf)
> Publisher: CISA and 17 U.S. and international partners (including NSA, FBI, and the NCSC-UK) · Date: 2023-10-25 (update of the April 13, 2023 first edition)
> Captured: 2026-12-16 via `tools/fetch_text.py` (CISA page plus the 36-page PDF; condensed). Note: the PDF linked on the CISA page is the April 2023 first edition (15 pages, titled "Security-by-Design and -Default"). The capture uses the October 2023 PDF, which the page text describes. Read: pages 1-18 and 28-33 in full; pages 19-27 by their headings and list items. The manifest says "updated guide, 2025". The CISA page shows revision date October 25, 2023 and no 2025 update.

## Status

- Voluntary joint guidance. The October 2023 update has 17 U.S. and international partners (the page says "CISA and 17 U.S. and international partners"), with eight new co-sealers in the update: Czech Republic, Israel, Singapore, Korea, Norway, OAS/CICTE CSIRTAmericas, and Japan (JPCERT/CC and NISC).
- Based on feedback from hundreds of people and organizations. It expands three principles and adds tactics. It also applies to AI software and models.

## Definitions

- Secure by design: products built to reasonably protect against malicious actors gaining access to devices, data, and connected infrastructure. Includes risk assessment, tailored threat model, defense in depth, and a written roadmap to align the portfolio. Security cannot be "bolted on" later. Manufacturers should make hard, "invisible" tradeoffs such as moving to languages that remove widespread vulnerabilities.
- Secure by default: products are resilient against prevalent exploitation techniques out of the box without added charge. Security configuration is not the customer's problem. The text compares it to seatbelts in all new cars.
- The guide says a large set of vulnerabilities come from a relatively small set of root causes.
- "Secure by demand": customers should ask vendors hard questions and push them to publish their secure by design actions.

## The three principles

1. Take ownership of customer security outcomes. Cover application hardening, application security features, and secure default settings.
2. Embrace radical transparency and accountability. Includes complete and accurate advisories and CVE records. The text warns against counting CVEs as a negative metric, since a high count can show healthy testing.
3. Build organizational structure and leadership to achieve these goals (lead from the top). Executives make security a priority across the organization.

## Principle 1 details

- Patching one bug at a time while similar bugs remain exposes the root cause not fixed (example: input sanitization fixed in one code path, others missed). Unify the codebase to remove the class.
- Hardening guides do not scale. They are hard to find, complex, and assume expertise. Ship safe defaults. Evaluate settings continuously. Use alerts like a seatbelt chime. After a compromise, say whether a security feature or hardening step would have prevented it and consider making it the default at no charge.
- Measure results in the field, report them, and feed them into the SDLC.
- Secure by default practices listed: eliminate default passwords (and set password rules such as minimum length and blocking known breached passwords); conduct field tests of security UX; reduce hardening guide size (Pareto idea: simplify the 80% case); discourage unsafe legacy features (prefer clear upgrade paths over backwards compatibility); attention-grabbing, repeated alerts for unsafe states without alert fatigue (for example require a super administrator to acknowledge missing MFA at each login); secure configuration templates.
- Secure product development practices listed: document conformance to a secure SDLC framework (in the US, the NIST SSDF); document conformance to the CISA Cybersecurity Performance Goals (CPGs) or an equivalent, including protecting the development environment; vulnerability management that finds root causes and removes classes of vulnerability; responsibly use open source (vet packages, contribute back, sustain critical components); secure defaults for developers ("paved roads", "well-lit paths", for example a well-maintained library to prevent SQL injection); a workforce that understands security (training, hiring); test SIEM and SOAR integration; align with zero trust.
- Business practices listed: provide logging at no additional charge; eliminate "hidden taxes" for security features; embrace open standards; provide upgrade tooling.

## Principle 2 details (publish evidence)

- Secure by default: publish aggregate security statistics and trends, patching statistics (share of customers on the latest version), and data on unused privileges.
- Development practices: internal security controls; high-level threat models; detailed secure SDLC self-attestation; vulnerability transparency; publish SBOMs; publish a vulnerability disclosure policy.
- Governance: publicly name a secure by design senior executive; publish a secure by design roadmap; publish a memory-safety roadmap; publish results.

## Principle 3 details (lead from the top)

Include secure by design details in the business strategy; report regularly to the board; empower the secure by design executive; create meaningful internal incentives (for example in promotion criteria); create a secure by design council; create and evolve customer councils.

## Tactics (pages 28-32)

Secure by design tactics (written roadmap, with SSDF references): memory-safe languages (SSDF PW.6.1; examples named: C#, Rust, Ruby, Java, Go, Swift; short-term mitigations include ASLR, CFI, fuzzing, hardware features); secure hardware foundation (CHERI); secure software components (PW.4.1); web template frameworks with automatic escaping (PW.5.1); parameterized queries (PW.5.1); SAST and DAST (PW.7.2, PW.8.2) with root-cause analysis; code review (PW.7.1, PW.7.2); SBOM (PS.3.2, PW.4.1); vulnerability disclosure programs with legal safe harbor (RV.1.3); CVE completeness with CWE; defense in depth (narrow privileges, sandboxing); satisfy the CPGs. The text says a manufacturer that does not require phishing-resistant MFA for all employees "cannot be seen as delivering secure by design products".

Secure by default tactics: eliminate default passwords; mandate MFA for privileged users (opt-out, not opt-in; keep prompting enrollment); SSO by default at no extra cost (SAML or OIDC); secure logging at no extra charge, with SIEM-friendly integration (UTC, API access); a software authorization profile with roles and a warning on deviation; forward-looking security over backwards compatibility; shrink hardening guides; consider the UX cost of each setting.

Loosening guides: replace hardening guides with "loosening guides" that explain business risk of weakening a default, written in plain language. Executives decide tradeoffs.

Recommendations for customers: hold suppliers accountable; require security assessment before purchase; document risk acceptance with a senior executive; expect transparency on roadmaps.
