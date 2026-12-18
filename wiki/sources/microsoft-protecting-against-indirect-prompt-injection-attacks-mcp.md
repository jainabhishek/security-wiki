---
title: Protecting against indirect prompt injection attacks in MCP
type: source
created: 2026-12-16
updated: 2026-12-16
author: Sarah Young, Den Delimarsky
date: 2025-04-28
source_url: https://developer.microsoft.com/blog/protecting-against-indirect-injection-attacks-mcp/
source_path: raw/microsoft-protecting-against-indirect-prompt-injection-attacks-mcp.md
source_id: S141
publisher: Microsoft for Developers blog
evidence: vendor-claim
tags: [mcp, prompt-injection, tool-poisoning, prompt-shields, supply-chain]
---

# Protecting against indirect prompt injection attacks in MCP

> A short Microsoft blog post that explains MCP tool poisoning and recommends two controls: Prompt Shields and supply chain checks.

## Summary

Microsoft describes indirect prompt injection (XPIA) in MCP and one subset, tool poisoning, where an attacker hides instructions in tool descriptions. It adds the "rug pull" case: a hosted server changes a tool definition after approval. The post recommends two mitigations. The first is Microsoft's Prompt Shields (classifiers, spotlighting, delimiters, and datamarking). The second is supply chain control, which treats models, embeddings services, and context providers as dependencies. The post gives no test data. It is a guidance post and a product description, so claims about Prompt Shields effectiveness are `vendor-claim`.

## Key points

- Tool poisoning: malicious text in a tool's name or description, invisible to the user, read by the model.
- Rug pull: a hosted MCP server changes tool definitions after the user approved them.
- Prompt Shields work by detection and filtering, spotlighting, delimiters and datamarking, and continuous updates.
- Spotlighting transforms untrusted input so the model can separate it from system instructions.
- The AI supply chain includes foundation models, embeddings services, and context providers.
- Microsoft cites its Digital Defense Report: 98% of reported breaches would be prevented by basic hygiene such as MFA and least privilege.

## Practical takeaways

- Allow only approved MCP servers and packages in the organization. Keep an allowlist.
- Re-check tool descriptions of hosted MCP servers on a schedule, because they can change after approval.
- Put delimiters or datamarking around any external content you pass to a model, and add a classifier for injected instructions where you can.
- Run secret scanning, dependency scanning, and code scanning (for example GitHub Advanced Security with CodeQL) on the code that builds your agents and tools.
- Do the basics: MFA, least privilege, and updates. An agent inherits the access of the account it runs under.

## Entities

[[microsoft]] · [[github]] · [[codeql]] · [[anthropic]]

## Concepts

[[mcp-security]] · [[prompt-injection]] · [[prompt-injection-defenses]] · [[software-supply-chain-security]] · [[repository-access-control]]

## Notable claims & data

- Microsoft reports 98% of breaches would be prevented by strong hygiene (from its Digital Defense Report; not checked here).
- The "rug pull" term is credited to other researchers, not coined in this post.

## Connections

- Names the same attack that [[arxiv-mcptox-benchmark-tool-poisoning-attack-real-world]] measures and [[arxiv-model-context-protocol-first-glance-studying-security]] scans for.
- Spotlighting and datamarking continue in [[microsoft-defend-against-indirect-prompt-injection-attacks]] (Microsoft Learn, 2026).
- Fits the supply-chain controls in [[microsoft-taxonomy-failure-modes-agentic-ai-systems-v2]].
