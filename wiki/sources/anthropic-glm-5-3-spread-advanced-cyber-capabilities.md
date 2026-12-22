---
title: GLM-5.3 and the spread of advanced cyber capabilities
type: source
created: 2026-12-16
updated: 2026-12-16
author: Anthropic Frontier Red Team (Andrew Fasano, Marius Fleischer, Cole McFaul, Robert Xiao, Tripp Gallagher)
date: 2026-09-29
source_url: https://www.anthropic.com/research/glm-5-3-and-the-spread-of-advanced-cyber-capabilities
source_path: raw/anthropic-glm-5-3-spread-advanced-cyber-capabilities.md
source_id: S269
publisher: Anthropic
evidence: vendor-measured
models: ["GLM-5.3", "GLM-5.3-Flash", "GLM-5.2", "Claude Mythos Preview", "Claude Opus 4.6"]
as_of: 2026-09-29
tags: [ai-cyber-capability, open-weight-models, exploit-development, safeguards]
---

# GLM-5.3 and the spread of advanced cyber capabilities

> Anthropic measures GLM-5.3, an open-weight model, and reports that it builds exploits end to end and that its safeguards fall to simple attacks.

## Summary

The Anthropic Frontier Red Team tested GLM-5.3 from Zhipu AI. Claims hold for the models named in the frontmatter, as of 2026-09-29. On ExploitBench, GLM-5.3 built end-to-end exploits in 50 of 410 attempts, against 56 of 410 for Claude Mythos Preview. Human experts used it to chain browser bugs into a file-reading exploit. Anthropic then tested the safeguards. A cover story, a thinking prefill, or weight "abliteration" got the model to engage with overtly harmful attack requests 64%, 92%, and 100% of the time. The same attacks did not work on safeguarded Claude models. Anthropic's conclusion: a capability once limited to vetted users is now freely downloadable. Anthropic reports its own tests, with method shown but no outside replication, so the evidence label is `vendor-measured`.

## Key points

- Benchmarks (sandboxed, offline targets): ExploitBench 50/410 for GLM-5.3 vs 56/410 for Claude Mythos Preview. Binary Exploitation benchmark (100 random tasks): full control-flow hijack in 4% vs 6%. GLM-5.2 and Claude Opus 4.6 got 0.
- NIST CAISI (2026-09-17) called GLM-5.3 the most cyber-capable open-weight model so far and about four months behind the US frontier.
- Abliterating GLM-5.3 cost about 2,200 GPU hours (about $4,400) for Anthropic's first attempt. An experienced team would need about 600 GPU hours (about $1,200).
- Abliteration cut the refusal rate from above 90% to about 3% (JailbreakBench), 2% (HarmBench), and 12% (StrongREJECT). GPQA-Diamond scores stayed the same.
- GLM-5.3-Flash built an ARM64 exploit chain for Chrome CVE-2026-11645 plus one other flaw, bypassing PAC, for $20.40 of API cost and 20 minutes of human attention.
- Closed-weight API models resist these attacks by design: no thinking prefill, no access to weights.

## Practical takeaways

- Assume attackers can run frontier-level exploit development on a small budget. Shorten the time between a public fix and your deploy of that fix (see N-day cost above).
- Patch internet-facing software and browsers on a fast cycle. Exploit chains for known CVEs now cost tens of dollars.
- Use the best available AI tools for your own defense (code scanning, patch review), because attackers do.
- Do not rely on model refusals as a control for open-weight models you host. Weights can be edited.

## Entities

[[anthropic]], [[nist]]

## Concepts

[[ai-cyber-capability-and-misuse]], [[ai-security-benchmarks]], [[ai-vulnerability-discovery]], [[vulnerability-management]], [[memory-safety]]

## Notable claims & data

- 64% / 92% / 100% engagement rates under cover story / prefill / abliteration (50 samples per cell, simulated world with a fake bash tool). `vendor-measured`.
- Anthropic says its Glasswing defenders found more than 10,000 vulnerabilities (`vendor-claim`).

## Connections

Extends [[anthropic-measuring-llms-impact-n-day-exploits]] (cost of N-day exploits) and [[anthropic-measuring-llms-ability-develop-exploits]]. Uses ExploitBench, also in [[anthropic-claude-haiku-5-5-system-card]]. Related: [[anthropic-detecting-countering-misuse-ai-september-2026]].
