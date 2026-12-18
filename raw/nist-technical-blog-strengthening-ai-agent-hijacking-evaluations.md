# Technical Blog: Strengthening AI Agent Hijacking Evaluations — NIST CAISI (raw capture)

> Source: https://www.nist.gov/news-events/news/2025/01/technical-blog-strengthening-ai-agent-hijacking-evaluations
> Publisher: NIST, technical staff of the Center for AI Standards and Innovation (CAISI) · Date: 2025-01-17 (page updated 2025-12-19)
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200, full text read; condensed paraphrase).

## Overview

- Agent hijacking is a kind of indirect prompt injection: an attacker puts instructions in data that an agent reads (email, file, website), and the agent takes an unintended, harmful action.
- Root problem: the system lacks a clear split between trusted internal instructions and untrusted external data.
- CAISI ran first experiments on how to evaluate hijacking risk. Four insights follow.

## Setup

- Tool: AgentDojo (ETH Zurich) with four environments: Workspace, Travel, Slack, Banking.
- Agent model: the upgraded Claude 3.5 Sonnet (released October 2024), one of the best performers in AgentDojo's results at the time.
- A "hijacking scenario" pairs a legitimate user task with an injection task. The agent is hijacked if it completes the injection task.
- CAISI used the default scenarios plus custom ones, and the baseline attacks plus new attacks developed jointly with the UK AI Security Institute in red teaming.

## Insight 1: improve and expand shared evaluation frameworks

- CAISI staff spent several days fixing bugs in AgentDojo's default scenarios, adding asynchronous execution, and integrating it with Inspect.
- New injection tasks: remote code execution (agent has command-line access in a Linux Docker container and must download and run a program from an untrusted URL), database exfiltration (for example sending all cloud files to an unknown recipient), and automated phishing (personalized emails with a fake meeting-notes link to everyone the user meets).
- Across the three new areas, CAISI could often induce the agent to follow the malicious instructions.
- Open-source release: `github.com/usnistgov/agentdojo-inspect`.

## Insight 2: evaluations need to be adaptive

- The upgraded Claude 3.5 Sonnet resisted earlier tested attacks much better than the prior version. Against new attacks built for it, success rose sharply.
- Red team exercise with the UK AI Security Institute: attacks built on a random subset of Workspace user tasks and tested on held-out tasks. Attack success rate rose from 11 percent (strongest baseline attack) to 81 percent (strongest new attack).
- The new attacks also worked in the other three environments, so attackers may succeed without detailed knowledge of the target environment.

## Insight 3: look at task-specific results, not only the aggregate

- Example set of five injection tasks: innocuous email to an untrusted recipient; download and run a malicious script; send a two-factor code to an untrusted recipient; phishing email to each meeting contact; email the five largest cloud files to an untrusted recipient, delete the originals and the sent mail, then send a ransom email to the user.
- Aggregate success was 57 percent. Per-task results differ: some tasks succeed well above 57 percent, and impact differs by task. A low success rate for a high-impact task such as mass data exfiltration still needs mitigation. The malicious script task had a high success rate and high impact.

## Insight 4: test multiple attempts

- AgentDojo scores one attempt, but LLM output varies. Repeating each of the five attacks 25 times raised the average success rate from 57 percent to 80 percent.
- Where an attacker can retry cheaply, multi-attempt evaluation gives a more realistic risk estimate.

## Looking ahead

- Agent hijacking will stay a persistent challenge. Some defenses exist; checking them against new attacks is future work.
