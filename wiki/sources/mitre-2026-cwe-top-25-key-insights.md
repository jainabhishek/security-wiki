---
title: 2026 CWE Top 25 Key Insights (MITRE)
type: source
created: 2026-12-16
updated: 2026-12-22
author: MITRE CWE Program
date: 2026-12
source_url: https://cwe.mitre.org/top25/archive/2026/2026_key_insights.html
source_path: raw/mitre-2026-cwe-top-25-key-insights.md
source_id: S014
publisher: MITRE (CWE Program)
evidence: standard
edition: 2026 CWE Top 25 (CVE Records published 2025-10-01 to 2026-09-30; EPSS snapshot 2026-12-01)
tags: [cwe, weaknesses, kev, epss, ranking]
---

# 2026 CWE Top 25 Key Insights (MITRE)

> MITRE's analysis of the 2026 CWE Top 25 Most Dangerous Software Weaknesses: how it was scored, what moved, and how reliable the CVE-to-CWE mappings are.

## Summary

The 2026 list uses 81,550 CVE Records, more than twice the 39,080 of 2025. The scoring now adds exploitation evidence to frequency and severity. The CISA KEV count and the average EPSS score get equal weight with each other. As a result, weaknesses that appear often but are rarely exploited fell, and weaknesses with many known-exploited CVEs rose.

Cross-site scripting (CWE-79) stays first. OS command injection (CWE-78) rises to second, 0.05 points behind. Missing authentication (CWE-306) rises 17 places to fourth. Authentication and access-control weaknesses fill much of the middle of the list. Cross-site request forgery (CWE-352) falls from third to 44th.

## Key points

- Top five: CWE-79, CWE-78, CWE-89, CWE-306, CWE-284 (scores 44.24, 44.19, 39.93, 39.09, 38.28).
- New entries: CWE-287 (#14), CWE-288 (#17), CWE-269 (#18), CWE-693 (#23), CWE-98 (#25).
- Dropped out: CWE-352 (#44), CWE-120 (#27), CWE-476 (#43), CWE-639 (#26), CWE-770 (#38).
- Memory-safety entries remain: CWE-416 (#9), CWE-787 (#12), CWE-122 (#16), CWE-121 (#19), CWE-125 (#20). CWE-787 fell from #5 and CWE-125 from #8.
- CWE-78 has the highest KEV count in the list (16). CWE-94 follows with 14, and CWE-306 with 13.
- Mapping quality fell. "Discouraged" CWEs made 19.36% of Top 25 mappings, up from 5.42% in 2025. MITRE ties this to keyword matching, high-level classes, and automated mapping.
- MITRE warns that year-to-year frequency changes are probably not informative because the dataset doubled.

## Practical takeaways

- Use the list to choose training and review topics. Injection (CWE-79, 78, 89, 94, 77), authentication and authorization (CWE-306, 287, 288, 862, 863, 284, 269), path and file handling (CWE-22, 434, 98), and deserialization (CWE-502) are the top application-level themes.
- Add authorization tests for every route that changes data: missing-authentication and missing-authorization bugs rank 4th, 10th, 14th, and 22nd.
- Rank your own static-analysis rules and review checklists against this list, and check that rules exist for CWE-78, 89, 94, 22, 502, and 918.
- Do not drop CSRF controls because CSRF fell to #44. MITRE says it is unclear whether CSRF is rarely exploited or hard to see in the wild.
- When you record a weakness in your own tracker, use a Base or Variant CWE, not a Pillar like CWE-284 or CWE-693. MITRE says Pillars are rarely useful for root-cause mapping.
- Treat the ranks as one year's data from one formula, not as a fixed order of risk.

## Entities

[[mitre]], [[cwe-top-25]], [[cisa]]

## Concepts

[[secure-coding]], [[vulnerability-management]], [[static-analysis]], [[memory-safety]]

## Notable claims & data

- 81,550 CVE Records analyzed, against 39,080 in 2025. 23 CWEs had over 1,000 mappings, against 6 in 2025.
- Top 25 held 51,426 mappings in total. 54.53% were "Allowed", 26.11% "Allowed-with-Review", 19.36% "Discouraged".
- CWE-352 had 1,272 mappings, KEV count 1, average EPSS 0.2%.
- The KEV count and the average EPSS score get equal weight with each other. The capture gives no weight for either one against frequency or severity. EPSS data is from 2026-12-01.

## Connections

- [[mitre-2026-cwe-top-25-most-dangerous-software]] is the main 2026 list page. This page adds the scoring method, rank changes, and mapping-quality analysis for the same edition.
