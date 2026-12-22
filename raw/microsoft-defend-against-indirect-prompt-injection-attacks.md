# Defend against indirect prompt injection attacks — Microsoft Learn (SFI guidance) (raw capture)

> Source: https://learn.microsoft.com/en-us/security/zero-trust/sfi/defend-indirect-prompt-injection
> Publisher: Microsoft Learn (Secure Future Initiative, SFI, pattern page) · Date: 2026-11-04 (page "Last updated")
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200, full text read) (condensed).

Pillar name: "Monitor and detect threats". Pattern name: "Defend against indirect prompt injection attacks".

## Context and problem

- Copilots and agentic assistants are part of enterprise workflows. They process untrusted content from emails, documents, websites, and plugins.
- In indirect prompt injection, an attacker puts instructions in third-party content. The AI reads them as legitimate commands. Results: unauthorized actions, data breaches, loss of system integrity.
- The AI cannot tell user input from external content, so traditional input validation is not enough.

## Solution: defense in depth

Layer probabilistic and deterministic mitigations:
- Prompt shields: analyze and sanitize incoming prompts to detect injection attempts.
- Spotlighting: data marking and metaprompting to isolate and neutralize external content in prompts.
- Plan drift detection: watch multi-step reasoning for departures from the intended task flow.
- Critic agents: audit inputs and outputs in real time, especially in multi-agent systems.
- Tool chain analysis: assess and block risky sequences of tool runs.
- Security guardrails: final-layer protections inside skills that catch bypassed threats.
- Information flow control (IFC): policy-based isolation of untrusted content using metadata and quarantined inference environments.
- Least privilege: only the minimal, short-lived privileges needed.
- Short-lived privileges: grant when needed and remove after each use.
- Human in the loop: the last line of defense is to verify risky actions with the user.

## Guidance table

- Assume indirect prompt injection will happen: design for the expectation that some attacks succeed.
- Integrate early: evaluate injection risk during UX design, prompt engineering, and architecture.
- Use multiple layers: no single solution is sufficient. Links: Prompt Shields announcement, the Spotlighting paper (arXiv 2403.14720).
- Isolate untrusted content: use IFC so untrusted data cannot influence critical inference or planning. Link: "Securing AI agents with information flow control" (arXiv 2505.23643).
- Monitor continuously: plan drift detection and critic agents.
- Tailor to context: pick mitigations by product type, threat vector, and user interaction model. Link: Microsoft's MCP prompt-injection post.

## Outcomes

- Benefits listed: better security posture, user trust, resilience to new threats, containment of impact, compliance and governance support, operational continuity. Microsoft says layered defenses "significantly reduce" the chance of success. No measurements are given.
- Trade-offs listed: complexity across teams; performance overhead (runtime monitoring, quarantined inference); false positives from probabilistic defenses (prompt shields, plan drift detection) that may block legitimate actions; ongoing resource investment; no universal solution.

## Key success factors

- Defense-in-depth mindset. Threat modeling in the UX, prompt engineering, and architecture phases. Design assuming injection is inevitable. Isolate untrusted content (IFC, spotlighting, data marking). Continuous runtime monitoring. Tailor defenses to context. Use community and research. Use policy-based controls such as Prompt Shields and IFC.

## Additional resources

- OWASP Top Ten for LLMs (LLM01 Prompt Injection) and Microsoft Defender Prompt Shields.
