---
title: Secure Code Review Cheat Sheet (OWASP)
type: source
created: 2026-12-16
updated: 2026-12-16
author: OWASP Cheat Sheet Series
date: living document (read 2026-12-16)
source_url: https://cheatsheetseries.owasp.org/cheatsheets/Secure_Code_Review_Cheat_Sheet.html
source_path: raw/owasp-secure-code-review-cheat-sheet.md
source_id: S029
publisher: OWASP Cheat Sheet Series
evidence: community-guide
edition: living cheat sheet, read 2026-12-16
tags: [owasp, code-review, checklist, cheat-sheet, manual-review]
---

# Secure Code Review Cheat Sheet (OWASP)

> An OWASP checklist for people who review code for security: when to do a baseline or diff-based review, what to trace, and what to check.

## Summary

The cheat sheet splits secure review into two types. A baseline review covers the whole codebase. A diff-based review covers one change. It gives a method for each, a list of vulnerability patterns, data-flow and threat-based techniques, checklists for seven areas, tool tips, report templates, and advice for placing reviews in the development life cycle.

It says humans add most value where tools are weak: business logic, authorization, race conditions, cryptographic misuse, and design flaws. It also says to run automated tools first and use their output to direct the human review. It is a community guide, not a formal standard. It does not mention AI-assisted review.

## Key points

- Two review types: baseline (new application, major release, legacy onboarding, compliance, post-incident) and diff-based (pull requests, hotfixes, CI-triggered).
- Preparation: read threat models, past findings, and security requirements. Find critical assets.
- Data flow: list sources, trace processing, check sinks, validate each trust boundary.
- Session tokens need at least 128 bits of entropy. Cookies need `HttpOnly`, `Secure`, `SameSite`.
- Cryptography list: authenticated AES, SHA-256 or stronger, ML-KEM for key establishment, ML-DSA or SLH-DSA for new long-lived signatures, and a documented migration plan for classical RSA or ECC.
- IV rules: CBC needs unpredictable IVs. GCM needs a unique IV per key.
- Seven checklists: input validation, authentication and sessions, authorization, cryptography, business logic, configuration and deployment, security monitoring.
- Escalate from a diff-based review to a baseline review when a significant concern appears.

## Practical takeaways

- Add a security section to your pull request template with the diff-based steps: which trust boundary changed, which control is affected, which new integration is added.
- Turn the checklists into a `REVIEW.md` or reviewer prompt, so an AI reviewer and a human check the same things.
- Require a security-focused reviewer on changes to authentication, authorization, crypto, file handling, and deserialization code.
- Run SAST and dependency scanning before human review. Hand the findings to the reviewer.
- Run a baseline review of each high-risk component once a year, and after each incident.
- Name a security champion on each team to bridge developers and the security team.
- Use the finding template (severity, CWE, location, reproduction, fix, owner, due date) in your tracker.
- Track review coverage of critical code paths and the share of valid findings.

## Entities

[[owasp]], [[nist-ssdf]], [[owasp-top-10]]

## Concepts

[[secure-code-review]], [[secure-coding]], [[static-analysis]], [[threat-modeling]], [[secure-development-lifecycle]], [[memory-safety]]

## Notable claims & data

- Session tokens: at least 128 bits of entropy.
- Cryptography checklist includes post-quantum items (ML-KEM, ML-DSA, SLH-DSA), which is newer than many older checklists.
- Cites OWASP Code Review Guide v2 and NIST SP 800-218 v1.1.

## Connections

- [[anthropic-code-review]] and [[anthropic-claude-code-security-review]] automate part of the checks that this sheet assigns to human reviewers.
- [[owasp-samm]] places code review inside a maturity model for the whole organization.
- [[mitre-2026-cwe-top-25-key-insights]] ranks the weakness classes that this sheet tells reviewers to look for.
