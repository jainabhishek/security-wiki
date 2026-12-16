---
title: OWASP Top 10 for Agentic Applications 2026 (ASI01-ASI10)
type: source
created: 2026-12-16
updated: 2026-12-16
author: OWASP GenAI Security Project, Agentic Security Initiative (John Sotiropoulos, Keren Katz, Ron F. Del Rosario, and contributors)
date: 2025-12-09
source_url: https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/
source_path: raw/owasp-top-10-agentic-applications-2026.md
source_id: S113
publisher: OWASP GenAI Security Project
evidence: standard
edition: OWASP Top 10 for Agentic Applications, Version 2026 (December 2025)
models: []
as_of:
status:
superseded_by: []
tags: [owasp, agentic-ai, top-10, asi, least-agency]
---

# OWASP Top 10 for Agentic Applications 2026 (ASI01-ASI10)

> The OWASP list of the ten highest-impact risks for AI agents that plan and act. It gives each risk examples, attack scenarios, and mitigations.

## Summary

The list names ten risks: ASI01 Agent Goal Hijack, ASI02 Tool Misuse and Exploitation, ASI03 Identity and Privilege Abuse, ASI04 Agentic Supply Chain Vulnerabilities, ASI05 Unexpected Code Execution (RCE), ASI06 Memory and Context Poisoning, ASI07 Insecure Inter-Agent Communication, ASI08 Cascading Failures, ASI09 Human-Agent Trust Exploitation, and ASI10 Rogue Agents.

OWASP says more than 100 experts contributed. The document maps each entry to the OWASP LLM Top 10 (2025) and to the longer "Agentic AI - Threats and Mitigations" taxonomy (T1 to T17). The core design advice is "least agency": give an agent only the autonomy the task needs, in addition to least privilege.

This capture read all ten entries in the 57-page PDF. It skimmed the appendices and acknowledgements. The incident tracker in Appendix D was not read in detail.

## Key points

- ASI01 and ASI06 cover instruction hijack and stored-context poisoning. ASI10 covers drift after the fact.
- ASI02 puts MCP tool poisoning (a changed interface of a legitimate tool) here, and puts a tool that is malicious at source under ASI04.
- ASI03 names the "attribution gap": an agent with no identity of its own cannot get true least privilege.
- ASI04 calls the agent supply chain "live", because tools and prompts load at run time. Named cases: Amazon Q for VS Code v1.84.0; the `postmark-mcp` npm server (reported as the first in-the-wild malicious MCP server); a poisoned nx/debug npm release installed by coding agents.
- ASI05 recommends: no `eval` in production agents, never run as root, sandbox with network limits, and separate code generation from execution.
- ASI05 lists lockfile poisoning when an agent regenerates a lockfile from unpinned specs.
- ASI09 recommends plain-language risk summaries that are not model-generated rationales, and a split between preview and effect.
- ASI10 recommends kill switches, signed behavioral manifests, and keys that only the orchestrator holds.
- A mitigation that recurs: short-lived, task-scoped credentials bound to a session, with a central policy check for each privileged call.

## Practical takeaways

1. Use the ten entries as the headings of an agent threat model. For each agent you run, write down which entries apply and which control covers it.
2. Give each agent its own identity and short-lived credentials. Do not let an agent run with a developer's long-lived token.
3. Express least privilege per tool as policy: scopes, rate cap, and an egress allowlist.
4. Require approval for destructive and external-send actions. Show a dry-run diff.
5. Pin MCP tools and prompts by content hash. Keep an AIBOM (a bill of materials for models, prompts, tools). Re-check hashes at run time.
6. In coding agents, block `eval`, run as non-root in a sandbox, and keep lockfiles pinned. Do not let an agent regenerate a lockfile from unpinned specs without review.
7. Add circuit breakers, quotas, and a kill switch for agent-to-agent workflows.
8. Log every tool call in tamper-evident form.
9. Train approvers about automation bias. Do not let the agent write the text of its own approval prompt.

## Entities

[[owasp-agentic-top-10]], [[owasp]], [[owasp-llm-top-10]], [[microsoft]], [[mitre-atlas]]

## Concepts

[[prompt-injection]], [[prompt-injection-defenses]], [[mcp-security]], [[agent-identity-and-credentials]], [[agent-permissions-and-approvals]], [[agent-sandboxing]], [[software-supply-chain-security]], [[sbom]], [[coding-agent-security]], [[llm-application-security]], [[ai-red-teaming]]

## Notable claims & data

- OWASP says "more than 100" experts took part. The page for the document gives no count of incidents.
- Version: "Version 2026, December 2025". Release date 2025-12-09 (announcement post).
- The resource-page capture alone held only the abstract. The PDF was needed to read the entries.

## Connections

[[microsoft-securing-ai-agents-when-ai-tools-move]] maps its MCP tool poisoning case to ASI02 and ASI04. [[microsoft-updating-taxonomy-failure-modes-agentic-ai-systems]] is the Microsoft AI Red Team taxonomy that OWASP says it references. [[owasp-ai-agent-security-cheat-sheet]] and [[owasp-mcp-security-cheat-sheet]] turn these risks into implementation steps. [[cisa-careful-adoption-agentic-ai-services]] lists a different six-group risk taxonomy.
