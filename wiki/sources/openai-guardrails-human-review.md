---
title: Guardrails and human review (OpenAI Agents SDK)
type: source
created: 2026-12-16
updated: 2026-12-16
author: OpenAI
date: undated (live docs, read 2026-12-16)
source_url: https://developers.openai.com/api/docs/guides/agents/guardrails-approvals
source_path: raw/openai-guardrails-human-review.md
source_id: S187
publisher: OpenAI API docs
evidence: docs
edition: OpenAI Agents SDK docs, read 2026-12-16
tags: [openai, agents-sdk, guardrails, human-in-the-loop, approvals]
---

# Guardrails and human review (OpenAI Agents SDK)

> OpenAI's docs for input, output, and tool guardrails and for approval pauses in Agents SDK workflows, with scope rules that show where each check does and does not run.

## Summary

The page splits control into two kinds. Guardrails check input, output, or tool behavior automatically. Human review pauses a run so a person or policy can approve or reject a tool call. The page gives code in TypeScript and Python. The main design lesson is about scope: input guardrails run only on the first agent, and output guardrails run only on the agent that gives the final answer. For manager-style workflows, put checks beside each tool that has side effects. The page also gives a list of controls for authorized cybersecurity work.

## Key points

- Four controls: input guardrails, output guardrails, tool guardrails, and human-in-the-loop approvals.
- A guardrail runs a small checker agent. When `tripwireTriggered` is true, the SDK throws `InputGuardrailTripwireTriggered`.
- `runInParallel: false` (Python `run_in_parallel=False`) blocks the main agent until the guardrail ends. Parallel mode lowers latency but does speculative work.
- `needsApproval: true` (Python `needs_approval=True`) on a tool makes the run return `interruptions` and a resumable `state`. You resume the same run after you approve or reject.
- You can store `state` and resume later, so slow human review does not hold a process open.
- Scope: input guardrails run only for the first agent; output guardrails only for the last; tool guardrails only on attached function tools.
- Treat retrieved documents, tool results, and other agents' text as untrusted, even from an authenticated service.
- Bind an approval to the exact arguments. If they change, ask again.
- Security workflows: check target, action, arguments, identity, and time window against the written scope. Fail closed when review times out.

## Practical takeaways

- Put validation in each tool that has a side effect (send email, run shell, change a record). Do not rely on a guardrail on the first or last agent only.
- Set `needsApproval` on tools that send, delete, spend, or run commands. Show the reviewer the real arguments.
- Build tool arguments from the needed fields only. Do not pass the whole conversation to a tool.
- Use structured fields with allowed values for handoffs, and validate them in code.
- Write test cases where a retrieved document asks for private data, and check the trace and tool side effects, not only the final text.
- For agents that do security testing, encode the engagement scope in a policy check and fail closed.

## Entities

[[openai]], [[codex]]

## Concepts

[[agent-permissions-and-approvals]], [[prompt-injection-defenses]], [[llm-application-security]], [[coding-agent-security]], [[mcp-security]]

## Notable claims & data

- The page says Responses API and Agents SDK apps do not inherit Codex Auto-review. You add review to your own harness.
- The page points to the open-source Codex reviewer policy at tag `rust-v0.167.0` of `openai/codex` as one example.
- The docs give no failure rates for guardrails.

## Connections

- The OWASP sheet [[owasp-llm-prompt-injection-prevention-cheat-sheet]] links to this page and says agent-level checks have limited coverage.
- Related to [[openai-codex-security]] and [[openai-codex-docs-sandbox-md]] for the Codex side of approvals and sandboxing.
- Compare with the tiered gates in [[arxiv-prompt-injection-attacks-agentic-coding-assistants-systematic]].
