---
title: OWASP Top 10:2025
type: source
created: 2026-12-16
updated: 2026-12-16
author: Andrew van der Stock, Brian Glas, Neil Smithline, Tanya Janca, Torsten Gigler
date: 2025-11
source_url: https://owasp.org/Top10/2025/
source_path: raw/owasp-top-10-2025.md
source_id: S005
publisher: OWASP
evidence: standard
edition: OWASP Top 10:2025
status:
tags: [owasp, top-10, web-security, supply-chain, awareness]
---

# OWASP Top 10:2025

> The 2025 edition of OWASP's awareness list of the ten most critical web application security risks. It adds Software Supply Chain Failures and Mishandling of Exceptional Conditions.

## Summary

The Top 10:2025 is the eighth edition. It ranks ten risk categories. Each category groups several CWEs. OWASP ranked the categories using testing data from more than 2.8 million applications and a community survey. Eight categories come from the data and two come from the survey. This page rests on the landing page, the Introduction, and all ten category pages (A01 to A10). Each category page has a description, a score table, prevention steps, example attack scenarios, and the list of mapped CWEs.

## Key points

- List: A01 Broken Access Control, A02 Security Misconfiguration, A03 Software Supply Chain Failures, A04 Cryptographic Failures, A05 Injection, A06 Insecure Design, A07 Authentication Failures, A08 Software or Data Integrity Failures, A09 Security Logging & Alerting Failures, A10 Mishandling of Exceptional Conditions.
- Two new categories: A03 (the whole dependency, build, and distribution ecosystem, not only known-vulnerable components) and A10 (24 CWEs: error handling, logic errors, failing open). SSRF is now inside A01.
- A01: 40 CWEs, the most occurrences (1,839,701) and 32,654 CVEs. Prevention: deny by default, enforce checks only in trusted server-side code, enforce record ownership, rate limit APIs, keep JWTs short-lived.
- A02: 16 CWEs, up from #5. Prevention: an automated, repeatable hardening process, the same configuration in every environment with different credentials, annual manual checks if not automated, and short-lived platform credentials instead of static keys.
- A03: only 6 CWEs and 11 CVEs, but the highest average exploit (8.17) and impact (5.23) scores. Prevention: central SBOM, transitive dependency tracking, signed packages, staged rollouts, separation of duties, hardened repository and build server, and signed and immutable artifacts. The scenarios are SolarWinds 2019, the Bybit theft of $1.5 billion in 2025, and the 2025 Shai-Hulud npm worm.
- A04: 32 CWEs. Prevention: classify data, TLS 1.2 or higher with forward secrecy and HSTS, Argon2, yescrypt, scrypt, or PBKDF2-HMAC-SHA-512 for passwords, authenticated encryption, no MD5, SHA1, or CBC, and a post-quantum plan so high-risk systems are ready by the end of 2030.
- A05: 37 CWEs and the most CVEs (62,445). Prevention: parameterized interfaces first. Validation and escaping are fallbacks that OWASP calls error-prone. Prompt injection for LLMs is covered by the OWASP LLM Top 10 instead.
- A06: 39 CWEs. Prevention: a secure development lifecycle, paved-road components, threat modeling of authentication, access control, and key flows, security language in user stories, and use and misuse case tests.
- A07: 36 CWEs. Prevention: MFA, no default credentials, check passwords against breached lists, follow NIST 800-63b, no forced rotation, same message for every login failure, a server-side session manager, and a check of `aud` and `iss` on JWTs.
- A08: 14 CWEs. Prevention: signatures on software and data, trusted repositories, code and configuration review, a separated CI/CD pipeline, and no unsigned serialized data from untrusted clients.
- A09: 5 CWEs. Name now stresses alerting. Prevention: log all security control outcomes, protect log integrity, alert on suspicious behavior, write playbooks, add honeytokens, and fail closed on errors.
- A10: 24 CWEs. Prevention: catch errors where they occur, roll back whole transactions and fail closed, add rate limits and quotas, and use one central and global exception handler.
- Counting method: an application counts once per CWE, however many instances it has. 248 CWEs sit in the 10 categories.
- OWASP did not use CVSS v4 for exploit and impact scores. v4 has no separate Exploit and Impact scores.

## Practical takeaways

