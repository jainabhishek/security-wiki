---
title: "GTIG AI Threat Tracker: Adversaries Leverage AI for Vulnerability Exploitation, Augmented Operations, and Initial Access"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Google Threat Intelligence Group
date: 2026-05-11
source_url: https://cloud.google.com/blog/topics/threat-intelligence/ai-vulnerability-exploitation-initial-access
source_path: raw/google-gtig-ai-threat-tracker-adversaries-leverage-ai.md
source_id: S055
publisher: Google Threat Intelligence Group
evidence: vendor-claim
edition: GTIG report of 2026-05-11 (follows a February 2026 report)
status:
tags: [gtig, threat-intelligence, ai-misuse, zero-day, supply-chain, teampcp, promptspy]
---

# GTIG AI Threat Tracker (May 2026)

> Google's threat intelligence report on how attackers use AI for finding bugs, writing malware, and reaching victims, and how they attack AI software supply chains.

## Summary

GTIG reports its first case of a zero-day exploit it believes was written with AI help: a Python script that bypasses two-factor authentication in an open-source web administration tool, planned for a mass exploitation event. GTIG says it worked with the vendor and that the discovery may have stopped the attack. The report also covers PRC and DPRK actors using AI for vulnerability research, AI-written decoy code in malware, the Android backdoor PROMPTSPY that calls a Gemini model at run time, and attackers who hide their access to premium LLMs. It reports the March 2026 TeamPCP supply chain compromises that the actor claimed of GitHub repositories including Trivy, Checkmarx, LiteLLM, and BerriAI, and malicious OpenClaw skills. The findings are Google's own attributions and assessments. Nobody outside Google can check them from this report.

## Key points

- GTIG assesses with "high confidence" that an AI model helped find and weaponize a 2FA bypass zero-day. Its evidence is script style: many docstrings, a hallucinated CVSS score, and textbook structure. GTIG does not think Gemini was used.
- The flaw is a semantic logic flaw (hardcoded trust assumption), not memory corruption. GTIG says fuzzers and static analysis look for sinks and crashes, while frontier LLMs find high-level logic flaws better. It also says LLMs still struggle with complex enterprise authorization logic.
- APT45 sent thousands of repetitive prompts to analyze CVEs and validate proof-of-concept exploits.
- UNC2814 used expert-persona prompts for embedded device research (TP-Link firmware, OFTP implementations).
- Actors tried a GitHub "wooyun-legacy" skill with 85,000+ vulnerability cases to steer a model.
- A suspected PRC-nexus actor used the agentic frameworks Hexstrike and Strix against two organizations.
- PROMPTSPY sends the phone's UI tree to `gemini-2.5-flash-lite` and acts on the returned gestures. It can replay authentication gestures and block uninstall.
- Decoy-code malware: CANFAIL and LONGSTREAM. Dynamic modification: PROMPTFLUX. Evasion payload generation: HONESTCUE.
- TeamPCP (UNC6780), late March 2026: GTIG says the actor claimed supply chain compromises of GitHub repositories and Actions linked to Trivy, Checkmarx, LiteLLM, and BerriAI. Access came from compromised PyPI packages and malicious pull requests. The SANDCLOCK stealer took cloud secrets from build environments.
- GTIG says frontier models resist direct compromise, and attackers target orchestration layers: wrapper libraries, connectors, and skill files.
- Malicious OpenClaw skills were found in early February 2026. OpenClaw added VirusTotal Code Insight scans on its ClawHub marketplace.
- Attackers pool accounts with relay tools to get premium LLM access (examples named: Claude-Relay-Service, CLIProxyAPI).
- GTIG says IO actors have not reached "breakthrough capabilities" with AI in the content it has seen.

## Practical takeaways

- Treat agent skills, plugins, and MCP connectors as code you install. Read them, pin them, and allow only an approved list.
- Pin or lock dependencies and GitHub Actions. Rotate cloud keys and tokens that build environments hold, and use short-lived credentials (OIDC) so a stolen secret expires.
- Use your own AI review to look for logic flaws such as hardcoded trust, special-case bypasses in 2FA, and authorization shortcuts. Scanners built for sinks may not see them.
- Assume exploit writing is faster for attackers. Shorten your patch time for internet-facing admin tools, and put them behind a VPN or single sign-on.
- Monitor your AI API keys and set spend limits, because stolen AI gateway keys have resale value.
- Block install of unreviewed packages in build pipelines (see [[github-disrupting-supply-chain-attacks-npm-github-actions]]).

## Entities

[[google]], [[big-sleep]], [[codemender]], [[saif]], [[mitre-atlas]], [[github]]

## Concepts

[[ai-cyber-capability-and-misuse]], [[ai-vulnerability-discovery]], [[software-supply-chain-security]], [[prompt-injection]], [[mcp-security]], [[agent-configuration-attacks]], [[package-registry-security]], [[secrets-management]], [[incident-response]]

## Notable claims & data

- "First time" a zero-day exploit believed AI-developed: Google's statement. The attribution rests on code style, not on a log of model use.
- The report lists MITRE ATLAS and ATT&CK technique mappings in appendices (not captured here).
- A sister report, "GTIG AI Threat Tracker: Agentic Threat Activity Crosses a Significant Threshold", is listed under related articles but is not in this batch.

## Connections

- [[github-disrupting-supply-chain-attacks-npm-github-actions]] lists GitHub features that respond to attacks of the TeamPCP kind.
- [[project-zero-fuzzers-ai-comparing-fuzzilli-bigsleep-javascript-engines]] shows defender-side AI bug finding, with an LLM edge in logic-heavy bugs that matches GTIG's remark about logic flaws.
- [[microsoft-securing-future-july-2026-progress-report-microsoft]] and [[google-finding-fixing-reducing-maintainer-burden-automated-patches]] describe AI for defense in the same period.
