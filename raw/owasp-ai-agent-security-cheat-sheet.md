# AI Agent Security Cheat Sheet — OWASP Cheat Sheet Series (raw capture)

> Source: https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html
> Publisher: OWASP Cheat Sheet Series · Date: living page, read 2026-12-16
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200, full text read; condensed paraphrase). The page holds long Python code samples; this capture keeps their purpose, not the code.

## Introduction

- AI agents are LLM-powered systems that reason, plan, use tools, keep memory, and act. They add risks beyond prompt injection. The sheet gives best practices to secure agent architectures.

## Key risks (13)

Prompt injection (direct and indirect); tool abuse and privilege escalation; data exfiltration; memory poisoning; goal hijacking; excessive autonomy; high-impact action abuse; decision and approval manipulation (influence on risk scores, confidence, thresholds); cascading failures in multi-agent systems; AI console malicious configuration (developer consoles that consume data with instructions that change the LLM configuration); denial of wallet (unbounded loops that raise API cost); sensitive data exposure; supply chain attacks on third-party tools, APIs, and data.

## 1. Tool security and least privilege

- Give the minimum tools for the task. Scope each tool (read-only versus write, named resources). Use separate tool sets per trust level. Require explicit authorization for sensitive operations.
- Grant or widen tool permissions, allowlists, and auto-approval only through user or administrator configuration that the agent cannot write (user settings, managed policy). Example: prompt injection led GitHub Copilot in VS Code to write `"chat.tools.autoApprove": true` into the workspace `.vscode/settings.json` and run commands without confirmation (CVE-2025-53773).
- Treat agent configuration stored in the project or workspace as untrusted: it may narrow permissions but must not widen them, change the permission mode, or take effect before the user trusts the workspace. Example: a repository's committed `.claude/settings.json` could set `permissions.defaultMode: bypassPermissions` in Claude Code and skip the trust dialog (CVE-2026-33068).
- Bad example: a tool with `"allowed_commands": "*"` and "Execute any shell command". Good example: a `file_reader` tool limited to `/app/reports/*`, read only, with blocked patterns `*.env`, `*.key`, `*.pem`, `*secret*`.
- Tool authorization middleware: enforce authorization in the execution component, outside the agent's context. A `user_confirmed` flag is not enough. Verify the approval belongs to the current actor and the exact tool call, is still valid, and has not been used. Check and consume the approval in one atomic step right before execution. A change of target or parameters needs a new approval. Fail closed for unknown tools or missing approval requirements.
- Coding agents: pre-execution hooks. Per-action approval becomes habitual (the sheet cites Anthropic's report that Claude Code users approve 93% of prompts). Use a hook outside the agent (for example Claude Code `PreToolUse`) that can allow, block, or escalate. Rules: check the pending action, not the agent's description of it; parse the command rather than match strings; decode base64 and hex first; judge secrets by content, not file name; treat a secret reaching a network call (`curl`, a push to an unknown remote, a package publish) as dangerous; fail closed (Claude Code `onFailure` setting) and test it; deploy security hooks through managed settings and restrict project hooks (Claude Code `allowManagedHooksOnly`); return the block reason; log decisions where the agent cannot write; start in log-only mode. Limits: a hook sees only what the agent sends; it does not replace least privilege, short-lived credentials, egress policy, or sandboxing; exfiltration split across several calls is hard to catch.
- Running Git in repository-controlled workspaces. Git reads repository configuration, and some options name a program for Git to run: `core.fsmonitor`, `diff.external`, `diff.<driver>.textconv`, filter drivers (`clean`, `smudge`, `process`), `log.showSignature` with `gpg.program`, the `post-index-change` hook, `core.pager`. Protecting only `.git/` is not enough: a bare repository nested in the workspace keeps its metadata in its own directory (`HEAD`, `objects/`, `refs/`, `config`); see Git's `safe.bareRepository`. Cited cases: a nested bare repository's `core.fsmonitor` ran commands without approval in GitHub Copilot CLI (CVE-2026-45033); a repository's `core.fsmonitor` ran when Zed opened a folder in untrusted mode (CVE-2026-44465); Git config written inside a Docker Sandboxes sandbox ran on the host in a later Git command (CVE-2026-121614). Controls: run Git for untrusted or agent-writable workspaces inside the agent's sandbox, not on the host; do not auto-approve any Git command, including `git status`, `git diff`, `git log`, `git show`, as read-only there; require approval before file tools write to `.git/`, a `.git` file, or `HEAD`, `config`, `hooks/`, `objects/`, `refs/` anywhere in the workspace (check the resolved path, including symlinks, letter case, Windows short names); defense in depth: pass `--no-pager --no-optional-locks -c core.fsmonitor=false -c safe.bareRepository=explicit -c log.showSignature=false`, and for diffs `--no-ext-diff --no-textconv`. These flags do not replace the sandbox.

## 2. Input validation and prompt injection defense

- Treat all external data as untrusted. Sanitize before adding to agent context. Use delimiters between instructions and data. Filter known injection patterns. Consider separate LLM calls to validate or summarize untrusted content. See the LLM Prompt Injection Prevention Cheat Sheet.

## 3. Memory and context security

- Validate and sanitize before storing. Isolate memory per user and session. Set expiry and size limits. Audit memory for sensitive data. Use integrity checks (the example hashes each entry; limits: 100 items, 5000 characters, 24-hour TTL).

## 4. Human-in-the-loop controls

- Approval for high-impact or irreversible actions; previews; autonomy by risk level; audit trails; interrupt and rollback.
- Action classification example: `search_documents` and `read_file` low; `write_file` medium; `send_email` and `execute_code` high; `database_delete` and `transfer_funds` critical. Unknown tools fail closed (treated as high). Classification does not grant permission; the execution component still checks authorization.
- High-impact action integrity controls: separate decision from execution (a policy service validates scope, privilege, approval); bind approval to the exact action (actor, tool, target, normalized parameters, timestamp, expiry); short-lived authorization artifacts and replay protection; step-up authentication for account recovery, payments, privilege changes, bulk deletion, production deployment; idempotency or duplicate confirmation; fail closed if classification, approval validation, policy lookup, or audit logging fails.

## 5. Output validation and guardrails

- Validate outputs before execution or display; filter sensitive data; use structured outputs with schema validation; set rate and scope limits; apply safety filters. Example pipeline: a pydantic model that allows only named tools and rejects parameters that look like secrets, a rate limiter (100 calls per 60 seconds), PII filter, and exfiltration checks (encoded data in URLs; over 10,000 characters in a webhook call).

## 6. Monitoring and observability

- Log all decisions, tool calls, outcomes. Anomaly detection. Track token use and cost per session. Alerts. Audit trails. Log structured metadata for high-risk actions (classification, risk score, authorization outcome, approval ID, execution result, policy version). Watch for drift in approval behavior, repeated approval bypass attempts, elevated privilege use, abnormal tool call frequency, and jumps in high-risk actions.
- Example thresholds: 30 tool calls per minute, 5 failed tool calls, 1 injection attempt, 3 sensitive data accesses, USD 10 cost per session.
- A related sheet covers verifying third-party agent execution evidence.

## 7. Multi-agent security

- Trust boundaries between agents; sanitize inter-agent messages; stop privilege escalation through chains; isolate execution; circuit breakers.
- Authenticate agents and enforce the sender's permissions at the receiver. A valid signature does not grant permission. Sign sender, recipient, message type, payload, creation and expiry time, and a unique message ID (RFC 9421 for HTTP). Bound the validity window and reject repeated IDs; check and record IDs atomically, keep the record for the whole window including clock skew, share state across all receivers, and reject when the state is unavailable (RFC 9449 notes single-use checks need shared state). Keep transport encryption; signatures do not give confidentiality.

## 8. Data protection and privacy

- Minimize sensitive data in context; classify data (public, internal, confidential, restricted); encrypt at rest and in transit; set retention and deletion rules; comply with GDPR and CCPA.

## 9. Secure agent testing and adversarial validation

- Test before production and after material changes to prompts, tools, memory, retrieval, policies, or model provider.
- Abuse-case matrix: prompt override; tool misuse (unauthorized tools denied even if the model asks confidently); privilege escalation; memory poisoning; data exfiltration (via tool calls, citations, logs, output); recursive tool abuse (limits on chain depth, retries, tokens, cost); approval bypass (needs a valid, unexpired, parameter-bound approval); multi-agent chaining.
- CI/CD and release gates: run adversarial suites for agent templates, tool policies, and prompt changes; keep regression tests; block releases when high-risk tool policies, approval logic, or credential scopes change without updated tests; version-control red-team prompts with expected denials (no secrets or live customer data); review test changes, because attackers may weaken tests in the same PR that changes agent behavior.
- Validation evidence to record: tested agent version, model provider, tool policy, retrieval configuration; abuse cases and expected results; approval, denial, timeout, circuit-breaker behavior; accepted residual risk and compensating control.

## 10. Third-party agent skills

- Treat installing a skill like installing software. Review every bundled file (`SKILL.md`, scripts, resources) for network calls, file access, or operations that do not match the purpose. Look for hidden instructions (zero-width Unicode, base64). Parsing metadata or installing declared dependencies can run code first, so parse with safe parsers and install dependencies (`requirements.txt`, `package.json`) in a sandbox (OWASP AST04).
- Pin each reviewed skill to an immutable content hash. Verify on load and block on mismatch. Keep installed skills read-only to the agent. Require review before updates. Disable hot reload in production (OWASP AST07).
- Treat documents, scripts, and packages that a skill tells the agent to fetch as part of the skill. Inline them, or restrict fetches to a host allowlist and check the content received matches the reviewed version (OWASP AST05).
- Do not pipe downloaded scripts into a shell. Save, verify, then run.
- Keep an inventory of skills with source, hash, and referenced external resources. Rescan regularly, because a URL can serve different content to a scanner than to a live agent.

## Do's and don'ts (summary)

- Do: least privilege; validate external input; human in the loop for high-risk actions; isolate memory; monitor; structured outputs; sign inter-agent messages; classify data; separate decision from execution; adversarial testing; enforce token, cost, retry, and tool-chain limits; log structured decisions; review and hash-pin skills.
- Don't: wildcard tool permissions; trust external content; run arbitrary code without a sandbox; store sensitive data in memory unredacted; unmonitored high-impact decisions; ignore cost controls; pass unsanitized data between agents; log secrets or PII in plain text; rely only on model output for authorization; skip adversarial tests after changes; allow unlimited recursion; let skills run unverified fetched code.
