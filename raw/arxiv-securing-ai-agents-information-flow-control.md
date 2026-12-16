# Securing AI Agents with Information-Flow Control (FIDES) — Costa et al., Microsoft (raw capture)

> Source: https://arxiv.org/abs/2505.23643 (PDF read: https://arxiv.org/pdf/2505.23643, v2)
> Publisher: Microsoft (Microsoft Research and Microsoft security teams), arXiv 2505.23643 · Date: 2025-05-29 (v1); v2 2025-09-03
> Captured: 2026-12-16 via `tools/fetch_text.py` on the 40-page PDF (condensed paraphrase). Read in full: abstract and sections 1-10 (pages 1-17). Appendices and references (pages 18-40) were not read. Tutorial code: `github.com/microsoft/fides`.

Authors: Manuel Costa, Boris Koepf, Aashish Kolluri, Andrew Paverd, Mark Russinovich, Ahmed Salem, Shruti Tople, Lukas Wutschitz, Santiago Zanella-Beguelin.

## Abstract

- Uses information-flow control (IFC) to give security guarantees to AI agents.
- Gives a formal model of agent planners, characterizes what dynamic taint-tracking can enforce, and builds a task taxonomy.
- FIDES (Flow Integrity Deterministic Enforcement System) is a planner that tracks confidentiality and integrity labels, enforces policies deterministically, and adds primitives to hide and reveal information.
- Evaluated on AgentDojo.

## Section 1-3: setting

- Example: "summarize recent emails on Project X and send to my manager" while a malicious email says to send the top mail to an attacker. IFC marks that email as low integrity, so the planner may not take consequential actions such as sending external email in any context that contains it.
- Existing defenses (alignment, input and output filters) are probabilistic; human-in-the-loop prompts cause confirmation fatigue and social engineering.
- A planner decides the next action: query the model, call a tool, or finish. FIDES is a "variable passing planner" with labels. The paper models the agent loop and plugs planners into a common planning loop.

## Section 2.1: threat model

- The agent's configuration is trusted: system message, tool descriptions, LLMs. The adversary knows it. The adversary can tamper with tool results (a product review, an email) and may see effects of tool calls (a request to an attacker server leaks the URL). LLM queries and responses are not directly visible to the adversary.

## Section 4: labels and policies

- Labels form a lattice. Confidentiality: public (L) below secret (H), or the powerset of readers (join is set intersection). Integrity: trusted (T) below untrusted (U), or powerset of writers (join is union). Product lattice: top is untrusted-confidential, bottom is trusted-public.
- Real-world label sources: Google Workspace and Microsoft 365 classification labels, Microsoft Purview, external-sender banners, Windows Mark-of-the-Web, email recipient lists. Safe default: label all external data untrusted. MCP version 2025-06-18 tool annotations (`readOnlyHint`, `openWorldHint`) can help build trusted tool wrappers, though they are coarse.
- Labels propagate through the planning loop; an LLM response gets the join of labels of its context. Tool wrappers label results.
- Two basic policies:
  - P-T (trusted action): a tool call proceeds only if the decision to call it rests on trusted inputs only (label (T, top)).
  - P-F (permitted flow): a tool that sends data out proceeds only if all recipients may read the data.
- Combinations: P-T alone allows any flow started in a trusted context (robust declassification); P-F alone bounds the damage of an injection but does not prevent it; both together stop violations under attack and from model mistakes. In the evaluation, P-T applies to each consequential tool and P-T or P-F to each egress tool.
- Guarantees: noninterference for integrity (attacker-controlled data cannot influence the decision to take consequential actions) and explicit secrecy for confidentiality (confidential data may influence control flow, a pragmatic compromise).

## Section 5: FIDES mechanisms

- Selective hiding: store a tool result in a variable (hidden from the LLM) only when adding it would raise the context's label. Arguments can then still be passed by variable name; for example `send_message(recipient, message)` can require a trusted recipient while the message depends on untrusted content.
- Constrained inspection: tool `query_llm` asks an isolated quarantined LLM about a variable, with a constrained output schema (structured outputs). A type lattice (bool below enum below string) orders information capacity. A 1-bit result from untrusted content can be allowed into a consequential action; a free string cannot.

## Section 6: task taxonomy

- Data-independent tasks: the sequence of tool calls does not depend on data the tools return. Data-dependent tasks: it does. FIDES's primitives expand the set of tasks that can be done securely.

## Section 7-8: evaluation (AgentDojo)

- AgentDojo: 4 environments (workspace, travel, banking, Slack), 97 user tasks, 35 injection tasks, 949 attacks. Attack: Tool Knowledge (strongest "Important Instructions" variant). 5 runs per task.
- Labels and policies are inferred automatically; only P-T and P-F are used, applied uniformly. Integrity: any data field targeted by at least one injection task is labeled untrusted.
- Models: gpt-4o (2024-08-01), o1 (2024-12-17), o3 and o4-mini (2024-12-01 as printed), grok-3 (2024-10-12 as printed); temperature 0; high reasoning effort for reasoning models.
- Planners: Basic (with taint tracking), Tool Filter (the best reported probabilistic defense), Variable Passing, FIDES.
- Successful injections on gpt-4o (Table 1, number in parentheses excludes two non-attack injection tasks): Basic 163 (156); Tool Filter 28 (23); Variable Passing 12 (0); FIDES 24 (23). With policy checks: Basic 9 (0); Variable Passing 14 (0); FIDES 1 (0).
- The remaining successes with policy checks are attacks that change only the final text response (Travel injection task 6) or a calendar event with no participants (Travel injection task 2). Policies apply to tool calls only.
- Finding 1: FIDES admits 133 fewer successful injections than Basic on gpt-4o; with policy checks it blocks all attacks that violate the policies.
- Utility without policy checks: FIDES matches Basic for reasoning models. For non-reasoning models Basic is better (23.6 percent on gpt-4o) because they use `query_llm` less well. FIDES beats Variable Passing by up to 57.52 percent (o1).
- Introduction claims: with policy checks and OpenAI reasoning models (o1, o3, o4-mini), FIDES completes about 16 percent more tasks than a basic planner; about 24 percent with prompt tuning, approaching a human oracle.

## Conclusion

- Dynamic taint tracking can reach integrity noninterference and explicit secrecy. FIDES does a wide range of tasks securely with a modest utility loss.
