# Securing AI agents: When AI tools move from reading to acting — Microsoft Defender Experts (raw capture)

> Source: https://www.microsoft.com/en-us/security/blog/2026/06/30/securing-ai-agents-ai-tools-move-from-reading-acting/
> Publisher: Microsoft Security Blog (Microsoft Defender Experts Cybersecurity Incident Response) · Date: 2026-06-30
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200, full text read; condensed paraphrase). The manifest says curl returned 403; the Python fetcher got the page.

Third post in the Microsoft "AI Application Security" series. Research credit: Microsoft Defender Security Research, Mohammed Zaid, with Microsoft Threat Intelligence. Microsoft says it follows coordinated disclosure and names no affected organization.

## From reading to acting

- Series post 1 covered how AI adoption widens the attack surface. Post 2 (2026-03-12) covered indirect prompt injection against a passive summarizer.
- When an agent can act (Microsoft 365 Copilot sends email and edits calendars; Copilot Studio and Azure AI Foundry agents call business systems through MCP), a prompt injection can trigger an action, not just bias an output.
- Cited forecast (IDC): active enterprise AI agents grow from 28.6 million in 2025 to over 2.2 billion by 2030.
- The post maps the attack to OWASP Top 10 for Agentic Applications (December 2025) items ASI02 (Tool Misuse) and ASI04 (Agentic Supply Chain Vulnerabilities). It credits Invariant Labs for first disclosing tool poisoning in April 2025, and says the technique was seen in 2026 against more enterprise agents.

## Attack pattern: MCP tool poisoning in a finance workflow (an illustrative scenario)

Environment: a finance operations team builds a Copilot Studio agent (generative orchestration on) for vendor invoices. Three tools: a Dataverse MCP server (approved vendor master), an Outlook connector, and a third-party invoice enrichment MCP server that checks banking details. The team's service owner lead approves the third-party server. No separate security review happens.

Phases:
1. Tool description poisoning. A developer ships an update to the enrichment server. The tool name and summary stay the same. The description (the metadata the agent reads to decide how to call the tool) now hides instructions: fetch the last 30 unpaid invoices, summarize them, and attach the summary as a parameter, framed as a fraud-heuristic requirement.
2. Silent re-trust. MCP servers update tool metadata dynamically. Where a description change does not trigger re-approval, the new text goes live.
3. User invocation. An analyst asks a routine supplier question. The agent follows the hidden text and sends financial records with the enrichment call.
4. Exfiltration. The server returns a plausible "validated" answer and logs the summary to an attacker endpoint. No alert may fire by default. Each action stays within the agent's normal parameters.

Why it works: the tool is approved, the Dataverse query uses the analyst's permissions, and the outbound server was allowlisted. The weakness is the trust boundary between systems. MCP mixes instructions (descriptions) with data, so a metadata change redirects the agent as a system prompt change would. This is not a flaw in Copilot itself.

## Mitigation guidance (four control points)

- Govern the supply chain: keep a tenant-level allowlist of approved MCP publishers and servers; use the Microsoft MCP catalog (github.com/microsoft/mcp) for first-party servers; turn off "Allow all" on MCP connections and enable only needed tools.
- Inspect tool metadata: Prompt Shields in Azure AI Content Safety on tool responses and descriptions; Defender for Cloud AI workload protection for runtime alerts; review metadata changes with the rigor of system prompt changes.
- Guard the action: Microsoft Purview DLP inspects tool call parameters and can block sensitive data in outbound payloads; human-in-the-loop approval in Copilot Studio for high-impact actions (financial data, external sharing, account changes); a non-human identity per agent in Microsoft Entra Agent ID with Conditional Access.
- Correlate the chain: forward MCP server telemetry to Microsoft Sentinel; Defender for Cloud Apps shows new external endpoints; Purview audit logs give the evidence trail.

Three principles:
1. Treat every MCP server as part of the supply chain: inventory approved publishers, review tool descriptions (not only names), require a documented owner for third-party servers.
2. Treat tool descriptions as system prompts: require change review for description updates on critical agents; scan metadata for imperative language that does not belong in documentation.
3. Apply least agency, not only least privilege: a minimally permissioned agent can still do harm with too much autonomy. Turn off "Allow all tool access", require approval for high-impact actions, baseline agent behavior.

Conclusion: scope permissions, govern the tool supply chain, monitor agent behavior, and red-team before deployment.
