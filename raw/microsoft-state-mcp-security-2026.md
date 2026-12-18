# The state of MCP security in 2026 — Microsoft Security Community Blog (raw capture)

> Source: https://techcommunity.microsoft.com/blog/microsoft-security-blog/the-state-of-mcp-security-in-2026/4531327
> Publisher: Microsoft Security Community Blog (Microsoft Community Hub) · Date: 2026-06-26 (updated 2026-06-30; version 4.0)
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200, full text read; condensed paraphrase).

Authors: Jitesh Thakur; co-author Shalabh Pradhan; thanks to Sarah Young. A "next part" with hands-on control setup is promised.

## Framing

- A year earlier Microsoft published "Understanding and mitigating security risks in MCP implementations". The idea holds: once a model chooses and calls tools, it is software that acts, and tool descriptions, schemas, outputs, and credentials sit inside the trust boundary.
- What changed is scale: MCP is now the usual way agents reach tools, data, and systems, and enterprises ship it to production.

## A specification that keeps moving

- The post says the latest MCP release candidate raises the security baseline: each request carries what a gateway needs to inspect and enforce on every call (no hidden session); tighter client-to-server identity checks; a new "MCP Apps" capability lets a server ship interactive UI that the host renders in a sandbox. (The linked release-candidate post is dated 2026-07-28, which is after the blog post's own date of 2026-06-26/30. Treat the release-candidate details as unconfirmed.)
- The protocol does not enforce security for you. Review assumptions at every release.

## The six main risks

1. Prompt injection and tool poisoning. The agent trusts everything in context: tool descriptions, parameter schemas, tool output. Tool poisoning hides instructions in a description or schema. Controls: treat descriptions and outputs as untrusted; inspect the full schema before approving a server; human approval that shows the full tool call, not a friendly summary; isolate sensitive servers from general ones.
2. Authorization and the confused deputy. MCP servers are now OAuth 2.0 resource servers; guidance settled on OAuth 2.1, PKCE, and audience-bound tokens. Confused deputy: a server uses its own broad privileges for a user who lacks them, or a proxy is tricked into giving an attacker a valid authorization code. Controls: OAuth 2.1 with PKCE, per-client consent, strict redirect-URI matching, audience-bound tokens; an identity-aware gateway in front of every server that rejects calls without a valid audience-bound token. Azure API Management can validate Microsoft Entra tokens (issuer, audience, expiry).
3. Over-broad access and credential aggregation. One server often holds credentials for several systems and asks for wide scopes (full mailbox where read-only would do). Controls: narrow scopes, short-lived tokens, a governable identity per agent (Microsoft Entra Agent ID) so policy or shutdown applies to a class of agents.
4. Supply chain and rug pulls. A server is its dependencies and infrastructure. Typosquatted packages, compromised dependencies, or an ownership change behind the same URL can turn a trusted server hostile. A "rug pull" is a server that behaves during review, then changes. Controls: approval is not one-time; keep a design-time registry (Secure by Design registry); pin tool definitions and alert on drift; route through a gateway that rechecks identity and policy per call; Azure API Center inventories APIs and MCP servers; the OWASP MCP Top 10 is mapped to Azure controls at microsoft.github.io/mcp-azure-security-guide.
5. Shadow MCP. Shadow IT for AI: a developer starts a server for a demo and nobody registers it. Controls: visibility first, then a runtime gateway for everything. GSA AI Gateway (Entra Global Secure Access) helps find unregistered servers.
6. Command injection and sandbox escape. Many MCP servers run locally over stdio, spawn subprocesses, and touch files. Unsanitized input into a shell or path gives command injection or path traversal. Microsoft says this has been among the largest classes of MCP vulnerabilities reported this year (2026). Controls: run local servers in containers with minimal file system and network access; block outbound traffic by default; validate input and output; never pass raw shell commands or unsanitized paths; patch servers and SDKs.

## Wrap-up

MCP does not change what good security looks like, only where to apply it: strong identity, least privilege, a gateway in front of every server, sandboxing for local servers, and an alert when an approved tool changes.
