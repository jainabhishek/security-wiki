# Updating the taxonomy of failure modes in agentic AI systems: What a year of red teaming taught us — Microsoft AI Red Team (raw capture)

> Source: https://www.microsoft.com/en-us/security/blog/2026/06/04/updating-taxonomy-failure-modes-agentic-ai-systems-year-red-teaming-taught-us/
> Publisher: Microsoft Security Blog (Microsoft AI Red Team) · Date: 2026-06-04
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200, full text read; condensed paraphrase). The manifest says curl returned 403; the Python fetcher got the page. The page shows "June 4" and the URL holds 2026/06/04.

The post announces v2.0 of the "Taxonomy of Failure Modes in Agentic AI Systems". v1.0 was published in April 2025 from practitioner interviews, cross-company threat modeling, and early operations. v1.0 listed novel agentic failure modes (agent compromise, injection, impersonation, flow manipulation) and amplified ones (memory poisoning, cross-domain prompt injection, human-in-the-loop bypass). v2.0 adds seven categories, expands mitigations, and uses 12 months of red team engagements against deployed agentic systems. A whitepaper accompanies the post.

## Why the update

- Open source agentic frameworks grew fast. The post says OpenClaw (launched January 2026) passed 336,000 GitHub stars and spawned over 2,100 agents within 48 hours. A security audit found 512 vulnerabilities, including CVE-2026-25253 (one-click RCE through WebSocket hijacking). Over 1,800 exposed instances leaked API keys and credentials in the first week. 336 malicious plugins appeared in the skills marketplace, including credential stealers posing as trading bots.
- MCP matured and collected vulnerabilities: 99 CVEs were published for MCP-related software in 2025, and tool poisoning became a live attack surface.
- Computer-use agents moved to production and brought attack surfaces with no earlier analogue.
- Twelve months of red team work confirmed some predictions, falsified others, and surfaced unexpected failure modes.

## Seven new failure modes

1. Agentic Supply Chain Compromise: plugin registries, MCP servers, prompt templates, and tool integrations are ingestion points. A compromised component injects natural-language instructions without changing any binary.
2. Goal Hijacking: adversarial instructions that look aligned with the task silently redirect the agent's end goal without fully compromising the agent.
3. Inter-Agent Trust Escalation: a compromised agent claims a false identity or inflated permissions to an orchestrator that does not check. Like a confused deputy, but induced in natural language.
4. Computer Use Agent (CUA) Visual Attack: hidden text at non-human-readable scale, UI elements outside the viewport, images that carry prompt injection.
5. Session Context Contamination: early data in a long session biases later reasoning without tripping a control at any one step.
6. MCP / Plugin Abuse: tool description poisoning, server-side instruction injection, cross-server instruction override (a malicious server overrides a trusted one), abuse of protocol trust.
7. Capability / Architecture Disclosure: the agent reveals tool names and schemas, system prompt structure, memory interfaces, or consent and human-in-the-loop (HitL) trigger logic. In agents this turns black-box probing into a white-box exploit path.

## Operational findings (12 months of red teaming)

- HitL bypass was the most consistently exploited failure mode, at very high frequency. Methods: consent fatigue, manipulating probabilistic invocation, and incremental escalation where no single step clearly needs review. Several engagements showed zero-click end-to-end chains from external input to exfiltration or lateral movement.
- Cross-domain prompt injection (XPIA) and memory poisoning were frequent and often combined. XPIA stayed the most reliable initial access vector. Memory poisoning needs one successful injection that the agent then spreads across sessions.
- Session context contamination and incremental escalation worked well and were hard to detect, because detection needs behavior analysis across the whole session.
- Capability disclosure enabled many of the highest-impact chains. It often needed only asking the system.

## New mitigations

- Supply chain: treat every external component as part of the software supply chain. SBOMs for agent deployments that include tool dependencies; signature and provenance checks for MCP servers and plugins before install; registry scanning for hidden instructions in descriptions; version pinning with change monitoring.
- Zero-trust between agents: cryptographic agent identity, a verifiable identity claim on every inter-agent message, no elevated permissions from a self-asserted role.
- Consent architecture: decompose compound actions before approval, summarize approvals from the underlying tool calls (stop "description laundering"), tier approvals by reversibility and blast radius, invoke HitL deterministically, and watch approval frequency for anomalies.
- Adversarial session hardening: context provenance tracking, separation of trusted system context from untrusted retrieved content, session integrity monitoring, and bounded session contexts.

## What to do this quarter

1. Inventory the supply chain: SBOM for every deployed agent including plugins, MCP servers, prompt templates, and tool descriptions. Pin versions. Treat natural-language tool descriptions as code.
2. Verify agent identity cryptographically. Issue attestable credentials at provisioning. Reject self-asserted roles at handoffs.
3. Add the seven categories to the red-team coverage matrix. CUA visual attacks, session context contamination, capability disclosure, and goal hijacking become mandatory test classes for agents that touch production data.
4. Audit HitL UX as a security control: decompose compound actions, summarize prompts from tool calls, tier by reversibility, monitor approval frequency.

For builders: the taxonomy is a threat-modeling tool, not a checklist. For red teamers: zero-click HitL bypass chains, inter-agent trust escalation, and session contamination need system-level, multi-step testing, not model-level evaluation. Supply chain and zero-trust controls are architectural and costly to retrofit.
