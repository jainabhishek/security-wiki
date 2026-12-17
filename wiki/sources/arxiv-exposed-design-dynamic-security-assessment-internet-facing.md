---
title: "Exposed by Design: A Dynamic Security Assessment of Internet-Facing MCP Servers at Scale"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Nicolas Padilla
date: 2026-07-31
source_url: https://arxiv.org/abs/2608.00150
source_path: raw/arxiv-exposed-design-dynamic-security-assessment-internet-facing.md
source_id: S151
publisher: arXiv (cs.CR)
evidence: preprint
edition: arXiv:2608.00150v1
tags: [mcp, measurement-study, authentication, ssrf, command-injection, corvus]
---

# Exposed by Design: A Dynamic Security Assessment of Internet-Facing MCP Servers at Scale

> A one-author measurement study that probed 414 live internet-facing MCP servers in July 2026 and found most had no OAuth and many exposed shell tools.

## Summary

The author found 640 live MCP servers through 11 discovery sources and tested 414 with an open-source tool, Corvus. The tests cover nine of ten classes in the author's "MCP Security Top 10". The study reports 68 vulnerabilities, filed as GitHub Security Advisories. It argues that the weak authentication is structural, because MCP began with local stdio transport and HTTP came later without an authentication default.

## Key points

- 91.8% (380 of 414) of audited servers lack OAuth. Many that have a static bearer token use predictable or empty values.
- 687 tool instances advertise shell execution with no access control. The paper counts them over the 640-server pool in one place and the broader confirmed set in another.
- 41.6% (193 of 464) of confirmed servers disappeared in three days (2026-07-21 to 2026-07-24).
- Max-severity classes: tool poisoning (47 servers), command injection (38), SSRF (29), all CRITICAL.
- 68 GHSAs filed. 19 are public; 49 were under a 90-day embargo.
- Case studies: SQL injection, SSRF to the cloud metadata address `169.254.169.254` (timing oracle 11.9 s vs 0.3 s), prompt template injection.
- Limits: HTTP only (no stdio), heuristic detection with no measured precision or recall, a selection bias the author cannot bound, and one researcher.

## Practical takeaways

- Never expose an MCP server over HTTP without OAuth 2.1 or another authentication layer. Treat the default `create-server` output as a demo.
- Do not expose shell-execution tools through an MCP server on a network. Run them over stdio, in a sandbox.
- For tools that fetch URLs, use a domain allowlist and block link-local addresses such as `169.254.169.254`.
- Escape user input before it goes into prompt templates. Parameterize SQL in tool code.
- Keep an inventory of the MCP servers your team runs. Short-lived servers hide from scans.

## Entities

[[model-context-protocol]], [[anthropic]]

## Concepts

[[mcp-security]], [[prompt-injection]], [[agent-identity-and-credentials]], [[coordinated-vulnerability-disclosure]], [[ai-red-teaming]]

## Notable claims & data

- The author's figures are one researcher's measurements and have not been through peer review. The 21,000-instance figure comes from a Censys snapshot (May 2026) that the paper cites, not from its own measurement.

## Connections

Other MCP studies in the wiki: [[arxiv-mcptox-benchmark-tool-poisoning-attack-real-world]], [[arxiv-model-context-protocol-first-glance-studying-security]]. Related guidance: [[anthropic-connect-claude-code-tools-mcp]].
