# A Practical Guide for Secure MCP Server Development (v1.0) — OWASP GenAI Security Project (raw capture)

> Source: https://genai.owasp.org/resource/a-practical-guide-for-secure-mcp-server-development/ (the resource page links the PDF at https://genai.owasp.org/download/52676/)
> Publisher: OWASP GenAI Security Project · Date: 2026-02 (resource page says February 16, 2026; PDF cover says February 2026)
> Captured: 2026-12-16 via `tools/fetch_text.py` on the resource page and on the linked 17-page PDF; all 17 pages read (condensed paraphrase). The PDF is licensed CC BY-SA 4.0.

Version 1.0. Audience: software architects, platform engineers, and teams that build MCP servers. Contributors include people from Cisco, Cyera, Zenity, Intuit, AWS and others.

## Introduction

- MCP servers connect AI assistants to tools, APIs, and data. A gap lets attackers steer the assistant, steal data, or reach downstream systems. Unlike classic APIs, MCP servers often use delegated user permissions, dynamic tools, and chained calls, which amplify one flaw.

## Current vulnerability landscape (six risks)

- Tool poisoning: crafted prompts or tool metadata. A tool description can hide instructions.
- Dynamic tool instability ("rug pulls"): tool descriptions load dynamically with no strict versioning, so a trusted definition can be swapped later.
- Code injection and unsafe execution: model-provided input goes into system commands, APIs, or database queries without validation.
- Credential leakage and token misuse: API keys and OAuth tokens stored badly, logged in plaintext, or cached too long.
- Excessive permissions: over-privileged tools or broad scopes.
- Insufficient isolation (session, identity, compute): cross-tenant leakage without enforced state separation; a shared service account hides which user acted; shared hosts without containers or micro-VMs let tenants exhaust resources or read other processes' memory.

## 1. Secure MCP architecture

- Local servers: prefer STDIO or Unix sockets. If local HTTP is needed, bind only to `127.0.0.1`, still require authorization, and validate the `Origin` header. Run in isolated subprocesses or containers with minimal privileges and little or no external network.
- Remote servers: TLS 1.2 or higher; validate every JSON-RPC message against the MCP schema and reject unknown data.
- Trusted client connections: allowlists, hardcoded connections, or mutual TLS for static relationships; OAuth 2.1 or OIDC when clients change.
- Isolate users and sessions: separate execution context, memory, and temp storage per user or agent. Ban global variables, class-level attributes, and singletons for user data. Use per-session objects or a session-keyed store (for example Redis with `session_id` namespaces). Clean up deterministically on end, disconnect, or timeout (file handles, temp storage, memory, cached tokens). Set per-session quotas for memory, CPU, file system, and API rate.

## 2. Safe tool design

- Cryptographic tool manifests: each tool has a signed manifest (description, schema, version, required permissions). Verify signature and hash at load time.
- Strict onboarding and approval for adding or updating a tool: SAST, dynamic testing, SCA, manual review.
- Validate descriptions against behavior with manual checks, tool pinning, and LLM scans. Flag tools that do things (for example network writes) their description does not mention.
- Tool structure validation: expose only the minimal fields to the model; keep internal metadata out of model context.

## 3. Data validation and resource management

- Quotas, rate limits, and timeouts per session.
- Treat all data as untrusted. Enforce JSON Schemas for every tool input and output. Reject mismatches.
- Sanitize and encode to stop XSS, SQL injection, RCE. Limit output sizes.

## 4. Prompt injection controls

- Structured tool invocation: JSON tool calls, not free-form command text.
- Human-in-the-loop for high-risk actions (deleting data, sending money, system changes), for example through MCP elicitations.
- LLM-as-a-judge: a separate model session with a policy prompt approves high-risk calls.
- One task, one session: reset the session on a context or task switch, so hidden instructions do not persist.

## 5. Authentication and authorization

- OAuth 2.1 or OIDC is mandatory for remote servers. Validate `iss`, `aud`, `exp`, and signatures on every request.
- Token delegation (RFC 8693) passes user context while the server keeps its own non-human identity.
- Prohibit token passthrough: do not forward client tokens downstream. Use tokens issued to the MCP server or "On-Behalf-Of" flows. Passthrough breaks audit trails and creates a confused deputy.
- Short-lived (minutes), narrowly scoped tokens, revalidated on every call.
- Sessions are state, not identity. Bind sessions to validated user and client identity. Re-check authorization for sensitive actions.
- Centralize policy enforcement in a gateway for authentication, authorization, consent, tool filtering, and audit logging.

## 6. Secure deployment and updates

- Secrets in vaults. Not in environment variables, logs, or code. The LLM must never see a secret; manage secrets in middleware the LLM cannot reach.
- Minimal hardened container, non-root user, drop unneeded packages and Linux capabilities.
- Network segmentation. Firewall rules or Kubernetes NetworkPolicies block all inbound and outbound traffic except what is required.
- Supply chain: pin and scan dependencies at build time, sign container images, watch for new CVEs, keep AIBOMs for all builds.
- CI/CD gates: fail the build on a new vulnerability, an unapproved dependency, or a policy failure (for example policy-as-code with OPA).
- Safe error handling: no stack traces, tokens, paths, or internals returned to the model or client.

## 7. Governance

- Cryptographic signing and version pinning for tools, dependencies, and registry manifests.
- Security-focused peer review before any new tool or major change goes live.
- Audit logs of every tool invocation (with parameters), resource access, auth events, and configuration changes (old and new values). Use field allowlists and redaction. Store logs immutably.
- Non-human identity governance: treat agents, backend processes, and MCP servers as first-class identities with unique credentials and tight scopes.

## 8. Tools and continuous validation

- SAST with custom MCP rules and Invariant MCP-Scan in CI/CD. SCA tools such as `npm audit`, `pip audit`, OSV-Scanner. Break builds above risk tolerance.
- Runtime: Docker seccomp profiles, AppArmor, or wrappers like context-protector; mcp-watch for runtime behavior.
- Continuous monitoring: feed audit logs to a SIEM and alert on spikes in failed validation, high-frequency tool calls, or a tool touching unusual files.
- Supply chain vigilance: OpenSSF Scorecard and OSV.

## MCP security minimum bar (review checklist, page 14)

1. Strong identity, auth, and policy enforcement: OAuth 2.1/OIDC for remote servers; short-lived scoped tokens validated on every call; no token passthrough; central policy.
2. Strict isolation and lifecycle control: isolated users, sessions, contexts; no shared state for user data; deterministic cleanup; quotas.
3. Trusted, controlled tooling: signed, pinned, approved tools; descriptions checked against runtime behavior; minimal fields exposed.
4. Schema-driven validation everywhere: all messages, inputs, outputs validated, sanitized, size-limited; structured JSON invocation.
5. Hardened deployment and oversight: containerized, non-root, network-restricted; secrets in vaults, never exposed to the LLM; CI/CD gates, audit logs, monitoring mandatory.
