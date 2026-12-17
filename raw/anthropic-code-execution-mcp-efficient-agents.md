# Code execution with MCP: Building more efficient agents — Anthropic Engineering (raw capture)

> Source: https://www.anthropic.com/engineering/code-execution-with-mcp (fetched URL redirected to https://www.anthropic.com/research/code-execution-with-mcp)
> Publisher: Anthropic Engineering · Date: 2025-11-04 (authors Adam Jones and Conor Kelly)
> Captured: 2026-12-16 via `tools/fetch_text.py` (condensed paraphrase). Read in full.

## Problem
- MCP clients load all tool definitions into the context window up front, and every intermediate tool result passes through the model. With hundreds or thousands of tools, agents process hundreds of thousands of tokens before they read the request.
- Example: moving a meeting transcript from Google Drive to Salesforce (`gdrive.getDocument`, then `salesforce.updateRecord`) sends the transcript through the model twice. For a 2-hour sales meeting that adds about 50,000 tokens. Large documents can exceed the context limit, and copying through the model invites mistakes.

## Approach: present MCP servers as code APIs
- Generate a file tree of tools (`servers/google-drive/getDocument.ts`, `servers/salesforce/updateRecord.ts`, with an `index.ts` per server). Each file wraps `callMCPTool<T>('google_drive__get_document', input)`. The agent lists `./servers/`, reads only the tool files it needs, and writes code that calls them.
- Anthropic reports token use for the example falls from 150,000 to 2,000, a 98.7% saving. Cloudflare published similar findings under the name "Code Mode".

## Benefits
- Progressive disclosure: read definitions on demand, or add a `search_tools` tool with a detail-level parameter (name only; name and description; full schema).
- Context-efficient results: filter a 10,000-row sheet in code and show the agent 5 rows. Loops, conditionals, and error handling run in code (example: poll Slack for "deployment complete" with a 5-second sleep).
- Privacy: intermediate results stay in the execution environment unless logged or returned. The MCP client can tokenize PII (for example `[EMAIL_1]`, `[PHONE_1]`, `[NAME_1]`) before data reaches the model and untokenize it when sent to another tool, so real values flow between systems without entering the model. This also supports deterministic rules about where data may flow.
- State and skills: agents write files (`./workspace/leads.csv`) and save reusable functions (`./skills/save-sheet-as-csv.ts`). Adding a `SKILL.md` turns saved code into a skill.

## Caveat
- Running agent-written code needs a secure execution environment: sandboxing, resource limits, and monitoring. These add operational and security overhead that direct tool calls avoid. Weigh them against lower token cost, latency, and better tool composition.
