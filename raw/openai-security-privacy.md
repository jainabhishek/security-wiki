# Security & Privacy (Plugins) — OpenAI Developers (raw capture)

> Source: https://developers.openai.com/plugins/guides/security-privacy
> Publisher: OpenAI Developers (plugin docs) · Date: undated (live docs)
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200, full page text read; navigation menus skipped) (condensed).

## Principles

- Plugin tools can access user data, third-party APIs, and write actions. Treat every MCP server and UI component as production software.
  - Least privilege: request only the scopes, storage access, and network permissions you need.
  - Explicit user consent: users must understand when they link accounts or grant write access. Use the host's confirmation prompts for destructive actions.
  - Defense in depth: assume prompt injection and malicious inputs reach your server. Check every input and keep audit logs.

## Data handling

- Structured content: include only data needed for the current prompt. Keep secrets and tokens out of component props.
- Storage: decide how long you keep user data, publish a retention policy, and honor deletion requests.
- Logging: redact PII before writing logs. Store correlation IDs. Avoid raw prompt text unless needed.
- Input schemas: limit data collection by default. Fields must relate directly to the tool's stated purpose. Do not ask for the full conversation history, raw transcripts, or broad context "just in case". Do not ask for accumulated context or prior-turn arrays. A brief task-specific user-intent field is allowed when it clearly helps.
- Response payloads: return only data relevant to the request. Leave out diagnostic or telemetry identifiers (session IDs, trace IDs, request IDs, timestamps, logging metadata) unless strictly needed.
- Chat-context boundaries: the MCP server must not pull, rebuild, or infer the full chat log. It works only on snippets and resources the client or model sends.
- Location: use the coarse location the system shares. Do not ask for precise location (GPS, addresses) or raw location fields in the input schema. Get location through a controlled side channel (environment metadata or a referenced resource) so policy and consent apply.

## Prompt injection and write actions

- Custom MCP servers give full MCP access, including write tools. Mitigate by:
  - Reviewing tool descriptions regularly to discourage misuse (example: "Do not use to delete records").
  - Validating all inputs server-side, even if the model supplied them.
  - Requiring human confirmation for irreversible operations.
- Share your best injection-test prompts with the QA team.

## Network access

- Widgets run in an isolated iframe with a strict Content Security Policy (CSP). They cannot use privileged browser APIs (`window.alert`, `window.prompt`, `window.confirm`, `navigator.clipboard`). CSP controls `fetch` requests. Nested frames are off by default. Enable specific origins in `_meta.ui.csp.frameDomains`. Plugins may embed pages from the MCP server's own registrable domain.
- Embedded pages use their own CSP. The widget `connectDomains` and `resourceDomains` allowlists do not restrict requests made inside the embedded page. Keep iframe origins specific and include embedded experiences in the security review.
- For remote MCP apps registered with ChatGPT, widget origins derive from the exact MCP server URL. When the widget origin changes, update API CORS allowlists and the `frame-ancestors` policies of embedded pages. Browser storage under the old origin is not available at the new origin.
- Server-side code has no network limits beyond your host. Use TLS verification, retries, and timeouts on outbound calls.

## Authentication and authorization

- Use OAuth 2.1 authorization-code flows for external accounts. Prefer Client ID Metadata Documents (CIMD) when the authorization server supports them and the builder chooses it. Use `none` for public-client token exchange, or `private_key_jwt` when the server requires client authentication. Support DCR when the builder chooses it or CIMD is not available.
- Verify and enforce scopes on every tool call. Return `401` for expired or malformed tokens.
- For built-in identity, do not store long-lived secrets. Use the provided auth context.

## Operational readiness

- Run security reviews before launch, especially for regulated data.
- Monitor for anomalous traffic. Alert on repeated errors or failed authentication.
- Keep dependencies, libraries, and build tooling patched to reduce supply-chain risk.
