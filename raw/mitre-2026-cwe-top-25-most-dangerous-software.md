# 2026 CWE Top 25 Most Dangerous Software Weaknesses — MITRE (raw capture)

> Source: https://cwe.mitre.org/top25/archive/2026/2026_cwe_top25.html
> Publisher: MITRE (CWE program, sponsored by DHS CISA) · Date: 2026-12 (page shows "Page Last Updated: December 15, 2026")
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200, condensed). The page text holds the table and the "rank last year" list. The "Key Insights" and "Methodology" tabs did not appear in the fetched text, so this capture does not describe the scoring method.

## What the page holds

A ranked table of 25 weakness types (CWE IDs). Columns: Rank, ID, Name, Score, Count, CVEs in KEV, Avg CVSS, Avg EPSS. A second list gives each weakness's rank in the 2025 list.

## 2026 CWE Top 25 (rank, ID, name, score, count, CVEs in KEV, avg CVSS, avg EPSS, rank last year)

1. CWE-79 Improper Neutralization of Input During Web Page Generation (XSS) — 44.24, 7945, 3 KEV, 6.11, 0.32%, last year 1
2. CWE-78 OS Command Injection — 44.19, 2034, 16 KEV, 8.17, 2.56%, last year 9 (up 7)
3. CWE-89 SQL Injection — 39.93, 3901, 7 KEV, 7.43, 0.62%, last year 2 (down 1)
4. CWE-306 Missing Authentication for Critical Functionality — 39.09, 1603, 13 KEV, 8.17, 1.38%, last year 21 (up 17)
5. CWE-284 Improper Access Control — 38.28, 3587, 7 KEV, 7.19, 0.52%, last year 19 (up 14)
6. CWE-94 Improper Control of Generation of Code — 37.99, 1857, 14 KEV, 6.83, 1.4%, last year 10 (up 4)
7. CWE-22 Path Traversal — 37.73, 2630, 10 KEV, 7.03, 1.06%, last year 6 (down 1)
8. CWE-502 Deserialization of Untrusted Data — 36.47, 1219, 11 KEV, 8.35, 1.85%, last year 15 (up 7)
9. CWE-416 Use After Free — 34.84, 2733, 5 KEV, 7.83, 0.44%, last year 7 (down 2)
10. CWE-862 Missing Authorization — 33.73, 4530, 2 KEV, 6.09, 0.34%, last year 4 (down 6)
11. CWE-20 Improper Input Validation — 33.32, 1924, 8 KEV, 6.99, 0.75%, last year 18 (up 7)
12. CWE-787 Out-of-bounds Write — 33.02, 1563, 8 KEV, 7.57, 0.42%, last year 5 (down 7)
13. CWE-918 Server-Side Request Forgery — 32.91, 1921, 8 KEV, 6.79, 0.74%, last year 22 (up 9)
14. CWE-287 Improper Authentication — 32.80, 803, 10 KEV, 7.77, 1.53%, last year 31 (up 17)
15. CWE-434 Unrestricted Upload of File with Dangerous Type — 30.38, 910, 6 KEV, 7.86, 1.77%, last year 12 (down 3)
16. CWE-122 Heap-based Buffer Overflow — 29.82, 1509, 4 KEV, 7.65, 0.64%, last year 16
17. CWE-288 Authentication Bypass Using an Alternate Path or Channel — 29.22, 299, 7 KEV, 7.83, 2.35%, last year 33 (up 16)
18. CWE-269 Improper Privilege Management — 29.15, 1200, 4 KEV, 7.91, 0.4%, last year 29 (up 11)
19. CWE-121 Stack-based Buffer Overflow — 28.22, 1337, 2 KEV, 7.97, 0.74%, last year 14 (down 5)
20. CWE-125 Out-of-bounds Read — 28.20, 2119, 2 KEV, 6.66, 0.41%, last year 8 (down 12)
21. CWE-200 Exposure of Sensitive Information to an Unauthorized Actor — 27.51, 1944, 3 KEV, 6.04, 0.53%, last year 20 (down 1)
22. CWE-863 Incorrect Authorization — 26.99, 1796, 2 KEV, 6.47, 0.43%, last year 17 (down 5)
23. CWE-693 Protection Mechanism Failure — 26.70, 500, 5 KEV, 7.17, 0.8%, last year 88 (up 65)
24. CWE-77 Command Injection (generic) — 26.69, 752, 2 KEV, 7.39, 3.07%, last year 23 (down 1)
25. CWE-98 Improper Control of Filename for Include/Require in PHP — 26.61, 810, 2 KEV, 7.97, 0.7%, last year 28 (up 3)

## Observations drawn from the table (capture author, not MITRE text)

- CWE-78 has the most KEV entries (16), then CWE-94 (14) and CWE-306 (13).
- The authentication and access-control weaknesses CWE-306, CWE-287, CWE-288, CWE-284, CWE-269 all climbed 11 to 17 places.
- The biggest jump is CWE-693 (88 to 23).
- The memory-safety weaknesses CWE-416, CWE-787, CWE-122, CWE-121, CWE-125 (five entries) all stay in the list. CWE-787 fell from 5 to 12 and CWE-125 from 8 to 20.

## Page footer

Page last updated December 15, 2026. CWE is sponsored by DHS CISA and run by MITRE; copyright 2006-2026 The MITRE Corporation.
