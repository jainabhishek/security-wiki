---
title: Project Glasswing (Anthropic)
type: entity
subtype: other
created: 2026-12-16
updated: 2026-12-22
tags: [glasswing, anthropic, mythos, vulnerability-discovery, disclosure]
models: ["Claude Mythos Preview"]
as_of: 2026-12-16
---

# Project Glasswing (Anthropic)

> Anthropic's program that gives selected organizations Claude Mythos Preview to find and fix vulnerabilities in critical software.

## Overview

Anthropic announced Glasswing with Claude Mythos Preview on 2026-04-07. It does not plan general availability for that model ([[anthropic-claude-mythos-preview-s-cybersecurity-capabilities]]). In the week of the Cyber Mission post (2026-10-08), Anthropic merged Glasswing into an expanded Cyber Verification Program ([[anthropic-introducing-anthropic-cyber-mission]]). Evidence: `vendor-measured` for the update, `vendor-claim` for the rest.

## Key facts

- Initial update (2026-05-22): about 50 partners found more than 10,000 high or critical bugs in one month. Anthropic names verifying, disclosing, and patching as the limit ([[anthropic-project-glasswing-initial-update]]).
- Open-source scan of over 1,000 projects: 6,202 of 23,019 estimated findings were high or critical. Six independent firms, or Anthropic in a few cases, checked 1,752: 90.6% were true positives and 62.4% were confirmed high or critical ([[anthropic-project-glasswing-initial-update]]).
- Disclosure funnel: about 530 high or critical bugs disclosed, 75 patched, 65 with public advisories. A high or critical bug took about two weeks to patch ([[anthropic-project-glasswing-initial-update]]).
- Mozilla: 271 Firefox 150 bugs found and fixed ([[anthropic-project-glasswing-initial-update]]).
- Expansion (2026-06-02): about 150 more organizations in over 15 countries. Anthropic forecasts that other companies will hold Mythos-class models within 6 to 12 months ([[anthropic-expanding-project-glasswing]]).
- Five months after Mythos Preview, Anthropic analyzes GLM-5.3, an open-weight model that it says builds end-to-end exploits and shipped without meaningful safeguards. NIST CAISI says it lags the US frontier by about four months ([[anthropic-glm-5-3-spread-advanced-cyber-capabilities]]).
- Glasswing used Anthropic's 90-day disclosure window. OSS Scanner sets none ([[anthropic-project-glasswing-initial-update]], [[anthropic-oss-scanner]]).
- Anthropic says months often passed between finding and fixing a bug ([[anthropic-introducing-anthropic-cyber-mission]]).

## Relationships

- Run by [[anthropic]]. Counterpart at OpenAI: [[daybreak]].
- Tools: [[claude-security]], [[claude-code]].
- Concept pages: [[ai-vulnerability-discovery]], [[ai-cyber-capability-and-misuse]], [[coordinated-vulnerability-disclosure]].

## Appears in

- [[anthropic-claude-mythos-preview-s-cybersecurity-capabilities]]
- [[anthropic-project-glasswing-initial-update]]
- [[anthropic-expanding-project-glasswing]]
- [[anthropic-introducing-anthropic-cyber-mission]]
- [[anthropic-oss-scanner]]
- [[anthropic-glm-5-3-spread-advanced-cyber-capabilities]]
- [[openai-scaling-trusted-access-cyber-gpt-5-5]]
- [[openssf-finding-fixing-software-vulnerabilities-ai-guide-developers]]

## Contradictions / open questions

- A 90.6% true-positive rate applies to the 1,752 checked findings. Only 62.4% were confirmed high or critical. The cyber mission post expects above 90% for OSS Scanner with no measurement ([[anthropic-project-glasswing-initial-update]], [[anthropic-introducing-anthropic-cyber-mission]]).
- In the Firefox 147 experiment, Opus 4.6 made 2 working exploits in several hundred attempts and Mythos Preview made 181. These are different models ([[anthropic-claude-mythos-preview-s-cybersecurity-capabilities]]).
- The program's own status: the 2026-10 post says it merged into the Cyber Verification Program. The June post still uses the Glasswing name ([[anthropic-introducing-anthropic-cyber-mission]], [[anthropic-expanding-project-glasswing]]).
- Google's exploited zero-day count rose only from 8 to 11 per month, while vendor posts describe large capability jumps ([[google-vulnerability-discovery-exploitation-trends-ai-era]]).
