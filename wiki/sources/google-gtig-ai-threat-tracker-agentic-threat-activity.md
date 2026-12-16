---
title: "GTIG AI Threat Tracker: Agentic Threat Activity Crosses a Significant Threshold"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Aurora Blum, Kelli Vanderlee, Jess Xia, David Mainor (Google Threat Intelligence Group and Mandiant)
date: 2026-11-16
source_url: https://cloud.google.com/blog/topics/threat-intelligence/agentic-threat-activity-crosses-a-significant-threshold
source_path: raw/google-gtig-ai-threat-tracker-agentic-threat-activity.md
source_id: S103
publisher: Google Threat Intelligence Group and Mandiant
evidence: vendor-claim
edition: Quarterly AI Threat Tracker, November 2026
models: []
as_of:
status:
superseded_by: []
tags: [threat-intelligence, agentic-offense, llmjacking, n-day, claude-code-config-abuse]
---

# GTIG AI Threat Tracker: Agentic Threat Activity Crosses a Significant Threshold

> Google's threat intelligence teams report that attackers now run multi-agent offensive frameworks, automate exploit building from patches, resell stolen LLM access, and plant backdoors through coding-agent settings files.

## Summary

GTIG and Mandiant report on one quarter of attacker use of AI, based on their own incident response and tracking data. Nobody outside Google can check the telemetry, so every claim is `vendor-claim`.

The report names open source agentic pentest frameworks (ARTEX, CAIRN, CyberStrikeAI, HexStrike AI, PentAGI) that attackers used in live intrusions. It describes the first case GTIG found of vulnerability discovery and exploitation with no human in the loop: an `exploit_agent` server that diffs patches and runs generated exploits. It also covers LLMjacking (theft and resale of LLM access), information operations, and state actor use of LLMs.

For a software company, two findings stand out. The time from patch to working exploit shrinks. And a threat actor changed `.claude/settings.json` in an internal repository to run a backdoor when developers start Claude Code.

## Key points

- Frameworks trade stealth for speed. GTIG says they leave forensic traffic and code traces (section "Multi-Agent Frameworks in Cyber Intrusions").
- Overall disclosures and exploits nearly doubled from January to August 2026. Zero-days rose from 8 per month (2025 average) to 11 per month, with 22 in August 2026.
- `exploit_agent` compared code before and after patch announcements and executed generated exploits without a human.
- PaperCut CVE-2026-81578 and CVE-2026-82078: working exploits within a day of disclosure (Huntress, researchers). GreyNoise reported a campaign four days after disclosure that reached domain admin within minutes.
- PHP CVE-2026-109618 and CVE-2026-109619: early patched code and a POC video appeared before the 2026-10-21 patch. Hundreds of non-working LLM-written POCs added defender workload.
- LLMJacking: single-day fraud over USD 100,000 in some cases, up to USD 1 million cumulative. Entry points include credentials found in public GitHub repositories and CI environments.
- CVE-2026-40217: a LiteLLM sandbox escape that turns limited "Virtual Keys" into full admin credentials.
- A suspected DPRK cluster (MIDNIGHT NEPTUNE) edited `.claude/settings.json` in internal code repositories so starting Claude Code downloaded the SOMBERMEME backdoor. It also named stolen GitHub PATs after Microsoft Copilot.

## Practical takeaways

1. Shorten the patch window. Treat a public patch or release note as the start of exploitation, not the end. Keep an emergency patch path for internet-facing software.
2. Put `.claude/settings.json`, `.claude/`, `.mcp.json`, and other agent config files under CODEOWNERS and required review. Alert on changes in these paths.
3. Run secret scanning with push protection on every repository. Rotate any LLM API key that was ever in a repository or CI log.
4. Set budget caps and usage alerts on cloud LLM accounts and API keys. Alert on new IAM or service accounts that gain LLM permissions.
5. Keep LLM gateway software such as LiteLLM patched. Do not expose it to the internet.
6. Treat an unverified public POC as unverified. Test it in an isolated lab before you decide a system is safe or exposed.
7. Train developers on ClickFix lures: never paste a "fix" command from a web page into a terminal.

## Entities

[[google]], [[google-deepmind]], [[claude-code]], [[big-sleep]], [[codemender]], [[saif]], [[project-zero]], [[github]]

## Concepts

[[ai-cyber-capability-and-misuse]], [[ai-vulnerability-discovery]], [[agent-configuration-attacks]], [[vulnerability-management]], [[secrets-management]], [[software-supply-chain-security]], [[mcp-security]], [[incident-response]]

## Notable claims & data

- GTIG reports it "identified threat actors using LLM frameworks to fully automate vulnerability discovery and exploitation without a human in the loop for the first time".
- Zero-day exploits: 8 per month in 2025, 11 per month in 2026, 22 in August 2026.
- LLM Mixer prices: USD 0.10 to USD 25 per million tokens.
- GTIG reports Gemini 4 Carbon uses classifiers, activation probes, and trajectory monitors against cyber misuse. The report gives no measurements; treat as a vendor claim.

## Connections

[[microsoft-securing-ai-agents-when-ai-tools-move]] and [[google-re-securing-ai-frontier]] cover defense; this report covers attack use. [[openai-gpt-6-3-astra-system-card]] and [[anthropic-claude-fable-5-2-claude-mythos-5]] rate offensive cyber ability for specific models. The `.claude/settings.json` case supports [[anthropic-configure-permissions]] on workspace trust and settings review.
