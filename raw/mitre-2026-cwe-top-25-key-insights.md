# 2026 CWE Top 25: Key Insights — MITRE CWE (raw capture)

> Source: https://cwe.mitre.org/top25/archive/2026/2026_key_insights.html
> Publisher: MITRE (CWE Program; sponsored by DHS CISA) · Date: 2026-12 (page last updated 2026-12-16)
> Pages read: https://cwe.mitre.org/top25/archive/2026/2026_key_insights.html ; https://cwe.mitre.org/top25/archive/2026/2026_cwe_top25.html (the ranked list)
> Captured: 2026-12-16 via `tools/fetch_text.py` (condensed paraphrase).

## Method and dataset

- The 2026 list uses 81,550 CVE Records published 2025-10-01 to 2026-09-30. The 2025 list used 39,080.
- Scoring now combines frequency and severity with evidence of exploitation. Two normalized exploitation measures get equal weight: the count of mapped CVEs in the CISA KEV Catalog, and the average EPSS score of mapped CVEs (EPSS snapshot of 2026-12-01).
- A weakness needs a normalized frequency of at least 0.01 (at least 1% of the largest mapping count). In 2026 that means at least 81 mappings.
- When a CVE maps to both a parent CWE and one of its children, the team removed the parent mapping. This touched 6,087 CVE Records from 135 CNAs. The most removed were CWE-74, CWE-119, CWE-284.
- The team did not roll mappings up to View-1003 and did not ask CNAs to adjust mappings.
- Because the data set doubled, the team says changes in frequency are probably not informative. In 2025 only 6 CWEs had over 1,000 CVE mappings. In 2026, 23 did.

## Ranked list (rank, CWE, name, score, mappings, CVEs in KEV)

1. CWE-79 Cross-site scripting — 44.24, 7945, KEV 3
2. CWE-78 OS command injection — 44.19, 2034, KEV 16
3. CWE-89 SQL injection — 39.93, 3901, KEV 7
4. CWE-306 Missing authentication for critical function — 39.09, 1603, KEV 13
5. CWE-284 Improper access control — 38.28, 3587, KEV 7
6. CWE-94 Code injection — 37.99, 1857, KEV 14
7. CWE-22 Path traversal — 37.73, 2630, KEV 10
8. CWE-502 Deserialization of untrusted data — 36.47, 1219, KEV 11
9. CWE-416 Use after free — 34.84, 2733, KEV 5
10. CWE-862 Missing authorization — 33.73, 4530, KEV 2
11. CWE-20 Improper input validation — 33.32, 1924, KEV 8
12. CWE-787 Out-of-bounds write — 33.02, 1563, KEV 8
13. CWE-918 Server-side request forgery — 32.91, 1921, KEV 8
14. CWE-287 Improper authentication — 32.80, 803, KEV 10
15. CWE-434 Unrestricted upload of dangerous file type — 30.38, 910, KEV 6
16. CWE-122 Heap-based buffer overflow — 29.82, 1509, KEV 4
17. CWE-288 Authentication bypass using alternate path or channel — 29.22, 299, KEV 7
18. CWE-269 Improper privilege management — 29.15, 1200, KEV 4
19. CWE-121 Stack-based buffer overflow — 28.22, 1337, KEV 2
20. CWE-125 Out-of-bounds read — 28.20, 2119, KEV 2
21. CWE-200 Exposure of sensitive information to an unauthorized actor — 27.51, 1944, KEV 3
22. CWE-863 Incorrect authorization — 26.99, 1796, KEV 2
23. CWE-693 Protection mechanism failure — 26.70, 500, KEV 5
24. CWE-77 Command injection (general) — 26.69, 752, KEV 2
25. CWE-98 PHP include/require filename control — 26.61, 810, KEV 2

(The ranked page also shows average CVSS and average EPSS per CWE. Examples: CWE-79 CVSS 6.11, EPSS 0.32%; CWE-78 CVSS 8.17, EPSS 2.56%.)

## Analysis (key insights page)

- CWE-79 stays #1 and is the most mapped weakness (7,945). It leads CWE-78 by 0.05 points. CWE-78 has only 2,034 mappings but a higher average CVSS, KEV count, and average EPSS. CWE-78 rose 7 places to #2. CWE-89 is #3. CWE-94 rose to #6.
- CWE-306 climbed 17 places to #4, the largest gain among weaknesses that stayed in the list. The team ties it to a high KEV count and relatively high average EPSS.
- CWE-284 rose 14 places to #5. CWE-918 rose 9 places to #13. Both have fairly high frequency and above-average KEV counts.
- Five weaknesses entered: CWE-287 (from #31 to #14), CWE-288 (#33 to #17), CWE-269 (#29 to #18), CWE-693 (#88 to #23), CWE-98 (#28 to #25).
- Five weaknesses dropped out: CWE-352 CSRF (#3 to #44), CWE-120 classic buffer overflow (#11 to #27), CWE-476 NULL pointer dereference (#13 to #43), CWE-639 authorization bypass through user-controlled key (#24 to #26), CWE-770 allocation of resources without limits (#25 to #38).
- Among those that stayed: CWE-125 fell from #8 to #20, CWE-787 from #5 to #12, CWE-862 from #4 to #10.
- The CSRF drop comes from the exploitation emphasis. CWE-352 has 1,272 mappings but KEV count 1 and average EPSS 0.2%. The team says it is unclear whether CSRF is rarely exploited or hard to detect, because attacks look like legitimate requests.
- CWE-476 and CWE-770 also dropped (over 1,000 mappings each, KEV count 1, low EPSS). The team notes both usually cause denial of service, which may explain the low exploitability score.

## Mapping quality

- Each CWE has a mapping usage recommendation: Allowed, Allowed-with-Review, Discouraged, Prohibited.
- The Top 25 received 51,426 mappings. Allowed: 28,041 (54.53%, 12 CWEs). Allowed-with-Review: 13,427 (26.11%, 7 CWEs). Discouraged: 9,958 (19.36%, 6 CWEs). Discouraged was 5.42% in 2025.
- Examples of misuse: over 2,000 CWE-284 mappings came from a single vendor CNA (109 CNAs used it). CWE-693 was used by 50 CNAs, and two of them made about 40% of the mappings. CWE-200 had over 2,000 mappings across 120 CNAs, about 23% from one CNA.
- Possible causes the team lists: little CNA engagement, keyword matching, more CVEs handled in 2026, and imprecise automated mapping.
- Abstraction types, most abstract to most specific: Pillar, Class, Base, Variant. CWE has over 900 weaknesses. The program recommends Base and Variant for root-cause mapping. Class only if no Base or Variant fits. Pillar almost never.
- Top 25 mappings by abstraction: Base 28,001 (54.45%, 12 CWEs); Class 12,949 (25.18%, 7); Pillar 4,087 (7.95%, 2); Variant 6,389 (12.42%, 4).
- The team asks CNAs to use precise mappings and points to the CVE-to-CWE Root Cause Mapping Guidance.
- The page says each year's scores reflect that year's formula and data, so rank shifts compared with 2025 are expected.
