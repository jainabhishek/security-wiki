---
title: "Daybreak: Tools for securing every organization in the world"
type: source
created: 2026-12-16
updated: 2026-12-16
author: OpenAI
date: 2026-06-22
source_url: https://openai.com/index/daybreak-securing-the-world/
source_path: raw/openai-daybreak-tools-securing-every-organization-world.md
source_id: S219
publisher: OpenAI
evidence: vendor-claim
edition: Daybreak, June 2026 expansion
models: [gpt-5.5, gpt-5.5-cyber]
as_of: 2026-06-22
status:
superseded_by: []
tags: [daybreak, codex-security, gpt-5.5-cyber, patch-the-planet, trusted-access]
---

# Daybreak: Tools for securing every organization in the world

> OpenAI announces four launches for AI-driven patching: a Codex Security plugin update, the full GPT-5.5-Cyber model, a partner program, and the Patch the Planet open-source initiative.

## Summary

OpenAI argues that finding bugs is no longer the bottleneck. It says patching is. The post announces the Codex Security plugin update, GPT-5.5-Cyber for trusted defenders, the Daybreak Cyber Partner Program, and Patch the Planet with Trail of Bits. OpenAI reports benchmark numbers for GPT-5.5-Cyber and scan counts for Codex Security. All numbers are OpenAI's own.

## Key points

- Codex Security cloud (research preview since March 2026): over 30 million commits scanned, over 30,000 codebases, over 70,000 findings marked fixed by humans, over 500,000 found fixed automatically.
- Plugin outputs: severity reports, validation evidence, attack paths, threat models, patches. Export: SARIF, CodeQL queries, vulnerability management systems.
- GPT-5.5-Cyber: CyberGym 85.6% (GPT-5.5: 81.8%); ExploitGym 39.5% (25.95%); SEC-bench Pro 69.8% (63.1%).
- Access control: GPT-5.5-Cyber goes to verified defenders with stronger verification, monitoring, scoped controls, and review. GPT-5.5 with Trusted Access for Cyber is the default starting point.
- Patch the Planet: over 30 projects committed (cURL, Go, Python, Sigstore, pyca/cryptography first). Researchers validate and deduplicate before maintainers see reports. First five-day sprint: hundreds of issues, dozens of merged patches.
- Government work: Trusted Access for Cyber with Australia, Canada, France, Germany, Japan, Republic of Korea, ENISA; pre-deployment testing with CAISI.

## Practical takeaways

- Pilot [[codex-security]] on one repository. Export results as SARIF so they appear in your existing code-scanning tools.
- Feed your backlog (scanner alerts, bug-bounty reports, advisories) to the plugin for triage. Keep human approval for every patch.
- Plan patch capacity before you raise scan volume. OpenAI's own framing: reports alone protect no one.
- If you maintain open-source code, check whether Patch the Planet or a similar program offers validated reports instead of raw ones.
- Do not rely on the benchmark numbers for buying decisions. Test on your own code.

## Entities

[[openai]], [[codex-security]], [[codex]], [[codeql]], [[sigstore]], [[nist]], [[ncsc-uk]]

## Concepts

[[ai-vulnerability-discovery]], [[ai-patching]], [[ai-security-benchmarks]], [[ai-cyber-capability-and-misuse]], [[coordinated-vulnerability-disclosure]], [[vulnerability-management]], [[threat-modeling]]

## Notable claims & data

- `vendor-claim`: all benchmark scores and scan counts. The post does not give the benchmark setup.
- OpenAI says the bottleneck moved from finding to patching. [[microsoft-3-lessons-frontier-ai-vulnerability-research]] makes a similar claim from separate data.
- OpenAI reports a Linux Foundation and Harvard figure: 94% of widely used projects studied had fewer than ten developers writing over 90% of the code added in a year.

## Connections

Extends [[openai-codex-security-now-research-preview]]; see also [[openai-codex-security]] and [[openai-github-openai-codex-security]]. Later Daybreak posts: [[openai-scaling-cyber-defenders-daybreak]], [[openai-expanding-daybreak-as-cyber-defense-window-narrows]], [[openai-patch-planet-daybreak-initiative-support-open-source]]. Contrast with Google's limited-access model in [[deepmind-introducing-gemini-3-5-flash-cyber]].
