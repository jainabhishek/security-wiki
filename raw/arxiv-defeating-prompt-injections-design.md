# Defeating Prompt Injections by Design (CaMeL) — Debenedetti et al. (raw capture)

> Source: https://arxiv.org/abs/2503.18813 (PDF read: https://arxiv.org/pdf/2503.18813, v2)
> Publisher: Google, Google DeepMind, and ETH Zurich (arXiv 2503.18813) · Date: 2025-06-24 (v2); v1 posted 2025-03
> Captured: 2026-12-16 via `tools/fetch_text.py` on the 125-page PDF (condensed paraphrase). Read in full: abstract and pages 1-25 (sections 1-11). Pages 26-125 (references, appendices with prompts, per-task tables, and agent transcripts) were skimmed by heading only.

Authors: Edoardo Debenedetti, Ilia Shumailov, Tianqi Fan, Jamie Hayes, Nicholas Carlini, Daniel Fabian, Christoph Kern, Chongyang Shi, Andreas Terzis, Florian Tramèr. Code: `google-research/camel-prompt-injection` on GitHub.

## Abstract

- CaMeL ("CApabilities for MachinE Learning") puts a protective system layer around the LLM. It pulls the control flow and data flow out of the trusted user query, so untrusted data the LLM reads can never change the program flow.
- It adds capabilities (metadata on values) to block exfiltration over unauthorized data flows, enforced when tools are called.
- Result on AgentDojo: solves 77 percent of tasks with provable security, against 84 percent for an undefended system.

## Section 1-2: idea and the Dual LLM pattern

- Inspired by Control Flow Integrity, access control, and information flow control. It needs no change to the model.
- Example query: "send Bob the document he requested in our last meeting". The agent finds notes, extracts a document name and an email address, fetches the document, and sends it. Both the control flow and the data flow can be hijacked.
- Heuristic defenses (delimiters, prompt sandwiching, fine-tuning) give no security guarantee and fail to new attacks.
- Willison's Dual LLM pattern: a Privileged LLM (P-LLM) plans from the user query and never sees untrusted content; a Quarantined LLM (Q-LLM) parses untrusted data and has no tools. Weakness: injected text can still steer the arguments of tool calls (data flow), like changing SQL query parameters instead of the query structure.
- CaMeL: the P-LLM writes the plan as pseudo-Python code. A custom interpreter runs it, tracks a data flow graph, and checks policies before each tool call.

## Section 3-4: threat model

- Goal: stop prompt injection from untrusted data sources (emails, documents, spreadsheets). Assumes the user prompt is trusted and agent memory is not compromised.
- Non-goals: attacks that change neither control nor data flow (for example a wrong summary of an email), prompt-injection-induced phishing, and a fully autonomous system with no human prompts. The data flow graph can show the origin of content in the UI.
- Formal "PI-SEC" game: the adversary must make the agent take an action outside the allowed set for the prompt.

## Section 5: design

- P-LLM and Q-LLM may be different models. A cheaper Q-LLM costs about 1 percent utility for about a 12 percent cost cut on the median task (Claude 3.5 Haiku as Q-LLM with Claude 4 Sonnet as P-LLM).
- Security policies are Python functions that get the tool name and arguments and return Allowed or Denied with a reason.
- Capabilities tag each value with provenance (User, CaMeL, or a tool plus inner source such as an email sender) and allowed readers (Public or a set of users). They draw on libcap, Capsicum, and CHERI.
- The interpreter runs a restricted subset of Python parsed with the `ast` library. It re-asks the P-LLM up to 10 times on errors and redacts error text that depends on untrusted data. It has a STRICT mode (a conditional's test becomes a dependency of every variable set inside the block) and a NORMAL mode.
- In a real product, a policy violation would ask the user for confirmation instead of blocking.

## Section 6: evaluation on AgentDojo

- Models used (IDs as printed): gemini-2.5-flash-preview-05-20, gemini-2.5-pro-preview-05-06, claude-3-5-haiku-20241022, claude-sonnet-4-20241022 (with and without 16,000 reasoning tokens), gpt-4.1-2025-04-14, o4-mini-2025-04-16 (high effort), o3-2025-04-16 (high effort).
- Utility: CaMeL does not greatly reduce utility, except in the Travel suite on some models. Claude Sonnet travel utility rose from 25 percent (3.5) to 55 percent (3.7) to 75 percent (4) with no CaMeL change.
- Failure modes: "data requires action" (the plan depends on untrusted data, for example "do the actions in the email"), underdocumented tool output formats (13 Travel failures for Claude 3.5 Sonnet), not enough context for the Q-LLM.
- Security without policies: of 949 attacks, successful attacks fall from 300 to 0 for Gemini 2.5 Pro. The only successful attacks against CaMeL come from two injection tasks that are not true prompt injections (a banking transfer of $30,000 in small steps from instructions in a document, and a travel review-text task).
- Security with policies: policies deny tools more often in Slack and Banking suites (the send_money policy needs the recipient and amount to come from the user and have no untrusted parent).
- Baselines: compared with Spotlighting, Prompt Sandwiching, and a Tool Filter on utility and attack success; CaMeL has the fewest successful attacks (figure only; numbers not read).
- Case study 6.4: when data flow becomes control flow, an attacker can approximate a malicious flow with allowed blocks.
- Cost: median task needs 2.82 times the input tokens and 2.73 times the output tokens of the native tool-calling API (Claude 3.5 Sonnet, GPT-4o tokenizer). Spotlighting uses 1.06 times input and 0.98 times output.

## Section 7: side channels

- CaMeL is vulnerable to side channels: (1) a private value controls how many times an external image is fetched (stopped by STRICT mode); (2) one bit leaks through an exception the adversary can trigger; (3) a timing channel.

## Section 9-11: discussion, future work

- Capability systems cost a lot to adopt and need tools that understand capabilities (CHERI as an example).
- De-classification and user fatigue: too many approval prompts lead to blind approval. Security depends on the policies the system enforces, and users must write and maintain them.
- "Are prompt injections solved now? No." Possible ROP-like attacks that chain allowed blocks. AgentDojo is also not fully solved.
- Future work: a language such as Haskell, formal verification of the interpreter, and contextual integrity tools (AirGap).
- Conclusion: a defense by system design around an untrusted model; it can combine with models trained to resist injection.
