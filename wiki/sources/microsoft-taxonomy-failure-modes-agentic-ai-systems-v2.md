---
title: Taxonomy of Failure Modes in Agentic AI Systems v2.0
type: source
created: 2026-12-16
updated: 2026-12-16
author: Microsoft AI Red Team
date: 2026-04
source_url: https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/bade/documents/products-and-services/en-us/security/Taxonomy-of-Failure-Modes-in-Agentic-AI-Systems-v2-0.pdf
source_path: raw/microsoft-taxonomy-failure-modes-agentic-ai-systems-v2.md
source_id: S137
publisher: Microsoft AI Red Team
evidence: vendor-claim
edition: v2.0 (April 2026)
tags: [agents, taxonomy, red-teaming, mcp, supply-chain, prompt-injection]
---

# Taxonomy of Failure Modes in Agentic AI Systems v2.0

> A 16-page Microsoft AI Red Team whitepaper that lists failure modes of AI agents, adds 7 new ones in v2.0, and gives 5 new mitigation families.

## Summary

Microsoft's AI Red Team (AIRT) sorts agent failures on two axes: novel or existing, and safety or security. Version 2.0 keeps the v1.0 structure from April 2025. It adds seven security failure modes that AIRT says came from 12 months of red-team engagements. The paper also adds five mitigation families and a cross-reference to OWASP, CSA, MITRE, NIST, and CoSAI work. Microsoft reports the engagement patterns but shows no counts or method, so the evidence label is `vendor-claim`. The mitigation lists are design guidance, not tested results.

## Key points

- Seven new failure modes (sections 4.3 to 4.9): agentic supply chain compromise, goal hijacking, inter-agent trust escalation, Computer Use Agent (CUA) visual attack, session context contamination, MCP/plugin abuse, and capability/architecture disclosure.
- Agentic supply chain compromise: a bad plugin, MCP server, or tool description can change agent behavior with natural-language instructions and no code change.
- Capability disclosure acts as a pivot. An agent that lists its tools and command aliases helps an attacker forge a valid consent token and bypass human approval.
- Five new mitigation families (section 5.2 to 5.6): supply-chain security for agent components, zero-trust inter-agent architecture, consent architecture hardening, adversarial session hardening, and disclosure-resistant prompting with output filtering.
- AIRT says failure modes rarely occur alone, and compound attack chains are the norm.
- Model-level evaluation alone will not find zero-click human-in-the-loop bypass chains or trust escalation. They need system-level, multi-step tests (section 8).

## Practical takeaways

- Treat plugins, MCP servers, prompt templates, and tool descriptions as dependencies. Add them to your SBOM, and pin their versions. Review "patch" bumps of tool descriptions, because wording changes behavior.
- Before you install an MCP server or plugin, require a signature or provenance check. Scan its tool descriptions for hidden instructions.
- Do not let the agent decide when to ask a human. Make the approval step deterministic code outside the model.
- Show approval prompts built from the real tool calls, not from the agent's own summary. List every sub-action of a multi-step request.
- Tier approvals by reversibility and blast radius. Alert on unusual volumes of approval requests.
- Give each agent its own credential. Do not let an orchestrator raise a sub-agent's privileges because the sub-agent says it has a role.
- Tag where each piece of context came from. After external content enters the context, limit which high-risk tools the agent can call.
- Keep tool names and schemas out of the system prompt where you can, and filter outbound content for them.
- Use the failure-mode list as a design-review checklist. For each category, write down the control that detects or prevents it.

## Entities

[[microsoft]] · [[owasp-agentic-top-10]] · [[mitre-atlas]] · [[nist]]

## Concepts

[[coding-agent-security]] · [[ai-red-teaming]] · [[mcp-security]] · [[prompt-injection]] · [[prompt-injection-defenses]] · [[agent-permissions-and-approvals]] · [[agent-identity-and-credentials]] · [[software-supply-chain-security]] · [[sbom]] · [[threat-modeling]]

## Notable claims & data

- Microsoft reports that 99 MCP-related CVEs were published in 2025.
- Microsoft reports that an audit of the OpenClaw framework found 512 vulnerabilities (8 critical), 1,800+ instances leaking API keys in week one, and 336 malicious plugins on the ClawHub marketplace. The audit is not cited in the paper.
- AIRT says it reproduced a CUA visual attack in testing: an ad that mimicked an "Approve" button made the agent click into an attacker flow.
- Microsoft says goal hijacking has been seen in the wild as product recommendation poisoning.
- v1.0 had 27 failure modes in four groups (4 + 6 + 7 + 10), per the change log.

## Connections

- Extends [[microsoft-defend-against-indirect-prompt-injection-attacks]] and [[microsoft-protecting-against-indirect-prompt-injection-attacks-mcp]] with a full failure-mode list.
- The MCP/plugin abuse entry matches [[arxiv-mcptox-benchmark-tool-poisoning-attack-real-world]], which measures tool poisoning on real MCP servers.
- The supply-chain and session-contamination entries relate to [[arxiv-gitinject-real-world-prompt-injection-attacks-ai]] and [[openai-self-replicating-prompt-injections-exist]].
