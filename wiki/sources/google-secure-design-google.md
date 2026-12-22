---
title: Secure by Design at Google
type: source
created: 2026-12-16
updated: 2026-12-16
author: Christoph Kern
date: 2024-03-04
source_url: https://research.google/pubs/secure-by-design-at-google/
source_path: raw/google-secure-design-google.md
source_id: S010
publisher: Google Research (Google Security Engineering)
evidence: vendor-claim
edition: Google whitepaper, 4 March 2024
status:
tags: [google, secure-by-design, safe-coding, invariants, developer-ecosystem]
---

# Secure by Design at Google

> An 8-page Google whitepaper that argues security comes from the developer ecosystem, and describes "Safe Coding" and "Safe Deployment" as the way Google enforces security invariants.

## Summary

Christoph Kern says the security of a product emerges from the libraries, frameworks, tools, and platforms that built it. Google therefore makes the ecosystem enforce security properties ("invariants") instead of asking each engineer to remember rules. The paper gives four example invariants (TLS for untrusted networks, an authorization policy for every API request, bound parameters for every SQL call, valid pointers at every dereference). It describes Safe Coding for code and Safe Deployment for production. The paper is Google's description of its own practice. It gives few measurements, and nobody outside Google can check its claims.

## Key points

- The paper says that coding guidelines, training, and bug finding after the fact do not substantially cut the remaining rate of memory safety and injection bugs.
- Google reports that it has "all but eliminated" XSS and SQL injection in web applications built on its premier internal frameworks.
- Safe Coding makes unsafe constructs fail at compile time through types, APIs, frameworks, or conformance checks.
- Memory-safe languages (Java, Go, Rust) prevent the memory safety weaknesses ranked 1, 4, and 7 in the "Stubborn Weaknesses" list.
- Safe Deployment: Config-as-Code with conformance checks, and Zero Touch Prod (every production change comes from trusted automation, prevalidated software, or an audited break-glass step).
- Authorization example: put authentication and authorization in the application framework with a declarative policy. Then you inspect the framework, not every request handler.
- "Well-lit paths": opinionated frameworks for application archetypes.
- Stated cost: Safe Coding needs an initial investment ("modest" to "very significant") to bring existing code into conformance.

## Practical takeaways

- Write your key security rules as invariants ("every endpoint passes the authorization check") and put the check in a shared framework or middleware, not in each handler.
- Ban string-built SQL with a lint rule or a wrapper type that only accepts bound parameters. Fail the build on violations.
- Provide one approved library for each risky job (HTML output, SQL, file paths, HTTP clients that call user-supplied URLs). Make the unsafe API hard to import.
- Move production changes through automation and code review. Keep an audited break-glass path.
- Pick a memory-safe language for new components that handle untrusted input.

## Entities

[[google]]

## Concepts

[[secure-by-design]], [[secure-coding]], [[memory-safety]], [[repository-access-control]], [[static-analysis]], [[ci-cd-security]]

## Notable claims & data

- "All but eliminated" XSS and SQL injection is a Google claim for its internal frameworks. The paper gives no counts. [[google-secure-design-google-s-perspective-memory-safety]] gives Gmail and Google Photos examples.
- The paper cites CWE "Stubborn Weaknesses" ranks (memory safety at 1, 4, 7; XSS 2; SQL injection 3). Those ranks date from the paper's year, so compare them with [[mitre-2026-cwe-top-25-most-dangerous-software]] before you reuse them.

## Connections

- [[google-secure-design-google-s-perspective-memory-safety]] applies the same Safe Coding idea to memory safety.
- [[cisa-secure-design-shifting-balance-cybersecurity-risk-principles]] names the same idea as "paved roads" or "well-lit paths" and recommends parameterized queries.
- [[owasp-top-10-2025]] has an "Insecure Design" category that this paper addresses.
