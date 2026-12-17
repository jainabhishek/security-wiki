# Guardrails and human review (Agents) — OpenAI API docs (raw capture)

> Source: https://developers.openai.com/api/docs/guides/agents/guardrails-approvals
> Publisher: OpenAI (API docs) · Date: undated live docs (read 2026-12-16)
> Captured: 2026-12-16 via `tools/fetch_text.py` (condensed paraphrase). The fetched page also holds a large navigation menu, which is not captured. Whole article body read.

Summary line from the page: add automatic validation and human-in-the-loop approvals to SDK workflows. Guardrails check input, output, or tool behavior. Human review pauses a run so a person or policy can approve or reject a sensitive action.

## Choose the right control

| Use case | Start with |
|---|---|
| Block disallowed user requests before the main model runs | Input guardrails |
| Validate or redact the final output before it leaves the system | Output guardrails |
| Check arguments or results around a function tool call | Tool guardrails |
| Pause before side effects (cancellations, edits, shell commands, sensitive MCP actions) | Human-in-the-loop approvals |

## Blocking guardrail

- Code examples in TypeScript (`@openai/agents`) and Python (`agents`). An input guardrail runs a small checker agent with a structured output type. If the result sets `tripwireTriggered` true, the run throws `InputGuardrailTripwireTriggered` and the main agent does not run.
- Option `runInParallel: false` (Python `run_in_parallel=False`) makes the guardrail block before the main agent starts. Use blocking mode when the cost or risk of starting the main agent is too high. Use parallel mode when low latency matters more than avoiding wasted work.

## Pause for human review

- Mark a tool with `needsApproval: true` (Python `needs_approval=True`). The model may still choose the tool, but the run pauses.
- Lifecycle: (1) the run records an approval interruption instead of running the tool; (2) the result returns `interruptions` and a resumable `state`; (3) your app approves or rejects each item (`state.approve(interruption)`); (4) you resume the same run from `state`, not a new user turn. For slow reviews, serialize and store `state`, then resume later.
- The same pattern works after a handoff or inside a nested `agent.asTool()` call. Streaming runs use the same state model.

## Workflow boundaries

- Input guardrails run only for the first agent in a chain.
- Output guardrails run only for the agent that produces the final output.
- Tool guardrails run only on the function tools they are attached to.
- For manager-style workflows, put validation next to the tool that causes the side effect. Do not rely on agent-level input or output guardrails alone.

## Protect data across steps

- Keep developer instructions under application control. Pass user text in user messages. Treat retrieved documents, tool results, and text from other agents as untrusted, even from an authenticated service.
- Constrain handoffs with a structured field with allowed values, and validate it in code before choosing the next agent or tool.
- Limit what tools receive: build MCP tool arguments from only the needed fields (for example an order ID, not the whole conversation). Enforce user permissions on your server.
- Review sensitive actions: show the reviewer the recipient and content before an email or file share. Bind approval to those arguments and ask again if they change.
- Test the boundaries: a document that asks the agent to reveal private data, an unexpected handoff value, a declined action. Check the trace and the tool side effects.

## Review cybersecurity actions before execution

For authorized security workflows, check each sensitive tool call before it runs:
- Compare the proposed target, action, arguments, calling identity, and engagement window with the approved scope.
- Give a separate policy component or reviewer the exact action and only the context it needs.
- Deny out-of-scope hosts, credential theft, persistence, data exfiltration, destructive changes, production access, and policy bypass.
- Pause ambiguous or high-risk actions for explicit human approval.
- Enforce separate filesystem, network, identity, and project boundaries. Record decisions and outcomes. Fail closed if review times out or is unavailable.
- Responses API and Agents SDK apps do not automatically inherit Codex Auto-review. Add review to your own harness. The open-source Codex reviewer policy (in the `openai/codex` repo, tag `rust-v0.167.0`) shows one approach.
