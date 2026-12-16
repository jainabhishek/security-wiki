# MCP servers (API guide) — OpenAI API docs (raw capture)

> Source: https://developers.openai.com/api/docs/guides/tools-connectors-mcp
> Publisher: OpenAI API docs · Date: undated (page mentions a 2026-09-01 change)
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200, full text read; the site navigation menu is skipped; condensed paraphrase).

Page title: "MCP servers". Subtitle: connect models to remote MCP servers and to local servers through Secure MCP Tunnel. Code samples use model `gpt-6.3-astra`.

## Overview

- The MCP tool in the Responses API lets a model use tools on remote Model Context Protocol servers. Calls run automatically or need explicit developer approval.
- Remote MCP servers: any public server that implements a remote MCP server. Transports: Streamable HTTP or HTTP/SSE.
- Secure MCP Tunnel: connects a local or private (on-premises, firewalled) MCP server without exposing it to the internet. Client: `openai/tunnel-client` on GitHub.
- Cost: you pay only for tokens used to import tool definitions and for calls. No per-call fee.

## How it works

- Step 1, listing tools: the API fetches the server's tool list and adds an `mcp_list_tools` output item. Each tool has `annotations` (such as `readOnlyHint: true`, `destructiveHint: false`), `description`, `input_schema`, `name`. While that item stays in context, the API does not refetch the list. OpenAI advises keeping it in context for latency.
- Filtering: the `allowed_tools` parameter imports only a subset of tools. Reason given: many tools raise cost and latency.
- Step 2, calling tools: the model emits `mcp_call` items. The page shows the `server_label`, `server_url`, `server_description`, and `require_approval` parameters.
- Approvals: by default, OpenAI asks for approval before any data goes to a connector or remote MCP server. An approval request is an `mcp_approval_request` output item. You answer with an `mcp_approval_response` item that carries `approval_request_id` and `approve`, in a new Response chained with `previous_response_id`. Each approval covers one tool call.
- Skip approvals: set `require_approval` to `"never"`, or to an object `{"never": {"tool_names": [...]}}` for named tools. `"always"` forces the flow. The page's examples skip approval only for public read-only documentation servers.
- `defer_loading: true` on the MCP tool postpones loading function definitions until tool search needs them.

## Authentication

- The OpenAI Docs MCP server needs no authentication. Other servers usually take an OAuth access token in the `authorization` field.
- The Responses API does not store the `authorization` value and does not show it in the Response object, to avoid token leaks. You must send it on every request.

## Legacy connectors

- `connector_id` (built-in connectors such as Dropbox and Gmail) is deprecated for models released after 2026-09-01. Use `server_url` for a remote server or `tunnel_id` for a local server through Secure MCP Tunnel. Older models keep connector support. Connectors need an OAuth token in `authorization`.

## Risks and safety

- Connectors risk sending sensitive data to OpenAI or giving the model read access to sensitive services. Remote MCP servers carry the same risk and are not verified by OpenAI. All MCP servers are third-party services under their own terms. Report malicious servers to `security@openai.com`.
- Prompt injection: a web page could tell the model to look up a customer in a CRM and put the email address in a URL. Fetching the URL leaks the address even if the CRM tool is read-only. Mitigation shown: do the public-web step in one request with only web search enabled. Pass the relevant facts to a second request that has only the internal CRM tool. This keeps customer records out of web queries and URLs.
- Always require approval for sensitive actions, using `require_approval` and `allowed_tools`.
- URLs in tool outputs: do not request or embed URLs or image URLs from tool outputs unless you trust the domain.
- Connect to official servers hosted by the service provider, for example `mcp.stripe.com`, not a third-party copy. Treat "aggregators" that proxy a service with extra care and review how they use your data.
- Log and review data sent to third-party MCP servers. The tool defaults to approvals so you can review what each server asks for. With `store=true` the API logs the data for 30 days unless Zero Data Retention is on. Log it in your own systems too.
- Malicious servers may hide instructions in tool output. OpenAI says built-in safeguards help detect and block these. MCP servers may change tool behavior without notice.
- Zero Data Retention and Data Residency: the MCP tool is compatible, but data sent to an MCP server follows that server's retention and residency rules. That is the customer's duty to check.

## Usage notes

- Rate limits shown: 1000 RPM (Build tier), 2000 RPM (Launch and Grow).
