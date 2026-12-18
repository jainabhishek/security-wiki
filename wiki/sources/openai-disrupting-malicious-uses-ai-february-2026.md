---
title: "Disrupting malicious uses of AI: February 2026 (OpenAI)"
type: source
created: 2026-12-16
updated: 2026-12-16
author: OpenAI
date: 2026-02-25
source_url: https://openai.com/index/disrupting-malicious-ai-uses/
source_path: raw/openai-disrupting-malicious-uses-ai-february-2026.md
source_id: S404
publisher: OpenAI
evidence: advisory
edition: February 2026 report (37-page PDF)
tags: [openai, threat-report, scams, influence-operations, china, russia, cambodia]
---

# Disrupting malicious uses of AI: February 2026 (OpenAI)

> OpenAI's February 2026 threat report: seven case studies and a romance-scam overview, covering scams, virtual targeting, and covert influence operations, with no malware or intrusion case.

## Summary

The report covers account bans in three groups: scams (romance, task, fake recovery services), virtual targeting (Silver Lining Playbook), and covert influence operations (Chinese "cyber special operations", Russian content farms). OpenAI says actors mix AI with older tools and with more than one model. It finds that AI-written content did not decide success: posts from popular accounts and targeted ads drove reach. OpenAI could not verify scam revenue claims, which come from the scammers' own inputs. This is a vendor report of the vendor's own platform data.

## Key points

- Scam flow "ping, zing, sting": cold contact, create emotion, extract money. Distribution method matters more than AI use (OpenAI's assessment).
- "Date Bait" scam: likely defrauded hundreds of victims a month (OpenAI's estimate from the scammers' inputs); one API customer and several ChatGPT accounts banned.
- "False Witness": fake law firms and US authority impersonation, with forged bar records.
- China "cyber special operations": a model refused a plan to attack Japan's prime minister; the user's reports named at least hundreds of staff and thousands of fake accounts, and locally deployed DeepSeek and Qwen models.
- "Fish Food" (Rybar, 1.4 million Telegram subscribers) rated at the top of IO Breakout Scale Category 3.
- Engagement varied widely between AI-made posts in the same batch.
- No case involves code, malware, or intrusion.

## Practical takeaways

- For a software company, the main use is awareness. The same social-engineering patterns (fake recruiters, fake law firms, impersonation of authorities) target your staff and maintainers.
- Train staff to verify unsolicited "recruiter" and "legal" contacts out of band. The "Silver Lining Playbook" case shows personalized outreach built from public profiles.
- For code security, use [[openai-disrupting-malicious-uses-ai-october-2025]], which has the cyber cases.

## Entities

[[openai]].

## Concepts

[[ai-cyber-capability-and-misuse]], [[ai-red-teaming]], [[incident-response]].

## Notable claims & data

- The landing page and the PDF were both read. The landing page repeats the executive summary.
- OpenAI says its model refused the request to plan the operation against Japan's prime minister. That is OpenAI's own statement about its own model.
- OpenAI says the content did not decide engagement. This is its assessment from a small number of cases.

## Connections

Follows [[openai-disrupting-malicious-uses-ai-october-2025]] in the series. Indexed by [[openai-disrupting-malicious-uses-ai]]. Parallel reports: [[anthropic-detecting-countering-misuse-ai-september-2026]], [[google-gtig-ai-threat-tracker-adversaries-leverage-ai]].