- Use the ten categories as the headings of your developer training and your code review checklist.
- A01: write one shared authorization function and call it from every route. Add a test for each route that checks a user cannot read another user's record (the IDOR case). Remove `.git` and backup files from web roots.
- A02: build each environment from the same automated template (infrastructure as code) and run a configuration check in CI. Use platform roles or short-lived credentials, not static keys, in code and pipelines.
- A03: this is a build-pipeline topic. Generate an SBOM on each build. Pin and review dependencies. Turn on MFA and branch protection for the code repository. Separate duties so one person cannot push code to production alone. Sign build artifacts and promote them, do not rebuild per environment. Use staged rollouts for vendor updates.
- A04: set the TLS minimum to 1.2, turn on HSTS, and hash passwords with Argon2 or scrypt. Do not keep sensitive data you do not need.
- A05: use parameterized queries everywhere. Add a CI check (SAST) that fails on string-built SQL and `exec` calls.
- A06: run a 30-minute threat model for each new feature that touches authentication, authorization, payments, or uploads. Write misuse-case tests.
- A07: require MFA for staff and admin accounts. Check new passwords against a breached list. Do not force routine rotation.
- A08: allow only signed or checksummed software and data. Do not deserialize untrusted data without an integrity check.
- A09: alert on security log events. Do not only collect them. Write a playbook for each alert.
- A10: add failure tests. Check that your code fails closed when a dependency, a parser, or an authorization call errors. Wrap multi-step changes in transactions.
- For testable requirements per category, use OWASP ASVS 5.0 ([[owasp-application-security-verification-standard-5-0]]).

## Entities

[[owasp]], [[owasp-top-10]], [[owasp-asvs]], [[cwe-top-25]], [[mitre]]

## Concepts

[[secure-coding]], [[software-supply-chain-security]], [[dependency-management]], [[ci-cd-security]], [[threat-modeling]], [[vulnerability-management]]

## Notable claims & data

- Score table per category (CWEs, max and average incidence rate, max and average coverage, weighted exploit and impact, occurrences, CVEs). Examples: A01 40 CWEs, 3.74% average incidence, 1,839,701 occurrences, 32,654 CVEs. A02 16 CWEs, 3.00%, 719,084, 1,375. A03 6 CWEs, 5.72%, 215,248, 11. A04 32 CWEs, 3.80%, 1,665,348, 2,185. A05 37 CWEs, 3.08%, 1,404,249, 62,445. A06 39 CWEs, 1.86%, 729,882, 7,647. A07 36 CWEs, 2.92%, 1,120,673, 7,147. A08 14 CWEs, 2.75%, 501,327, 3,331. A09 5 CWEs, 3.91%, 260,288, 723. A10 24 CWEs, 2.95%, 769,581, 3,416. The full table is in the raw capture.
- A01 notable CWEs: CWE-200, CWE-201, CWE-352, CWE-918 (SSRF). A02: CWE-16, CWE-611 (XXE). A03: CWE-1104 and CWE-1395. A04: CWE-327, CWE-331, CWE-338. A05: CWE-79 (more than 30,000 CVEs) and CWE-89 (more than 14,000 CVEs). A06: CWE-434, CWE-501, CWE-522. A07: CWE-287, CWE-384, CWE-798. A08: CWE-502, CWE-829, CWE-915. A09: CWE-117, CWE-532, CWE-778. A10: CWE-209, CWE-476, CWE-636.
- The OWASP pages disagree with themselves in small ways. The Introduction says A03 has 5 CWEs, A05 has 38, and A01 averages 3.73%. The category pages say 6, 37, and 3.74%. Inside the A03 category page itself, the text says the average incidence rate is 5.19, and the table says 5.72%. Use the category page figures and expect small differences.
- OWASP reports that it saw "noticeable improvements" in threat modeling and secure design since the A06 category began in 2021. This is OWASP's judgment, not a measurement.
- The A09 scenarios (a health plan breach of more than 3.5 million children's records, an Indian airline breach, a European airline fine of 20 million pounds) are OWASP's examples and name no source in the text.

## Connections

- [[mitre-2026-cwe-top-25-most-dangerous-software]] ranks single CWEs. OWASP groups CWEs and explains why.
- [[owasp-application-security-verification-standard-5-0]] holds the verification requirements for these risks.
- [[github-disrupting-supply-chain-attacks-npm-github-actions]] describes attacks of the kind A03 covers. A03 names the 2025 Shai-Hulud npm worm.
