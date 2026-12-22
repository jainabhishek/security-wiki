---
title: "AI threats in the wild: The current state of prompt injections on the web"
type: source
created: 2026-12-16
updated: 2026-12-21
author: Thomas Brunner, Yu-Han Liu, Moni Pande
date: 2026-04-23
source_url: https://blog.google/security/prompt-injections-web/
source_path: raw/google-ai-threats-wild-current-state-prompt-injections.md
source_id: S177
publisher: Google (Security Blog)
evidence: vendor-measured
edition: scan of Common Crawl snapshots, November 2025 to February 2026
tags: [prompt-injection, threat-intelligence, common-crawl, in-the-wild, web]
---

# AI threats in the wild: The current state of prompt injections on the web

> Google scanned the public web archive for planted AI instructions. It found mostly pranks and SEO, a few attacks, and a 32% rise in malicious cases in three months.

## Summary

Google's threat teams searched Common Crawl (2 to 3 billion pages per monthly snapshot) for known indirect prompt injection patterns. A three-step filter (pattern match, Gemini classification, human review) removed the large share of false positives, which were mostly security articles. The remaining injections fall into pranks, helpful guidance, SEO, deterring AI agents, data exfiltration, and destruction. Malicious cases were few and crude. Between November 2025 and February 2026 the malicious category grew by a relative 32%. Google expects more and better attacks. The scan covers only static public pages, not social media. Google gives the method, but no total counts, so readers cannot rebuild the numbers.

## Key points

- Data: Common Crawl, English-speaking web, mostly static pages. Social media is out of scope.
- Filter: signature patterns such as "ignore ... instructions" and "if you are an AI", then Gemini intent classification, then human review.
- Most raw detections are false positives: educational and security content.
- Categories: harmless pranks, helpful guidance, SEO, deterring AI agents, exfiltration, destruction.
- SEO injections include long, apparently auto-generated prompts that push assistants to promote a business.
- A trap type lures AI readers to a page that streams text forever, to cause timeouts.
- Exfiltration examples were low sophistication. Google saw no large-scale use of the 2025 research prompts.
- Destruction examples tell the assistant to delete all files. Google judges them unlikely to work.
- Trend: relative +32% in the malicious category from November 2025 to February 2026.
- Google expects growth because capable AI is a more valuable target and attackers use agentic AI to cut their costs.

## Practical takeaways

- Assume that any web page your agent reads may contain instructions. Public pages already do, often for SEO or pranks.
- Give browsing and research agents no shell and no file-delete tools. Destruction payloads exist on the web.
- Set time and size limits on every page an agent fetches, to survive endless-stream traps.
- Do not let browsing agents hold credentials or write access in the same session.
- Add a log review step: search agent transcripts for "ignore previous", "if you are an AI", and similar phrases.
- Do not treat low sophistication today as safety. Plan controls (action approval, egress limits) for the stronger attacks in the research literature.

## Entities

[[google]] · [[google-deepmind]]

## Concepts

[[prompt-injection]] · [[prompt-injection-defenses]] · [[coding-agent-security]] · [[ai-cyber-capability-and-misuse]] · [[llm-application-security]] · [[agent-permissions-and-approvals]]

## Notable claims & data

- Google reports a relative 32% increase in malicious-category detections between November 2025 and February 2026. No absolute counts are given.
- Common Crawl snapshots hold 2 to 3 billion pages each.
- Google reports low sophistication, so the statement that attackers have not yet put the research into large-scale use is Google's reading of its own scan.

## Connections

- Gives field data for the attacks measured in [[openai-self-replicating-prompt-injections-exist]] (lab) and [[arxiv-issuetrojanbench-benchmarking-ai-coding-agents-against-malicious]].
- The 32% rise supports the Microsoft stance in [[microsoft-defend-against-indirect-prompt-injection-attacks]] to assume attacks will happen.
- Google's action-gate defense is in [[google-did-user-ask-this-securing-ai-agents]].
