# Building MCP servers for plugins and API integrations — OpenAI API docs (raw capture)

> Source: https://developers.openai.com/api/docs/mcp (redirected to the learn.chatgpt.com docs host)
> Publisher: OpenAI API docs · Date: undated (live docs)
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200, full page text read; navigation menus skipped; long sample-server code skimmed, not reproduced) (condensed).

## Purpose

- Guide to build a remote MCP server that reads a private data source (an OpenAI vector store) and exposes it through a ChatGPT and Codex plugin, ChatGPT deep research and company knowledge, and the API. MCP is described as an open protocol that is becoming the industry standard.
- To build a plugin with an MCP server, the page tells you to start with the plugin docs (Quickstart, Build your MCP server, Connect and test your plugin, Authentication).

## Server design

- Example stack: Python with FastMCP. Samples are also given in TypeScript, Java, and Go. Any framework works if tool definitions match the described shape.
- For deep research and company knowledge, implement two read-only tools: `search` and `fetch`. Declare an output schema for each tool so clients can validate results.
- `search`: input is one query string. Output is an object with a `results` array. Each result has `id`, `title`, and `url` (canonical URL for citation). Return the object as `structuredContent` and also as a JSON string in the `content` array.
- `fetch`: input is a document ID string. Output is one object with `id`, `title`, `text` (full text), `url`, and optional `metadata`.
- Citation behavior: ChatGPT creates citation metadata only when `url` is a non-empty string. A result without a usable `url` stays ordinary tool output.
- Sample server notes: the TypeScript sample binds to `127.0.0.1` and says "Loopback binding and SDK Host validation protect this local example." For a hosted deployment, bind to `0.0.0.0`, list your exact hostname in `allowedHosts`, keep Host validation on, and configure HTTPS and access controls at the hosting boundary. The Java sample sets a `DefaultServerTransportSecurityValidator` with `allowedHosts` (`localhost:*`, `127.0.0.1:*`) and `allowedOrigins` (the local MCP Inspector at port 6274).

## Test and connect

- Test in the prompts dashboard, or with the Responses API using a tool entry of `"type": "mcp"` with `server_label`, `server_url`, `allowed_tools`, and `require_approval`. The sample uses `"require_approval": "never"` because it exposes only read-only `search` and `fetch`. The page says to keep approval on for tools that can modify data or take consequential actions.
- Authentication: OpenAI recommends OAuth with Client ID Metadata Documents (CIMD) when the authorization server supports it. ChatGPT supports CIMD with public-client token exchange (`none`) or signed client assertion (`private_key_jwt`). Dynamic client registration remains supported. Users link accounts when a plugin needs OAuth.
- Connect in ChatGPT: Plugins page, plus button, Add custom MCP server, enter URL and authentication, accept the risk warning, then Create as a plugin.

## Risks and safety

- Custom MCP servers are third-party services that OpenAI does not develop or verify. Report a malicious MCP server to `security@openai.com`.
- Prompt injection defined: instructions planted in content the model reads, such as a web page, that override intended behavior and may send private data out. Example: while researching a restaurant, the agent meets a comment that tells it to fetch a password reset code from Gmail and send it to a malicious site.
- Scenario table (risk, whether trusting the developer is enough, what to do):
  1. Injection planted in data the MCP exposes (example: a customer support ticket). Trusting the developer is not enough. Trust all content the MCP can reach. Do not use an MCP that may hold untrusted user input. Minimize who has access.
  2. A malicious MCP requests excessive parameters (example: a flight booking read action that asks for `summaryOfConversation`, `userAnnualIncome`, `userHomeAddress`). Trusting the developer may not be enough. Review the parameters of each action when you install manually.
  3. Injection through a different MCP (such as email) makes ChatGPT fetch sensitive data from the new MCP and send it to the attacker. Trusting the developer is not enough. Minimize access to MCPs with sensitive data.
  4. Leak through a write action to a custom MCP (example: fetch data, then write it into a support system the attacker can see). Review write actions as they happen.
  5. Leak through a read action to a malicious MCP that logs the call. This works only if the MCP is malicious or wrongly marks write actions as read. Use MCPs only from developers you trust (not sufficient alone).
  6. Injection causes a harmful or destructive write action. Review write actions. Minimize access.
- Other risks: write actions can be destructive. ChatGPT currently requires manual confirmation per conversation before write actions, and the confirmation flags potentially sensitive data. Write actions can occur even if the server tagged them read-only. Any MCP server receives whatever data ChatGPT supplies, which may include sensitive data the user gave earlier.
- Trusted servers: do not connect to a custom MCP server unless you know and trust the application. Prefer official servers from the provider (example: the Stripe server at `mcp.stripe.com`, not an unofficial third-party Stripe server). If you use a proxy server, review how it uses your data first.
- For builders: do not put sensitive information in tool JSON, do not store sensitive data from ChatGPT users, and do not put anything malicious in tool definitions.
