# Trustworthy agents in practice — Anthropic (raw capture)

> Source: https://www.anthropic.com/research/trustworthy-agents
> Publisher: Anthropic (Frontier Red Team) · Date: 2026-04-09
> Captured: 2026-12-16 via `tools/fetch_text.py` (condensed paraphrase). Read in full.

## How agents work
- Anthropic defines an agent as an AI model that directs its own process and tool use, in a loop: plan, act, observe, adjust, repeat until done or in need of human input.
- Four components, each a source of capability and a point of oversight: the model; a harness (instructions and guardrails, for example "flag anything over a hundred dollars" or "never submit without confirmation"); tools (services the model can use); an environment (where it runs and what it can reach).
- A well-trained model can still be exploited through a poorly configured harness, an over-permissive tool, or an exposed environment. Safeguards must cover all four layers.

## Principles in practice
- Anthropic's framework (published August 2025) has five principles: keep humans in control, align with human values, secure agent interactions, keep transparency, protect privacy. This post covers three.
- Human control: in Claude.ai and Claude Desktop users enable tools and set per-action permissions (always allow, needs approval, block). Repeated prompts cause fatigue, so Claude Code adds Plan Mode: the user reviews, edits, and approves the whole plan first and can intervene at any point. Subagents running in parallel raise new steering questions; Anthropic is exploring coordination patterns.
- Goal understanding: training scenarios with ambiguity reinforce pausing to ask. Anthropic's agent-use research reports that on complex tasks users interrupt only slightly more often, while Claude's own check-in rate roughly doubles.
- Attacks: prompt injection is malicious instructions hidden in content an agent processes (example: an email telling the agent to forward ten messages to an attacker). Defenses are layered: model training, monitoring of production traffic, and external red teams. Anthropic says these are not a guarantee, so customers should limit tools, data, permissions, and environments.

## Ecosystem asks
- Benchmarks: no rigorous, standardized, independently verified way exists to compare agents on prompt-injection resistance or on surfacing uncertainty; NIST and industry groups are well placed to maintain shared benchmarks.
- Evidence sharing: more developers should publish how agents are used and where they struggle.
- Open standards: Anthropic created the Model Context Protocol and donated it to the Linux Foundation's Agentic AI Foundation, so security properties can be designed in once.
- Technical detail is in Anthropic's submission to NIST's Center for AI Standards and Innovation (CAISI) on agentic security. Related article: "How we contain Claude across products" (2026-05-25).
