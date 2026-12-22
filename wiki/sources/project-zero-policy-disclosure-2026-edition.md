---
title: "Policy and Disclosure: 2026 Edition"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Natalie Silvanovich
date: 2026-11-13
source_url: https://projectzero.google/2026/11/disclosure-policy.html
source_path: raw/project-zero-policy-disclosure-2026-edition.md
source_id: S389
publisher: Google Project Zero
evidence: docs
edition: 2026 Edition ("Full X"): Full 90 from 2026-11-13, Full 60 from 2027-02-02, Full 30 from 2028-01-03
status:
superseded_by: []
tags: [project-zero, disclosure-policy, full-90, full-60, full-30, patch-gap]
---

# Policy and Disclosure: 2026 Edition

> Project Zero replaces "90 + 30" with "Full X": disclose X days after the report, with X falling from 90 to 60 to 30 by 2028.

## Summary

Since 2021, Project Zero gave vendors 90 days to fix plus 30 days of "soak time" for patch rollout. Project Zero says AI-assisted discovery and exploitation make that timeline insufficient. LLMs speed up finding and exploiting bugs, raise the chance of rediscovery, and cut the time to turn a patch into an exploit. Zero patch-to-exploit time is "a reasonable, though imperfect" model, so soak time has no meaning. The new policy, "Full X", discloses a bug X days after the report. X is 90 now, 60 from 2027-02-02, and 30 from 2028-01-03. Project Zero removes most special cases and says it will track whether bugs are fixed without using that as a decision point.

## Key points

- **Old policy.** "90 + 30" (since 2021).
- **New schedule.** Full 90 (from 2026-11-13); Full 60 (2027-02-02); Full 30 (2028-01-03).
- **Removed.** Grace period and variant policy, and most other special cases.
- **Remaining exceptions.** Bugs exploited in the wild (handled under Google's application security disclosure policy); bugs already public; vendor request to publish.
- **Why gradual.** Vendors asked for time to improve processes. They also feared priority distortion toward reported bugs and that an unreachable deadline would make them stop trying.
- **Severity.** Not used for disclosure decisions: severity changes impact, not the chance that attackers find a bug. Vendors may still prioritize by severity.
- **Volume.** Project Zero now finds "several vulnerabilities a week" in targets that once gave a few a year.
- **Report quality.** The policy assumes reproducible, readable, reachable reports with shown impact.
- **Hardware.** No default exception; Spectre and Meltdown were rare exceptions.
- **Patch gap.** Vendors should shorten rollout or protect users by other means while remediation runs.

## Practical takeaways

- If Project Zero reports a bug in your product, plan for public details 90 days after the report today, and 60 days after 2027-02-02. Build your process for 30 days by 2028-01-03.
- Do not count on a grace period or a "fix check" to extend the deadline. Both are gone.
- Cut the patch gap: staged rollouts that finish in days, automatic updates, and temporary mitigations (feature flags, disabling a code path) that you can ship before the patch.
- Automate intake: the policy is built so that both sides can automate it. Track report date and deadline per bug in your tracker.
- For your own disclosure policy, set the clock from the report date and drop soak time.

## Entities

[[project-zero]], [[google]].

## Concepts

[[coordinated-vulnerability-disclosure]], [[vulnerability-management]], [[ai-vulnerability-discovery]], [[ai-cyber-capability-and-misuse]].

## Notable claims & data

- Time-scoped policy. It supersedes "90 + 30" for reports from 2026-11-13. The two later steps are announced dates, not yet in force on 2026-12-16.
- The claim "zero patch-to-exploitation time" is a model, per the author, not a measurement.
- Project Zero gives no vulnerability counts or dates for its "several a week" statement.

## Connections

- Anthropic's policy moves the same way but uses 30 or 45 days from 2027-01-01 and keeps a 30-day wait after the patch: [[anthropic-updating-coordinated-vulnerability-disclosure-policy-timelin]].
- Vendor coordination in practice: [[openai-scaling-coordinated-response-critical-vulnerabilities]].
- Earlier Project Zero material in the manifest: [[project-zero-fix-bug-fix]]. Google's own disclosure policy: [[google-expanding-transparency-google-alphabet-vrp-disclosure-policy]].
