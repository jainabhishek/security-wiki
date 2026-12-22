---
title: "Introducing the Anthropic Cyber Mission"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Anthropic
date: 2026-10-08
source_url: https://www.anthropic.com/news/anthropic-cyber-mission
source_path: raw/anthropic-introducing-anthropic-cyber-mission.md
source_id: S239
publisher: Anthropic
evidence: vendor-claim
tags: [anthropic, critical-infrastructure, open-source, oss-scanner, disclosure, defenders]
---

# Introducing the Anthropic Cyber Mission

> Anthropic announces a long-term program for defenders. It covers critical infrastructure (the Critical Infrastructure Defense Program) and open-source software (OSS Scanner).

## Summary

Anthropic says Project Glasswing found many vulnerabilities but did not yet reduce cyber risk enough, because verifying, prioritizing, and fixing findings stays slow. The Cyber Mission responds with two efforts. The Critical Infrastructure Defense Program (CIDP) gives frontier Claude models, on-site engineers, and threat research to the providers that defend operational technology. OSS Scanner gives open-source projects free, periodic scans with model-generated reports that no human reviews. Anthropic reports it expects a true-positive rate above 90%. It also lists funding for open-source foundations and a forecast that AI will favor defense in about two years.

## Key points

- CIDP founding partners (11): Accenture, Booz Allen, CrowdStrike, Deloitte, Dragos, Hitachi, Insane Cyber, Nozomi Networks, Palo Alto Networks, PwC, Rockwell Automation.
- OT often cannot be taken offline to patch. Known flaws can stay open for years, and in rare cases decades.
- OSS Scanner reports include a proof of concept, an explanation, and a suggested fix where available. Anthropic warns that some reports have inaccuracies, such as a wrong severity.
- Anthropic says reports come "without human review" and expects a true-positive rate "above 90%". No measurement is shown.
- Anthropic merged Project Glasswing into an expanded Cyber Verification Program in the week of the post.
- June 2026: a $15M program for state, local, tribal, and territorial governments. More than half of US states have received models and support.
- Funding went to the Python Software Foundation, Alpha-Omega and OpenSSF, and the Apache Software Foundation. Anthropic also supports Akrites and Gold Eagle, which coordinate vulnerability reports. The Defender Advantage Fund (0xDAF), launched in August 2026, keeps OSS Scanner free.
- Anthropic's forecast: in two years AI will favor defense. In the near term it may not.
- In Glasswing, months often passed between finding a bug and fixing it.

## Practical takeaways

- If you maintain a critical open-source project with the capacity to triage, enroll in OSS Scanner. Plan to check each report, because reports are not human-reviewed and may carry wrong severity.
- If you maintain a project with little triage capacity, ask for human-verified disclosure under the Anthropic CVD policy instead.
- If you build products for OT or industrial networks, register interest in CIDP.
- Apply to the Cyber Verification Program for expanded model access for defensive work.
- Maintainers can apply to Claude for Open Source for free Claude Max subscriptions.
- Expect months between find and fix. Plan your own patch queue and a severity-review step for model-written reports.

## Entities

[[anthropic]], [[openssf]], [[claude-code]]

## Concepts

[[ai-vulnerability-discovery]], [[coordinated-vulnerability-disclosure]], [[vulnerability-management]], [[software-supply-chain-security]], [[ai-patching]], [[ai-cyber-capability-and-misuse]]

## Notable claims & data

- Anthropic reports the 90% true-positive expectation as a forecast, not a measurement.
- Anthropic says exploit cost has dropped (links to [[anthropic-expanding-project-glasswing]]), while fixing "still depends on people".
- The post names Akrites and Gold Eagle as coordination groups. [[anthropic-finding-fixing-18-year-old-vulnerability-server]] describes Akrites as set up in 2026 by the Linux Foundation, OpenSSF, and partners.

## Connections

- Announces the service documented in [[anthropic-oss-scanner]] and [[anthropic-opt-vulnerability-finding-service-open-source-software]].
- Builds on [[anthropic-project-glasswing-initial-update]] and [[anthropic-expanding-project-glasswing]].
- Links to the related post [[anthropic-llms-making-formal-software-verification-feasible-much]] (Oct 22, 2026).
- Parallel OpenAI program: [[openai-patch-planet-daybreak-initiative-support-open-source]] and [[openai-expanding-daybreak-as-cyber-defense-window-narrows]].
