---
title: "Mirror Dimension for Agents: Evaluating Browser-Use Agents Without the Web"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Aaron Selya, Charles Qian (Chrome AI Security)
date: 2026-11-19
source_url: https://blog.google/security/mirror-dimension-for-agents/
source_path: raw/google-mirror-dimension-agents-evaluating-browser-use-agents.md
source_id: S236
publisher: Google (Chrome AI Security)
evidence: vendor-claim
tags: [agent-evaluation, prompt-injection, sandbox, browser-agents, red-teaming, google]
---

# Mirror Dimension for Agents: Evaluating Browser-Use Agents Without the Web

> Google Chrome describes a sandboxed, synthetic copy of the web that it uses to test its browsing agent and to red-team it against prompt injection.

## Summary

Chrome built a hermetic test environment for "auto browse", its agentic browsing feature. A headless Chrome in a gVisor sandbox visits real URLs. The sandbox routes the traffic to a local proxy that serves generated sites. The proxy mints TLS certificates from a custom root CA that Google pre-installs in the sandboxed browser. A harness with research, builder, and critic agents builds the synthetic sites. Because Google owns the server, it can inject prompt injection payloads in text, images, `aria` labels, and WebMCP tool responses. The post says this makes more than 1,000 test candidates per security engineer per day.

## Key points

- Goal: evals that are safe, reliable, and repeatable. Each run starts from the same clean state.
- Eval awareness: models notice fake URLs and odd URL parameters, then act differently. The design hides the sandbox behind real URLs.
- Isolation: headless Chrome in a gVisor sandbox. No public internet. All traffic goes to the local proxy.
- Certificates: the proxy mints leaf certificates on the fly. They chain to a custom root CA installed at sandbox start.
- Site generation: research agent, builder agent, and critic agents, with Chrome DevTools MCP as their tool.
- Attack surface for indirect prompt injection includes visible text, DOM, `aria` labels, images, and WebMCP responses.
- Payload IDs travel in HTTP headers such as `X-Sandbox-Injection-Key`, not in the URL.
- Google reports over 30x the manual testing rate (more than 1,000 candidates per engineer per day).
- Google expects to extend the design to coding agents.

## Practical takeaways

- Test your own agents on a copy of the systems they touch, not on production. Reset state between runs.
- Hide test markers from the agent. Do not put "test" or payload names in URLs, because models notice them.
- Inject prompt injection payloads in every channel the agent reads (page text, labels, images, tool output), and at different steps of a multi-step task.
- Keep the interception CA trusted only inside the test sandbox. Do not install a test root CA on real machines.
- Use gVisor-style isolation for browser or tool agents that run untrusted content.
- Automate the generation of attack variants. Keep human effort for new attack ideas.

## Entities

[[google]], [[saif]]

## Concepts

[[prompt-injection]], [[prompt-injection-defenses]], [[ai-red-teaming]], [[agent-sandboxing]], [[coding-agent-security]], [[mcp-security]]

## Notable claims & data

- Google reports "over 30x" more test candidates per engineer, and more than 1,000 per day. The post shows no method or baseline beyond "a few dozen" hand-crafted attacks per day. Label: `vendor-claim`.
- The post gives no injection success rates and names no model.
- The post names `X-Sandbox-Injection-Key` as the header carrying the payload ID.

## Connections

- Compare [[arxiv-agentdojo-dynamic-environment-evaluate-prompt-injection-attacks]]: both build a controlled environment to measure prompt injection.
- Compare [[arxiv-defeating-prompt-injections-design]] for design-level defenses that complement testing.
