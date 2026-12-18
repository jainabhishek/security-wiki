---
title: 2026 CWE Top 25 Most Dangerous Software Weaknesses
type: source
created: 2026-12-16
updated: 2026-12-18
author: MITRE CWE program
date: 2026-12
source_url: https://cwe.mitre.org/top25/archive/2026/2026_cwe_top25.html
source_path: raw/mitre-2026-cwe-top-25-most-dangerous-software.md
source_id: S001
publisher: MITRE (CWE)
evidence: standard
edition: CWE Top 25, 2026 list
status:
tags: [cwe, weaknesses, secure-coding, kev, epss]
---

# 2026 CWE Top 25 Most Dangerous Software Weaknesses

> MITRE's ranked list of the 25 weakness types that cause the most dangerous real-world vulnerabilities, with counts, KEV links, CVSS, and EPSS for each.

## Summary

MITRE publishes the CWE Top 25 each year. The 2026 page ranks 25 weakness types (CWE IDs) by a score. For each weakness it lists the score, the number of CVEs counted, the number of those CVEs in the CISA Known Exploited Vulnerabilities (KEV) catalog, the average CVSS score, the average EPSS score, and the rank in the 2025 list. The page was last updated on 2026-12-15. The fetched page text did not include the "Methodology" and "Key Insights" tabs, so this page does not describe how MITRE computes the score.

## Key points

- Rank 1 is CWE-79 (cross-site scripting), score 44.24, 7,945 CVEs, 3 in KEV. Rank 2 is CWE-78 (OS command injection), score 44.19, 2,034 CVEs, 16 in KEV. Rank 3 is CWE-89 (SQL injection), score 39.93.
- Ranks 4 to 8 are CWE-306 (missing authentication), CWE-284 (improper access control), CWE-94 (code generation), CWE-22 (path traversal), and CWE-502 (deserialization of untrusted data).
- CWE-78 has the most KEV entries (16). CWE-94 has 14. CWE-306 has 13.
- Authentication and access-control weaknesses rose: CWE-306 (21 to 4), CWE-287 (31 to 14), CWE-288 (33 to 17), CWE-284 (19 to 5), CWE-269 (29 to 18).
- CWE-693 (protection mechanism failure) rose from rank 88 to rank 23, the largest jump.
- CWE-918 (server-side request forgery) rose from 22 to 13.
- Five memory-safety weaknesses remain in the list: CWE-416 (rank 9), CWE-787 (12), CWE-122 (16), CWE-121 (19), CWE-125 (20). CWE-787 fell from 5 to 12 and CWE-125 from 8 to 20.
- Average EPSS is highest for CWE-77 (3.07%), CWE-78 (2.56%), and CWE-288 (2.35%).

## Practical takeaways

- Use the list to pick rules for static analysis. Turn on CodeQL or Semgrep-style rules for CWE-79, CWE-78, CWE-89, CWE-94, CWE-22, CWE-502, CWE-918, and CWE-434 first.
- Add an authorization test for each new endpoint. This covers CWE-306, CWE-284, CWE-862, and CWE-863. The first three rank in the top ten.
- Prefer a memory-safe language for new native components. Five Top 25 entries are memory errors.
- Rank your own fixes with KEV membership and EPSS, not with CVSS alone. The table shows that rank 1 (XSS) has 3 KEV entries and an average CVSS of 6.11, while rank 2 has 16 KEV entries.
- Map findings from your scanners to CWE IDs, so you can compare them with this list each year.

## Entities

[[mitre]], [[cwe-top-25]], [[cisa]], [[owasp-top-10]]

## Concepts

[[secure-coding]], [[vulnerability-management]], [[static-analysis]], [[memory-safety]]

## Notable claims & data

- Counts, KEV counts, CVSS, and EPSS values are as shown on the page on 2026-12-16. They are MITRE's published numbers, not recomputed.
- The scoring method is not in the captured text. A concept page that cites the method must read the "Methodology" tab first.

## Connections

- [[owasp-top-10-2025]] groups many of the same CWEs into 10 categories. OWASP explains that it uses categories because "not all CWEs exist in all programming languages" (see that page).
- The CISA and NSA guide "Memory Safe Languages: Reducing Vulnerabilities in Modern Software Development" (S045, not captured) and [[google-rust-android-move-fast-fix-things]] address the memory-safety weaknesses in ranks 9, 12, 16, 19, and 20.
- [[owasp-application-security-verification-standard-5-0]] holds the requirements that prevent many of these weaknesses.
