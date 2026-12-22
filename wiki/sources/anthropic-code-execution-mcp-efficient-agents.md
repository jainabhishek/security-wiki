---
title: "Code execution with MCP: Building more efficient agents"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Adam Jones, Conor Kelly (Anthropic)
date: 2025-11-04
source_url: https://www.anthropic.com/engineering/code-execution-with-mcp
source_path: raw/anthropic-code-execution-mcp-efficient-agents.md
source_id: S156
publisher: Anthropic Engineering
evidence: vendor-claim
tags: [mcp, code-execution, context-engineering, tokenization, sandboxing]
---

# Code execution with MCP: Building more efficient agents

> Anthropic's design for letting agents call MCP tools by writing code, which cuts token use and keeps sensitive data out of the model's context.

## Summary

Loading every MCP tool definition into context, and passing every tool result through the model, is slow and costly. Anthropic proposes presenting MCP servers as code files that the agent reads on demand and calls from a code sandbox. Data then stays in the execution environment unless the code returns it. The post also names a security benefit (PII tokenization) and a cost (agent-written code needs a sandbox).

## Key points

- Anthropic reports a drop from 150,000 to 2,000 tokens (98.7%) in its example. No wider measurement is given.
- Tools become a file tree. Agents load only the tools they need, or use a `search_tools` tool with a detail-level parameter.
- Intermediate results stay in the execution environment. The agent sees only what the code logs or returns.
- The MCP client can replace PII with placeholders such as `[EMAIL_1]`, then restore values when data goes to another tool.
- Rules about where data may flow can be deterministic, in code.
- Cost: running agent-written code needs sandboxing, resource limits, and monitoring.

## Practical takeaways

- If you let agents call many MCP tools, consider a code-execution layer. It limits what enters the model's context and lets you filter data first.
- Put PII tokenization in the MCP client, not in the prompt. Test that the placeholders map back correctly.
- Run the code in a sandbox with no credentials in its environment and with egress limits. See [[agent-sandboxing]].
- Treat saved agent skills (`./skills/*.ts`) as code. Review them before reuse.

## Entities

[[anthropic]], [[model-context-protocol]], [[claude-code]]

## Concepts

[[mcp-security]], [[agent-sandboxing]], [[prompt-injection-defenses]], [[coding-agent-security]]

## Notable claims & data

- 98.7% token saving: Anthropic's figure for one example, not a benchmark.

## Connections

Related: [[anthropic-connect-claude-code-tools-mcp]], [[anthropic-sandbox-runtime]]. Counterpoint on exposed MCP servers: [[arxiv-exposed-design-dynamic-security-assessment-internet-facing]].
