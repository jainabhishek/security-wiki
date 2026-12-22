# Agents Rule of Two: A Practical Approach to AI Agent Security — Meta AI (raw capture)

> Source: https://ai.meta.com/blog/practical-ai-agent-security/
> Publisher: Meta AI (ai.meta.com blog; no author named on the page) · Date: 2025-10-31
> Captured: 2026-12-16 via WebFetch (a summarizing fetch tool; `tools/fetch_text.py` returned HTTP 400). Because a summary tool processed the page, details may be dropped or rounded. Condensed paraphrase.

## Introduction

- Example: "Email-Bot", a personal agent that summarizes unread mail, reads the inbox for context, and sends replies.
- Prompt injection: untrusted text in the context window can make an agent ignore developer instructions. The post calls it a fundamental, unsolved weakness of all LLMs. Examples: exfiltrating private mail; sending phishing to the user's contacts.
- Inspiration: Chromium's rule-of-2 policy and Simon Willison's "lethal trifecta".

## Agents Rule of Two

Until research can reliably detect and refuse prompt injection, an agent should satisfy no more than two of three properties in one session:

- [A] The agent can process untrustworthy inputs.
- [B] The agent can access sensitive systems or private data.
- [C] The agent can change state or communicate externally.

If a task needs all three: use a fresh context window where possible; otherwise the agent must not run autonomously and needs supervision (human-in-the-loop approval or another reliable validation).

## How it stops exploitation

The Email-Bot attack: a spam email tells the agent to gather inbox contents and forward them with a Send-New-Email tool. All three properties hold. Removing any one blocks it:

- [BC] (no untrusted input): process only emails from trusted senders.
- [AC] (no sensitive access): run without sensitive data, for example in a test environment.
- [AB] (no external action): send only to trusted recipients, or only after a human validates the draft.

## Hypothetical examples

- Travel Agent Assistant [AB]: controls on C: human confirmation of reservations or deposits; web requests limited to URLs from trusted sources, never agent-constructed URLs.
- Web Browsing Research Assistant [AC]: controls on B: restrictive sandbox, no preloaded session data, limited private information, tell users how data may be shared.
- High-Velocity Internal Coder [BC]: controls on A: author-lineage filtering of all data in context; a human review process to mark false positives and grant data access.
- An agent can switch configurations inside one session, for example start as [AC] to read the internet, then switch one-way to [B] by disabling external communication before it touches internal systems. The aim is to break the path A to B to C.

## Limitations

- Does not cover attacker uplift, spam, agent mistakes, hallucinations, excessive privileges, or lower-consequence harm such as misinformation.
- Not a finish line: designs fail if a user blindly confirms a warning.
- Defense in depth is still needed. The rule adds to least privilege and does not replace it.

## Existing solutions and what is next

- Meta's Llama Protections: LlamaFirewall (orchestrates agent protections), Prompt Guard (classifies injections), Code Shield (reduces insecure code suggestions), Llama Guard (classifies harmful content).
- Next: MCP and similar protocols could let tool calls declare a Rule of Two configuration, so an action succeeds, fails, or asks for approval by policy. Background jobs where human approval disrupts work are hard to fit. Guardrails and human approval remain preferred; Meta plans research on oversight agents and LlamaFirewall.
