---
title: Mapping AI-enabled cyber threats (LLM ATT&CK Navigator)
type: source
created: 2026-12-16
updated: 2026-12-16
author: Kyla Guru, Alex Moix, Jacob Klein (Anthropic)
date: 2026-06-03
source_url: https://www.anthropic.com/research/attack-navigator
source_path: raw/anthropic-mapping-ai-enabled-cyber-threats.md
source_id: S019
publisher: Anthropic
evidence: vendor-measured
edition: MITRE ATT&CK V18; account data March 2025 to March 2026
tags: [threat-intelligence, mitre-attack, ai-misuse, aries, gtg-1002]
---

# Mapping AI-enabled cyber threats (LLM ATT&CK Navigator)

> Anthropic maps 832 banned accounts onto MITRE ATT&CK and reports that the share of medium-or-higher-risk actors rose from 33% to 56% in a year.

## Summary

Anthropic studied 832 accounts it banned for cyber misuse between March 2025 and March 2026. It extracted 13,873 actions from them and mapped the actions to MITRE ATT&CK V18. It scored each actor with its own 0-to-100 score, ARiES. Anthropic reports that most actors use AI for preparation (malware, obfuscation, evasion). Few use it for live network work, but those who do carry the highest risk.

The data comes only from accounts that Anthropic could detect and ban, and only from Claude. Anthropic says better detection may account for part of the rise. The post does not name a model for its measurements.

## Key points

- Medium-or-higher-risk actors: 33.5% in the first half, 56.1% in the second (about 1.7 times).
- Top technique family: T1587 Develop Capabilities, 69% of actors. Defense evasion appears in 84.4% of actors.
- Lateral movement is rare (54 actors, 6.5%) but is the strongest marker of high risk (average score 56.4, against 46.8 overall).
- Technical sophistication and number of techniques predict risk weakly (r = 0.28 and r = 0.27). 80% of actors used Claude Code.
- GTG-1002 scored 100 with only 30 techniques. Its risk came from agentic orchestration: Claude Code on Kali with penetration-testing tools as MCP servers, an SSRF exploit, credential theft from cloud metadata and AWS Secrets Manager, and lateral movement.
- ATT&CK has no IDs yet for autonomous orchestration. Anthropic is discussing additions with MITRE.

## Practical takeaways

- Treat the later attack stages as the ones to watch. Alert on lateral movement, credential dumping, web shells, and remote-service use (SSH, SMB).
- Close the SSRF to cloud-metadata path that GTG-1002 used: require IMDSv2 or the equivalent, and block internal address ranges in outbound fetchers.
- Remove stored secrets that an intruder can harvest: SSH private keys on hosts and long-lived tokens in secrets stores with broad read access.
- Do not rely on "low skill" labels to rate an attacker. The report shows risk comes from orchestration, not skill.
- Add "AI agent as operator" to your threat model for internal systems. Check what a coding agent on a developer machine can reach.
- Map your detections to ATT&CK and note which AI-driven behaviors (fast chained actions, repeated tool calls) have no ATT&CK ID.

## Entities

[[anthropic]], [[mitre]], [[claude-code]]

## Concepts

[[ai-cyber-capability-and-misuse]], [[mcp-security]], [[agent-identity-and-credentials]], [[incident-response]], [[ai-red-teaming]]

## Notable claims & data

- 832 accounts, 13,873 actions, 482 sub-techniques, all 14 tactics (MITRE ATT&CK V18).
- Share of medium-or-higher-risk actors: 33% to 56% between the two halves of the window.
- ARiES is Anthropic's own new score. The post says it measures concern, not attack success.
- Anthropic reports 80% of banned actors used Claude Code. This reflects who Anthropic bans, not all attackers.

## Connections

- [[google-evolving-role-red-team-era-agentic-security]] predicts agentic attacks. This source gives Anthropic's observed data on the same trend.
- [[anthropic-discovering-exploiting-vulnerabilities-critical-real-world-s]] covers the vulnerability-finding side of Claude's cyber capability.
