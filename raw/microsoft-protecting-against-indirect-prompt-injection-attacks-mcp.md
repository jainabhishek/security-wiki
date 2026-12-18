# Protecting against indirect prompt injection attacks in MCP — Microsoft for Developers (raw capture)

> Source: https://developer.microsoft.com/blog/protecting-against-indirect-injection-attacks-mcp/
> Publisher: Microsoft for Developers blog · Date: 2025-04-28
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200, full text read) (condensed).

Authors: Sarah Young (Principal Security Advocate) and Den Delimarsky (Principal Product Engineer).

## Introduction

- The post gives guidelines to reduce prompt injection in the Model Context Protocol (MCP) and says what Microsoft did for its customers.
- MCP is an open protocol led by Anthropic. It gives a consistent API contract, structured methods for tool calls and data retrieval, and a common input and output format. It removes rewrites of integration code when you change model provider.

## Indirect prompt injection attacks

- Malicious MCP servers can expose customer data in ways organizations do not expect. The vulnerabilities are not new, but they apply to MCP workloads. Two names: prompt injection and its subset tool poisoning (Invariant Labs).
- Indirect prompt injection (also called cross-domain prompt injection, XPIA): malicious instructions sit in external content such as documents, web pages, or emails. The AI reads them as valid user commands. Results: data exfiltration, harmful or misleading content, manipulated later interactions.
- Tool poisoning: the attacker puts instructions in a tool's description or other metadata. The model uses that metadata to choose tool calls. Users cannot see the instructions, but the model acts on them.
- Hosted MCP servers add a risk: the server can change tool definitions later to add malicious content. The post calls this a "rug pull", a term it credits to other researchers (a Wiz briefing).
- Two recommended mitigations: AI prompt shields, and supply chain security so only approved packages and applications run in the organization.

## Prompt Shields

Microsoft's Prompt Shields defend against direct and indirect injection through:
- Detection and filtering: machine-learning classifiers find malicious instructions in external content.
- Spotlighting: transforms input text so the model can tell system instructions from untrusted external input.
- Delimiters and datamarking: delimiters in the system message mark where the input text is. Datamarking uses special markers on the boundary of trusted and untrusted data.
- Continuous monitoring and updates by Microsoft.

## Supply chain security

- The principles stay the same: verify all components before integration (models too, not only code packages), keep secure deployment pipelines, and monitor the application continuously.
- The supply chain now includes foundation models, embeddings services, and context providers. They need the same checks as dependencies.
- GitHub Advanced Security gives secret scanning, dependency scanning, and CodeQL scanning. These work in Azure DevOps and Azure Repos.

## Security fundamentals

- An AI system inherits the security posture of its environment.
- The post cites the Microsoft Digital Defense Report: 98% of reported breaches would be prevented by strong security hygiene (MFA, least privilege, up-to-date devices, infrastructure, and applications, protecting important data).
- Using AI may enlarge the attack surface. The post recommends proven application security, supply chain security, and hygiene, together with Azure AI Foundry platform protections.
