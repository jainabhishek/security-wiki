# Secure Code Review Cheat Sheet — OWASP Cheat Sheet Series (raw capture)

> Source: https://cheatsheetseries.owasp.org/cheatsheets/Secure_Code_Review_Cheat_Sheet.html
> Publisher: OWASP Cheat Sheet Series · Date: living document, read 2026-12-16
> Captured: 2026-12-16 via `tools/fetch_text.py` (condensed paraphrase).

## Introduction

- Secure code review is manual examination of source code to find security flaws that automated tools often miss. It checks application logic, data flow, and implementation details, and needs human judgment and context.
- It complements SAST and DAST. Humans add most value in business logic, complex security implementations, and context-specific flaws.
- It differs from functional review by targeting input validation, authentication, authorization, cryptography, and attack vectors.
- Two review types:
  - Baseline review: the whole codebase. Use for new applications or major releases, legacy onboarding, compliance, and after incidents.
  - Diff-based review: changes only. Use for pull requests and commits, daily work, feature completion, and continuous validation.

## Methodology

- Preparation for all reviews: know the architecture and business needs; collect threat models and past findings; find critical assets and high-risk functions; read security requirements.
- Extra for baseline: map application boundaries and dependencies; analyze the security architecture; review incident history; audit third-party libraries.
- Extra for diff-based: list changed files and affected components; assess impact on existing controls; understand the purpose of the change; prioritize high-risk changes.
- Baseline steps: architecture anti-patterns; entry points and input validation; authentication and authorization; data-flow tracing; business logic; cryptography; error handling; configuration and deployment.
- Diff-based steps: impact on existing controls; new attack vectors; security at changed trust boundaries; new integrations; no regression; relevant security patterns.

## Vulnerability patterns (each links to another cheat sheet)

- Input validation (missing server-side checks, weak filtering; Input Validation and Mass Assignment sheets). SQL injection (string concatenation in queries). XSS (output encoding, DOM manipulation). Path traversal (unsafe path construction). Command injection (user input in commands). NoSQL injection. Authentication and session management. Access control (authorization checks, role checks, privilege escalation). Insecure deserialization. XXE. Cryptographic flaws. Related: CSRF, SSRF, and unvalidated redirects.

## Techniques

- Code pattern analysis: input processing, query construction and ORM use, file operations and paths, authentication and sessions, authorization checks, cryptographic operations and keys, error handling and logging, configuration loading and environment variables.
- Data-flow analysis: sources (user input, uploads, API calls, database reads, environment variables); processing (validation, transformation, logic, caching); sinks (database queries, file writes, output rendering, logging, external APIs); validate boundaries; check trust zones; classify data.
- Threat-based review: OWASP Top 10, STRIDE, attack trees, abuse cases, defense in depth.
- Business logic: state management and transitions, race conditions, transaction integrity and rollback, resource limits, authorization at each workflow step, workflow bypass.

## Checklists (selected items)

- Input validation: server-side validation regardless of client checks; allowlists, not blocklists; context-appropriate output encoding; file upload content checks, size limits, safe storage; parameterized queries (user data passed as parameters, not concatenated); length limits; Unicode handling; no sensitive data in errors.
- Authentication and sessions: strong password hashing with salt; lockout; session tokens with at least 128 bits of entropy; invalidate on logout and timeout; re-authenticate for sensitive actions; MFA for high-risk accounts; secure, time-limited password reset; cookies with `HttpOnly`, `Secure`, `SameSite`; limits on concurrent sessions.
- Authorization: server-side enforcement; default deny; IDOR prevention; admin functions protected; role assignments cannot be changed by users; prevent horizontal and vertical escalation; centralized access control logic.
- Cryptography: authenticated AES encryption; SHA-256 or stronger for integrity hashes; ML-KEM for key establishment; ML-DSA or SLH-DSA for new long-lived signatures; a documented migration plan for classical RSA or ECC (P-384 or P-521); key generation, storage, and rotation; certificate and hostname validation; cryptographically secure random numbers; encryption at rest and in transit; IV and nonce rules (CBC needs unpredictable IVs; GCM needs IV uniqueness per key); maintained libraries; side-channel care.
- Business logic: workflow state checks; race-condition protection; atomic transactions; rate limits and quotas; rules that direct API access cannot bypass.
- Configuration and deployment: secure defaults; environment separation; no hardcoded secrets, with storage and rotation; safe error handling; no sensitive data in logs; HTTP security headers; strong TLS; dependencies without known vulnerabilities.
- Security monitoring: log authentication failures and authorization violations; anomaly detection; audit trails; real-time alerts; log integrity; incident procedures.

## Tools

- Editors with security extensions (VS Code with ESLint and SonarLint; IntelliJ with SpotBugs and SonarLint; Eclipse; Vim or Neovim with linters).
- Command-line pattern checks, for example `grep -ri "password\s*=\|api_key\s*=\|secret\s*=" source/` for secrets; `grep -r "eval(\|exec(\|innerHTML\|document\.write" source/` for unsafe functions; `grep -r "SELECT.*+\|executeQuery.*+" source/` for injection.
- Human strengths: business logic flaws, context-specific flaws, authorization logic, race conditions, crypto misuse, architecture flaws. Techniques: code path tracing, state analysis, trust boundary mapping, threat modeling, attack scenario simulation.
- Tool integration: use SAST output to prioritize human review; dependency scanning; code quality metrics to find complex or often-changed code; run tools before the review; filter false positives by judgment; focus humans where tools cannot reach.
- Metrics: manual review coverage of critical paths; finding quality (valid findings to total); efficiency; trend over time.
- Templates: a finding report (title, severity, CWE, location, description, impact, reproduction, recommendation, references, status, assignee, due date) and a review summary (application, version or commit, reviewers, date, scope, counts by severity, key recommendations, overall risk).

## SDLC integration

- Baseline reviews: project start, major releases, architecture changes, compliance cycles, after incidents, legacy onboarding.
- Diff-based reviews: pull requests, pre-commit hooks, feature completion, sprint reviews, hotfixes, CI-triggered reviews.
- Hybrid: baseline for high-risk components and diff-based for routine changes; grow baseline coverage over several cycles; escalate from diff-based to baseline when a serious concern appears.
- Roles: security reviewers, developers, security champions. Practices: standard checklists and templates, a knowledge base of common issues, effectiveness metrics, regular training.
- Advanced: TOCTOU and atomic operations; business logic; architecture review (Secure Product Design cheat sheet); memory safety (buffer management, integer overflow, resource limits).
- References: OWASP Code Review Guide v2; NIST SP 800-218 SSDF v1.1.
