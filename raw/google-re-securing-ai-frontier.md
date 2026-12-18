# How we're securing the AI frontier — Google (raw capture)

> Source: https://blog.google/innovation-and-ai/technology/safety-security/ai-security-frontier-strategy-tools/
> Publisher: Google · Date: 2025-10-06
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200, full text read; condensed paraphrase). The manifest says WebFetch; the Python fetcher worked. The page title in the browser tab is "Google's AI security strategy".

Authors: Evan Kotsovinos (VP, Privacy, Safety and Security) and Four Flynn (VP of Security, Google DeepMind). The post announces three things: CodeMender, a new AI Vulnerability Reward Program, and Secure AI Framework (SAIF) 2.0 with an agent risk map. The page carries a Google-generated AI summary, which this capture ignores.

## Framing

- Google says attackers (cybercriminals, scammers, state actors) already use AI for faster attacks and social engineering, and that AI can give defenders a decisive advantage. Focus: secure-by-design AI agents (building on Coalition for Secure AI, CoSAI, principles) and using AI to find and fix vulnerabilities before attackers do.

## CodeMender (autonomous defense)

- Context: Big Sleep and OSS-Fuzz showed that AI can find new zero-days in well-tested software. Google expects humans alone to fall behind and built CodeMender to fix critical vulnerabilities automatically, using Gemini reasoning.
- Root cause analysis: uses fuzzing and theorem provers to find the underlying cause, not the symptom.
- Self-validated patching: generates and applies patches, then routes them to specialized "critique" agents that act as automated peer reviewers, checking correctness, security impact, and code standards, before a human signs off.
- Goal: faster time to patch across open source.

## AI Vulnerability Reward Program (AI VRP)

- Google says its existing VRPs have paid over USD 430,000 for AI-related issues.
- New AI VRP: one rule set and reward table for AI-related issues. AI issues from the older Abuse VRP moved into it. Content-based safety concerns go through in-product feedback, because it captures user context and model version.

## Securing AI agents (SAIF 2.0)

- SAIF 2.0 extends the Secure AI Framework with guidance on agent risks and controls. Three new elements: an agent risk map for mapping agentic threats across the full stack; security capabilities rolling out across Google agents under three principles (agents have well-defined human controllers, their powers are carefully limited, their actions and planning are observable); donation of the SAIF risk map data to the CoSAI Risk Map initiative.

## Going forward

- Google cites methods for building secure agents, a partnership with DARPA, and a leading role in CoSAI. It commits to long-term AI-for-defense work.
