# Codex Security: now in research preview — OpenAI (raw capture)

> Source: https://openai.com/index/codex-security-now-in-research-preview/
> Publisher: OpenAI · Date: 2026-03-06
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200; whole page read). Condensed paraphrase.

## Introduction (no heading)

- Codex Security is OpenAI's application security agent. It builds context about a project, finds complex vulnerabilities, and proposes fixes, aiming for fewer low-impact findings and false positives.
- Formerly named Aardvark. It began as a private beta with a small set of customers in 2025.
- Early internal use: it found a real SSRF and a critical cross-tenant authentication flaw, and OpenAI's security team patched them within hours.
- Beta quality numbers (OpenAI reports): on repeated scans of the same repositories, noise fell 84% in one case; findings with over-reported severity fell by more than 90%; false positive rates on detections fell by more than 50% across all repositories.
- Availability: research preview to ChatGPT Pro, Enterprise, Business, and Edu customers through Codex web, with free use for the next month.

## How Codex Security works

- Step 1, system context and threat model: it analyzes the repository for security-relevant structure and writes a project-specific threat model (what the system does, what it trusts, where it is exposed). Users can edit the threat model.
- Step 2, prioritize and validate: it searches for bugs using the threat model, ranks them by expected real-world impact, and pressure-tests findings in sandboxed validation environments. With an environment tailored to the project, it can validate in the running system and build working proofs of concept.
- Step 3, patch with system context: it proposes fixes that fit system intent and surrounding behavior, to limit regressions. Users can filter findings.
- Feedback: when a user changes a finding's criticality, it refines the threat model for later runs.
- Scale numbers (last 30 days, external beta repositories): more than 1.2 million commits scanned; 792 critical findings and 10,561 high-severity findings; critical issues in under 0.1% of scanned commits.

## Supporting the open source community

- OpenAI scanned open-source projects it depends on and shared high-impact findings with maintainers. Maintainers said the problem is too many low-quality reports, so OpenAI prioritizes high-confidence issues.
- Reported to OpenSSH, GnuTLS, GOGS, Thorium, libssh, PHP, Chromium, and others. Fourteen CVEs assigned (dual reporting on two).
- Codex for OSS: free ChatGPT Pro and Plus accounts, code review, and Codex Security for maintainers. vLLM already uses it.

## Get started

- Rollout to Enterprise, Business, and Edu over the coming days. Docs: developers.openai.com/codex/security.

## Appendix (CVEs found)

- GnuTLS: CVE-2025-32990 (certtool heap buffer overflow, off by one), CVE-2025-32989 (SCT extension parsing overread), CVE-2025-32988 (double-free in otherName SAN export).
- GOGS: CVE-2025-64175 (2FA bypass), CVE-2026-25242 (unauthenticated bypass).
- Thorium: CVE-2025-35430 (path traversal, arbitrary write), CVE-2025-35431 (LDAP injection), CVE-2025-35432 and CVE-2025-35436 (unauthenticated DoS and mail abuse), CVE-2025-35433 (session not rotated on password change), CVE-2025-35434 (disabled TLS verification in the Elasticsearch client), CVE-2025-35435 (division by zero DoS).
- GnuPG and related: CVE-2026-24881 (gpg-agent stack overflow via PKDECRYPT `--kem=CMS`), CVE-2026-24882 (TPM2 PKDECRYPT stack overflow), CVE-2025-15467 (CMS/PKCS7 AES-GCM ASN.1 parameters stack overflow), CVE-2025-11187 (PKCS#12 PBMAC1 PBKDF2 keyLength overflow and MAC bypass).
- A NETGEAR product security head is quoted as praising early access results.
