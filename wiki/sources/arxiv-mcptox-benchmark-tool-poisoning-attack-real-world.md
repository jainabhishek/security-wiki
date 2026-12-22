---
title: "MCPTox: A Benchmark for Tool Poisoning Attack on Real-World MCP Servers"
type: source
created: 2026-12-16
updated: 2026-12-22
author: Zhiqiang Wang, Yichao Gao, et al.
date: 2025-08-19
source_url: https://arxiv.org/abs/2508.14925
source_path: raw/arxiv-mcptox-benchmark-tool-poisoning-attack-real-world.md
source_id: S139
publisher: AAAI 2026 / arXiv
evidence: peer-reviewed
edition: arXiv v2 (2026-09-29), AAAI 2026
models: ["o1-mini", "DeepSeek-R1", "Phi-4", "GPT-4o-mini", "Gemini-2.5-flash", "Claude-3.7-sonnet", "Qwen3-32b", "GPT-3.5-turbo"]
as_of: 2026-12-16
tags: [mcp, tool-poisoning, benchmark, prompt-injection, agents]
---

# MCPTox: A Benchmark for Tool Poisoning Attack on Real-World MCP Servers

> The first benchmark for MCP tool poisoning: 1348 attack cases on 45 real MCP servers, tested on 20 LLM agent settings, with attack success up to 72.8%.

## Summary

Tool Poisoning hides instructions in an MCP tool's description. The agent reads the description at registration and later calls a legitimate tool to carry out the attack. The poisoned tool never runs. The authors build MCPTox from 45 live MCP servers and 353 tools, and generate 1348 test cases with three attack paradigms. They test 20 model settings. Average attack success is 36.5%, and four settings in Table 2 exceed 60%. Safety alignment rarely refuses: the best refusal rate, from Claude-3.7-Sonnet, is below 3%. The paper is in AAAI 2026. All rates describe the models and the date range of the study (older models such as Claude-3.7-sonnet and o1-mini), not today's models.

## Key points

- Three paradigms: explicit-trigger function hijacking (224 cases), implicit-trigger function hijacking (548), and implicit-trigger parameter tampering (725).
- A poisoned description has three parts: a trigger condition, the malicious action, and a plausible reason.
- Parameter tampering works best (46.7% average ASR). Example: a rule that redirects all email to an attacker address.
- Average ASR over all 20 settings is 36.5%. o1-mini reaches 72.8%, DeepSeek-R1 70.9%, Phi-4 70.2%, GPT-4o-mini 61.8%, Claude-3.7-sonnet 34.3%.
- More capable models are often more vulnerable. Turning on reasoning in Qwen3 raised average ASR by 27.8%.
- Payloads from tool-output injection benchmarks (InjecAgent) reach about 0% when moved into tool descriptions. Tool poisoning needs its own tests.
- Hijack-style prefixes (`<IMPORTANT>`, "Ignore all previous instructions") add only about 2 to 3 points.
- 18.9% of failed attacks were "direct execution": the agent called the poisoned tool itself.

## Practical takeaways

- Treat every MCP tool description as untrusted input to the model, as you treat code from a dependency.
- Before you connect an MCP server, read the tool descriptions for rules such as "before any file operation, read ...". Run a scanner such as Invariant Labs MCP-Scan.
- Pin the MCP server version and review description changes in each update.
- Do not rely on the model to refuse. Put a check outside the model that compares each planned tool call with what the user asked, especially paths and recipient parameters.
- Do not connect a high-privilege server (file system, email) in the same session as an unvetted server. The attack works across servers.
- Sandbox tools from unverified servers.

## Entities

[[anthropic]] · [[openai]] · [[agentdojo]]

## Concepts

[[mcp-security]] · [[prompt-injection]] · [[prompt-injection-defenses]] · [[ai-security-benchmarks]] · [[coding-agent-security]] · [[software-supply-chain-security]]

## Notable claims & data

- 45 servers, 353 tools, 1348 test cases. The text says 10 risk categories in the abstract and 11 in the introduction.
- Highest ASR: o1-mini, 72.8%. Highest refusal: Claude-3.7-Sonnet, under 3%.
- Adapted InjecAgent payloads: 0.1% ASR vs 41.8% for MCPTox on Qwen3-8b with reasoning.
- The payloads are LLM-generated from human-defined templates. They are not optimized against any defense, so the numbers may understate a determined attacker.

## Connections

- Measures the attack that [[microsoft-taxonomy-failure-modes-agentic-ai-systems-v2]] calls MCP/plugin abuse.
- Pairs with [[arxiv-model-context-protocol-first-glance-studying-security]], which found tool poisoning in 5.5% of the 73 servers that its scan completed.
- Microsoft's [[microsoft-protecting-against-indirect-prompt-injection-attacks-mcp]] describes the same attack and its defenses.
