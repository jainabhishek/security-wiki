---
title: "Expanding Transparency: Google & Alphabet VRP Disclosure Policy Update"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Sam Erb, Ashima Sharma (Google)
date: 2026-11-19
source_url: https://blog.google/security/expanding-transparency-google-alphabet-vrp-disclosure-policy-update/
source_path: raw/google-expanding-transparency-google-alphabet-vrp-disclosure-policy.md
source_id: S390
publisher: Google (Security Blog)
evidence: docs
edition: Policy effective for reports submitted on or after 2026-12-01
tags: [vulnerability-disclosure, bug-bounty, vrp, ai-reports, policy, google]
---

# Expanding Transparency: Google & Alphabet VRP Disclosure Policy Update

> Google will publish rewarded VRP reports of USD 10,000 or more automatically, for reports submitted from 2026-12-01, and says AI-written reports now flood its program.

## Summary

Google reports that duplicate vulnerability reports are 15 times the 2023 level and that average report length tripled, because AI agents find bugs and write reports. In response, the Google & Alphabet Vulnerability Reward Program (VRP) will publish qualifying reports automatically. The Chrome and ChromeOS VRPs already publish all reported vulnerabilities after a delay. The post states the policy rules and says more AI-related changes will follow.

## Key points

- Trigger for automatic disclosure: submitted on or after 2026-12-01; rewarded USD 10,000 or more; at least 30 days since the fix; at least 7 days since the reward and notice; not part of a special event or grant with unreleased products.
- Researchers may choose anonymous disclosure and may edit their report before release.
- Google reports 15 times more duplicate reports than in 2023 and 3 times longer report text.
- Disclosed reports will appear starting early 2027 at bughunters.google.com/report/reports.
- Google keeps its coordinated-disclosure stance: prompt response and fix, reasonable advance notice from the reporter.

## Practical takeaways

- If you run a bug bounty or accept security reports, plan for report volume growth and duplicates. Add a duplicate check and a triage step that does not need a human read of every report.
- Publish your disclosure rules, including how long after a fix you release the report, and let reporters opt out of attribution.
- If you report bugs to others, expect public release of your report after the fix on programs that adopt this rule. Remove cookies and identifiers first.

## Entities

[[google]], [[project-zero]]

## Concepts

[[coordinated-vulnerability-disclosure]], [[vulnerability-management]], [[ai-vulnerability-discovery]]

## Notable claims & data

- The 15 times and 3 times figures are Google's own and come with no method in the post.
- Edition: rules for reports submitted from 2026-12-01. Reports before that date follow the older policy.

## Connections

- Related disclosure policies: [[anthropic-updating-coordinated-vulnerability-disclosure-policy-timelin]], [[project-zero-policy-disclosure-2026-edition]].
- Reports flood from AI tools: [[microsoft-note-this-month-s-patch-tuesday]] (Microsoft reports a similar rise).
- Reward rules for AI findings: Google AI vulnerability reward program rules (no page in this wiki).
