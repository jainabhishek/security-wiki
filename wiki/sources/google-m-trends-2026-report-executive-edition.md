---
title: "M-Trends 2026 Report: Executive Edition"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Mandiant (Google Cloud)
date: 2026
source_url: https://cloud.google.com/security/resources/m-trends-executive-edition
source_path: raw/google-m-trends-2026-report-executive-edition.md
source_id: S395
publisher: Mandiant (Google Cloud)
evidence: vendor-measured
edition: M-Trends 2026 (data from 2025 investigations)
tags: [threat-report, incident-response, dwell-time, initial-access, ransomware, edge-devices, saas-supply-chain]
---

# M-Trends 2026 Report: Executive Edition

> Mandiant's yearly statistics from its own 2025 incident investigations: exploits stay the top entry route, dwell time rose to 14 days, and hand-off to a second attacker group takes 22 seconds.

## Summary

Mandiant reports from investigations done in 2025 (over 500,000 hours). Exploits were the top initial infection vector for the sixth year (32 percent). Voice phishing rose to second (11 percent). Median dwell time rose to 14 days. Attackers target identity services, virtualization, backups, edge devices, and third-party SaaS tokens. Mandiant says AI use by attackers is growing but 2025 breaches did not result directly from AI. The sample is Mandiant's own clients, so it is a measurement of that sample, with the method only partly shown in the executive edition.

## Key points

- Exploits 32 percent of initial vectors; voice phishing 11 percent; email phishing 6 percent (14 percent in 2024).
- Financially motivated clusters 41 percent (55 percent in 2024); espionage 16 percent (8 percent).
- Internal detection 52 percent (43 percent in 2024). Median dwell time 14 days (11 days); espionage and North Korean IT worker cases 122 days.
- Median hand-off from initial access to a secondary group: 22 seconds in 2025, over 8 hours in 2022.
- BRICKSTORM backdoor cases averaged 393 days of dwell time, longer than 90-day log retention.
- QUIETVAULT stealer uses local AI command-line tools to find GitHub and NPM tokens.
- Third-party SaaS compromise: stolen long-lived OAuth tokens and session cookies bypass MFA, and hardcoded keys and personal access tokens open downstream customers.

## Practical takeaways

- Patch internet-facing systems fast, and include edge appliances in vulnerability scans with a named owner.
- Keep logs for at least one year for network devices and administrative systems. Forward logs off the host at once and alert when a log source stops.
- Put hypervisors, backup systems, and identity systems in a separate tier with their own identity provider, phishing-resistant MFA, and immutable backups. Test restores.
- Rotate secrets automatically. Give tokens and sessions short lives. Disable end-user consent to unverified OAuth apps. Review SaaS integrations and vendor access.
- Protect developer machines: AI command-line tools on a laptop can be turned against its owner to find tokens. Monitor those tools like other privileged software.
- Train staff and the help desk on voice phishing and MFA reset requests.
- Page on low-impact alerts such as malvertising and fake updates. Hand-off can take seconds.

## Entities

[[google]], [[mitre]]

## Concepts

[[incident-response]], [[secrets-management]], [[software-supply-chain-security]], [[ai-cyber-capability-and-misuse]], [[vulnerability-management]], [[saif]], [[repository-access-control]], [[agent-monitoring-and-audit-logging]]

## Notable claims & data

- The statistics describe Mandiant's own engagements in 2025. They may not match the whole industry.
- Page date: 2026, month not shown. The wiki treats the data period (2025) as the scope.
- The executive edition omits method detail. The full report and PDF were not read.

## Connections

- Related threat views: [[anthropic-detecting-countering-misuse-ai-september-2026]], [[google-gtig-ai-threat-tracker-agentic-threat-activity]].
- Patch pace: [[microsoft-note-this-month-s-patch-tuesday]], [[project-zero-fix-bug-fix]].
