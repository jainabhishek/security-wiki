# Product Security Bad Practices (Version 2) — CISA with the FBI (raw capture)

> Source: https://www.cisa.gov/resources-tools/resources/product-security-bad-practices
> Publisher: CISA (with the FBI) · Date: 2025-01-17 (revision date; v1.0 was October 2024)
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200, condensed). Read in full.

## Status and scope

- Voluntary, non-binding guidance. Authors: CISA and the FBI. Part of the Secure by Design initiative.
- For software manufacturers of on-premises software, cloud services, SaaS, and software that runs on OT or embedded products. The 13 items are written as "exceptionally risky" mainly for products used for critical infrastructure or national critical functions (NCFs).
- The list is focused. Absence from the list does not mean a practice is acceptable.
- Change record: v1.0 October 2024; v2.0 January 2025, after 78 public comments. v2.0 added three bad practices (insecure or outdated cryptography, hardcoded credentials, product support periods), more memory-safety context, more examples for SQL injection and command injection, clearer KEV patching timelines, MFA language for OT, and support for phishing-resistant MFA.
- Three categories: product properties (1 to 8), security features (9 and 10), organizational processes and policies (11 to 13).

## The 13 bad practices and recommended actions

**Product properties**

1. Starting a new product line in a memory-unsafe language (for example C or C++) when a memory-safe language is readily available. For existing products in memory-unsafe languages: no published memory safety roadmap. Roadmap should prioritize network-facing code and sensitive functions such as cryptography. Recommended: build new product lines in memory-safe languages; publish a memory safety roadmap by the end of 2025. The roadmap duty does not apply to products with an announced end-of-support date before 2030-01-01. CWE-119.
2. User input placed directly in a raw SQL query string. Recommended: parameterized queries, prepared statements, or an ORM that generates parameterized queries. CWE-89.
3. User input placed directly in an OS command string. Recommended: keep command input separate from the command; use library functions in place of running a command; restrictive allowlists of alphanumeric characters and underscores. Excludes software that intentionally gives users a shell. CWE-78.
4. Default passwords (universally shared passwords with no required change). Recommended: random instance-unique initial passwords; require a strong password at install; time-limited setup passwords that disable themselves; physical access for setup; campaigns to move existing deployments off defaults. CWE-1392 and CWE-1393.
5. Releasing with a component that has an exploitable vulnerability in the CISA KEV catalog, and not patching later KEVs. Recommended: patch KEVs in components before release; for a new KEV, issue a patch at no cost within 30 days from the date a patch for the component is available; warn users of the risk; if the KEV is not exploitable in the product, publish written documentation (ideally as VEX, machine-readable). For KEVs published within 30 days before planned release, the same 30-day rule applies.
6. Releasing with open-source components that have critical vulnerabilities (critical = CVSS 9.0 or more), and not patching later ones. Recommended actions: keep an SBOM in an industry-standard machine-readable format and give it to customers; run security scanning on each open-source component, its transitive dependencies, and each update; pick well-maintained projects and contribute to them; compare alternatives; download from package repositories that follow security best practice; monitor CVEs and end-of-life; cache copies of all open-source dependencies in your own build systems and do not update products directly from unverified public sources; budget for major-version upgrades. An open source program office (OSPO) can centralize this.
7. Known insecure or deprecated cryptography, or no encryption in transit or at rest. Recommended: modern algorithms; avoid TLS 1.0/1.1, MD5, SHA-1, and DES; begin supporting standardized post-quantum algorithms per NIST guidance; modern TLS for all websites.
8. Hardcoded credentials or secrets in source code. Recommended: use a secret manager that CI/CD pipelines and applications call; scan for secrets in the development process.

**Security features**

9. No MFA, including phishing-resistant MFA, in the baseline product; no MFA by default for administrator accounts (exception: announced end-of-support before 2028-01-01). For OT where MFA could create safety risk, use other effective authentication and publish a threat model. Recommended: support MFA natively or through an external identity provider (standards-based single sign-on); require MFA for administrators; let administrators require MFA for users. Passkeys count as phishing-resistant, even as the sole method.
10. Not giving customers logs and capabilities, in the baseline product, to collect evidence of intrusion. Minimum areas: configuration changes or reads; identity (sign-in, token creation) and network flows where relevant; data access or creation of business-relevant data. Recommended: machine-readable logs in an industry-standard format; for cloud and SaaS, keep the logs at least 6 months at no extra charge.

**Organizational processes and policies**

11. Not issuing CVEs in a timely way for at least all critical or high-impact vulnerabilities (high = CVSS 7.0 or more), and not including the CWE field in each CVE record.
12. No published vulnerability disclosure policy (VDP) that includes the product in scope. Recommended VDP content: authorize testing by the public; commit to no legal action against good-faith research; give a clear reporting channel; allow public disclosure in line with coordinated vulnerability disclosure and international standards (ISO 29147 cited). Fix valid reports in a timely, risk-ranked way.
13. For on-premises products: not clearly stating the support period. Recommended: state the support period at sale, and provide security updates through all of it.

## Cross-references the document gives

SSDF tasks PW.4.4, PW.5.1, PW.6.1, PW.9, PW.9.1, RV.1.3; CISA Secure by Design Pledge goals; Binding Operational Directive 22-01 (KEV).
