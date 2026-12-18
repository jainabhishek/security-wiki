---
title: A Practical Guide for Secure MCP Server Development
type: source
created: 2026-12-16
updated: 2026-12-16
author: OWASP GenAI Security Project (contributors from Cisco, Cyera, Zenity, and others)
date: 2026-02-16
source_url: https://genai.owasp.org/resource/a-practical-guide-for-secure-mcp-server-development/
source_path: raw/owasp-practical-guide-secure-mcp-server-development.md
source_id: S112
publisher: OWASP GenAI Security Project
evidence: community-guide
edition: Version 1.0, February 2026
models: []
as_of:
status:
superseded_by: []
tags: [mcp, owasp, secure-development, oauth, checklist]
---

# A Practical Guide for Secure MCP Server Development

> A 17-page OWASP guide for teams that build MCP servers, with six risks, eight control areas, and a five-part "minimum bar" review checklist.

## Summary

The guide tells teams that build MCP servers how to secure them from architecture to deployment. It names six risks: tool poisoning, rug pulls, code injection, credential leakage, excessive permissions, and weak isolation of sessions, identity, and compute. It then gives eight control areas and a checklist.

OWASP is a community standards body. The guide is a community-written practice document, not a formal standard, so the label `standard` follows the wiki's "government or standards body guidance" rule loosely. Treat it as practice guidance. The capture used the linked PDF (all 17 pages), not only the resource page.

## Key points

- Prefer STDIO or Unix sockets for local servers. If local HTTP is needed, bind to `127.0.0.1`, require authorization, and validate `Origin`.
- Remote servers: TLS 1.2 or higher, OAuth 2.1 or OIDC, validate `iss`, `aud`, `exp`, and signature on every request.
- "Prohibit token passthrough": do not forward client tokens to downstream APIs. Use tokens issued to the server or On-Behalf-Of flows.
- Token lifetime: minutes. Scopes: narrow.
- Each tool has a signed manifest (description, schema, version, permissions). Verify it at load time.
- Check that a tool's description matches its behavior. Flag undeclared actions such as network writes.
- One task, one session: reset sessions on a task switch.
- Never let the LLM see a secret.
- Run the server in a non-root container with a network policy that blocks all traffic except what is needed.
- Scanning tools named: Invariant MCP-Scan, OSV-Scanner, `npm audit`, `pip audit`, OpenSSF Scorecard, mcp-watch, context-protector.

## Practical takeaways

1. Use the five-part minimum bar (identity, isolation, tooling, validation, deployment) as your pull request review checklist for any MCP server you build.
2. Reject token passthrough in code review. Require On-Behalf-Of or token exchange.
3. Set access token lifetime to minutes. Validate `aud` on every request.
4. Define a JSON Schema for each tool input and output. Reject any message that does not match.
5. Run each MCP server as a non-root container. Add a Kubernetes NetworkPolicy that allows only the needed egress.
6. Keep secrets in a vault. Inject them in middleware the model cannot read.
7. Add SAST, SCA (`osv-scanner`), and an MCP scanner to CI. Fail the build on new findings.
8. Log every tool call with its parameters to a SIEM. Alert on bursts of failed validation or unusual file access.
9. Require a security peer review for any new tool or change to a tool description.

## Entities

[[owasp]], [[openssf-scorecard]], [[osv]]

## Concepts

[[mcp-security]], [[prompt-injection-defenses]], [[agent-identity-and-credentials]], [[secrets-management]], [[ci-cd-security]], [[sbom]], [[software-supply-chain-security]], [[secure-coding]]

## Notable claims & data

- Version 1.0 is dated February 2026. The resource page shows February 16, 2026.
- The guide cites no measured data. It is a practice list.

## Connections

[[owasp-mcp-security-cheat-sheet]] is the shorter cheat sheet for the same topic, aimed at MCP users. [[microsoft-state-mcp-security-2026]] gives matching risks and Azure controls. [[microsoft-securing-ai-agents-when-ai-tools-move]] shows a tool poisoning attack that checks 2 and 3 above would address. [[openai-mcp-servers]] gives the client-side view.
