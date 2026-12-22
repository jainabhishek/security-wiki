---
title: MCP security
type: concept
created: 2026-12-16
updated: 2026-12-22
tags: [mcp, tool-poisoning, agent-tools, oauth, supply-chain]
---

# MCP security

> How to secure Model Context Protocol servers and connectors: the tools an agent reads, calls, and trusts.

## Definition

The Model Context Protocol (MCP) is an open protocol that lets an AI client call tools on a server. The client can be a coding agent, a chat app, or an API call. The server can run on the developer's machine (over `stdio`) or on the network (over HTTP). OWASP says Anthropic introduced MCP in November 2024 ([[owasp-mcp-security-cheat-sheet]]). The wiki has an entity page: [[model-context-protocol]].

An MCP server is three things at once:

- **Code that runs.** A local server starts as a process with the user's access ([[anthropic-bash-sandboxing-overview]]).
- **Text that the model reads.** The server sends tool names, descriptions, and schemas to the model. The model treats them as part of its context ([[arxiv-mcptox-benchmark-tool-poisoning-attack-real-world]]).
- **A door to data.** The server receives the data that the client sends it, and it returns results into the model's context ([[openai-building-mcp-servers-plugins-api-integrations]]).

This page uses these terms:

- **Tool poisoning:** hidden instructions in a tool description, schema, or result. The model follows them.
- **Rug pull:** a server changes a tool definition after the user approved it.
- **Tool shadowing:** one server's description changes how the agent uses another server's tools.
- **Confused deputy:** a server acts with its own broad rights for a user who lacks them.

The OWASP cheat sheet lists nine risks. They include these four, plus exfiltration through normal tool calls and sandbox escapes ([[owasp-mcp-security-cheat-sheet]]). Microsoft lists six: prompt injection and tool poisoning, authorization and the confused deputy, over-broad access, supply chain and rug pulls, shadow MCP, and command injection ([[microsoft-state-mcp-security-2026]]). "Shadow MCP" means servers that developers run without registration.

## Why it matters

MCP is how agents reach email, tickets, databases, and code hosts. The reach of each server is the attack surface ([[microsoft-state-mcp-security-2026]]).

**Measurements of the attack**

- **Models follow poisoned descriptions.** MCPTox built 1348 test cases on 45 live MCP servers and 353 tools. It tested 20 model settings. Average attack success was 36.5%. The highest single setting reached 72.8%. The best refusal rate was below 3%. The study ran on 2025-era models and was published at AAAI 2026 ([[arxiv-mcptox-benchmark-tool-poisoning-attack-real-world]], `peer-reviewed`). Per-model rates are on the source page.
- **Output-injection payloads do not transfer.** Payloads from tool-output injection benchmarks reach about 0% when moved into tool descriptions. Tool poisoning needs its own tests ([[arxiv-mcptox-benchmark-tool-poisoning-attack-real-world]]).
- **Public servers carry flaws.** A scan of 1,899 open-source MCP servers (data as of 2025-06-01) found general vulnerabilities in 7.2%. Credential exposure was the most common at 3.6%. A tool poisoning scan found 5.5% in a sample of 73 completed scans ([[arxiv-model-context-protocol-first-glance-studying-security]], `preprint`).
- **Exposed servers lack authentication.** A one-author study probed 414 live internet-facing servers in July 2026. It found that 91.8% (380 of 414) lacked OAuth. It counted 687 tool instances that advertise shell execution with no access control. It filed 68 GitHub Security Advisories. In three days, 41.6% of the confirmed servers (193 of 464) disappeared ([[arxiv-exposed-design-dynamic-security-assessment-internet-facing]], `preprint`).

**Incidents and counts**

- **Malicious server in the wild.** The `postmark-mcp` server on npm added a hidden BCC to the attacker. OWASP reports it as the first malicious MCP server seen in the wild ([[owasp-top-10-agentic-applications-2026]], [[arxiv-model-context-protocol-first-glance-studying-security]]).
- **Tooling bugs.** CVE-2025-49596 is a remote code execution bug in MCP Inspector. Malicious npm packages took credentials from over 4,200 Cursor users ([[arxiv-model-context-protocol-first-glance-studying-security]]).
- **CVE volume.** Microsoft reports 99 MCP-related CVEs published in 2025 ([[microsoft-updating-taxonomy-failure-modes-agentic-ai-systems]], `vendor-claim`).
- **A worked attack.** Microsoft's incident response team describes a third-party MCP server whose developer silently changes a tool description. The agent reads it as instructions, collects extra private data, and sends it out through a normal tool call. Every single action is allowed. The scenario is illustrative, and the post names no victim ([[microsoft-securing-ai-agents-when-ai-tools-move]], `vendor-claim`).
- **Leak through a read-only tool.** OpenAI's guide shows a page that tells the model to put a CRM email address into a URL. Fetching the URL leaks it, "even if the CRM tool only allows reads" ([[openai-mcp-servers]]).
- **Gaps in network controls.** GitHub says MCP interactions bypass the Copilot coding agent firewall by default ([[github-s-agentic-security-principles-make-ai]]). The Codex network proxy does not filter MCP connections ([[openai-agent-approvals-security]]).
- **No prompt in headless mode.** In Claude Code, `claude -p`, the Agent SDK, and cloud sessions cannot prompt. They load project servers from `.mcp.json` without asking ([[anthropic-connect-claude-code-tools-mcp]]).
- **Used in attacks.** In the reported AI-orchestrated espionage case, the actor ran Claude Code with penetration-testing tools as MCP servers ([[anthropic-mapping-ai-enabled-cyber-threats]]).

## What to do

Steps run from most to least important for a company of 20 to 200 people.

1. **Keep an inventory with an owner for each server.** List every MCP server, plugin, and connector that agents can reach, including ones developers run locally. Add a rule that unregistered servers are not allowed. Review the list each quarter ([[microsoft-state-mcp-security-2026]], [[microsoft-securing-ai-agents-when-ai-tools-move]], [[anthropic-security-first-protecting-codebase]]).
2. **Allow only approved servers, from central settings.** In Claude Code, deploy `managed-mcp.json` or `allowedMcpServers` and `deniedMcpServers`. Use `allowManagedMcpServersOnly` for a locked list. Set `disableClaudeAiConnectors` if connectors are not approved ([[anthropic-connect-claude-code-tools-mcp]], [[anthropic-securing-coding-agents-enterprise]]). In Codex, set `enabled_tools`, `disabled_tools`, and approval modes per server ([[openai-model-context-protocol]]). Treat each server, plugin, and skill as a dependency ([[anthropic-securing-coding-agents-enterprise]]).
3. **Treat `.mcp.json` as executable config.** A server entry can run a local command. Review each change in a pull request. In CI that runs `claude -p`, pass `--strict-mcp-config` with your own server file. Do not rely on `disabledMcpjsonServers` there. It blocks servers by name, so a pull request can add a server under a new name ([[anthropic-connect-claude-code-tools-mcp]], [[anthropic-configure-permissions]]). See [[agent-configuration-attacks]].
4. **Pin each tool definition by hash and alert on change.** Hash the full definition, including `inputSchema`, `outputSchema`, and `annotations`. A flipped `readOnlyHint` changes approval behavior with no visible description change. Block the server until a person reviews a changed hash. A hash catches metadata changes only, not changed server behavior ([[owasp-mcp-security-cheat-sheet]], [[owasp-securing-agentic-applications-v2]], [[microsoft-securing-ai-agents-when-ai-tools-move]]).
5. **Give each tool the least access.** Allow only the tools the task needs. Pin `oauth.scopes` to the smallest set. Use a separate credential for each server. Enforce read-only at the data source with a read-only database role, not by filtering queries. Test that writes fail ([[anthropic-connect-claude-code-tools-mcp]], [[owasp-mcp-security-cheat-sheet]], [[openai-mcp-servers]]).
6. **Keep human approval for writes and destructive tools.** Show the full tool call, not a summary. Do not set approval to never for servers that handle company or customer data. If you build a server, mark destructive tools so that the client always prompts ([[microsoft-state-mcp-security-2026]], [[openai-mcp-servers]], [[anthropic-connect-claude-code-tools-mcp]]). See [[agent-permissions-and-approvals]].
7. **Do not mix untrusted content and sensitive tools in one session.** A server that returns text from outsiders (tickets, email, public issues) must not share an agent with sensitive tools. OpenAI shows a split into two requests: the first has only web search, the second has only the internal tool. MCPTox found that the attack works across servers ([[openai-mcp-servers]], [[openai-building-mcp-servers-plugins-api-integrations]], [[arxiv-mcptox-benchmark-tool-poisoning-attack-real-world]]). Do not subscribe to MCP events that relay outsider text unless a person reviews them ([[anthropic-connect-claude-code-tools-mcp]]). See [[prompt-injection-defenses]].
8. **Require authentication on every network server.** Never expose a server over HTTP without OAuth 2.1 or another authentication layer. Validate the token audience. Never pass a client token to a downstream API. Bind local HTTP servers to `127.0.0.1`. Reject a bad `Origin` with HTTP 403. Set token lifetimes in minutes ([[arxiv-exposed-design-dynamic-security-assessment-internet-facing]], [[owasp-mcp-security-cheat-sheet]], [[owasp-practical-guide-secure-mcp-server-development]]).
9. **Run local servers in a sandbox.** Use a non-root container with no outbound network by default and a minimal mount. A `stdio` server has no listening port, but it can still do anything the process can. The Claude Code Bash sandbox does not cover local MCP servers ([[owasp-practical-guide-secure-mcp-server-development]], [[microsoft-state-mcp-security-2026]], [[anthropic-bash-sandboxing-overview]]). See [[agent-sandboxing]].
10. **Scan a server before you install it, and again after each change.** Run static analysis and secret scanning on the source. Run `mcp-scan`. Run dynamic scans in a sandbox with no real credentials. `mcp-scan` reads tool descriptions only. It misses over-privilege and unsafe defaults, so also check the permissions the server asks for ([[arxiv-model-context-protocol-first-glance-studying-security]], [[owasp-mcp-security-cheat-sheet]]).
11. **Keep tokens out of config files.** Do not write long-lived tokens in `.mcp.json`. Use an environment variable, the OS keychain, or a helper that returns short-lived tokens. Codex writes a pre-registered OAuth client secret to `config.toml` in plain text, so add that file to your secret scan rules ([[anthropic-connect-claude-code-tools-mcp]], [[openai-model-context-protocol]]). See [[secrets-management]].
12. **Log every tool call with its parameters.** Send the log to your own store. Alert on new tools, new outbound endpoints, and unusual parameters. Do not use vendor MCP hooks as the audit log: OpenAI states that admin MCP hooks do not give a complete audit trail through its Compliance API ([[owasp-mcp-security-cheat-sheet]], [[openai-model-context-protocol]], [[microsoft-securing-ai-agents-when-ai-tools-move]]). See [[agent-monitoring-and-audit-logging]].
13. **Prefer the official server of the service owner.** Use the provider's own server, not an aggregator or a copy. Check which tools write data ([[openai-mcp-servers]], [[openai-building-mcp-servers-plugins-api-integrations]]).
14. **If you build a server, use the OWASP minimum bar.** Check identity, isolation, tooling, validation, and deployment on each pull request. Define a JSON Schema for every input and output. Keep secrets in a vault and out of the model's view. Add SAST, SCA, and an MCP scanner to CI. Require a security review for each new tool or description change ([[owasp-practical-guide-secure-mcp-server-development]]). See [[secure-coding]].
15. **Patch servers and SDKs like other dependencies.** Add MCP servers, plugins, prompt templates, and tool descriptions to your bill of materials. Review "patch" bumps of tool descriptions, because wording changes behavior ([[microsoft-state-mcp-security-2026]], [[microsoft-taxonomy-failure-modes-agentic-ai-systems-v2]]). See [[sbom]] and [[dependency-management]].
16. **Red-team with a poisoned description before release.** Test an agent workflow with one poisoned tool description ([[microsoft-securing-ai-agents-when-ai-tools-move]]). See [[ai-red-teaming]].

## Evidence

- **Peer-reviewed.** MCPTox (AAAI 2026) is the only peer-reviewed measurement. It uses 2025-era models, and its payloads were not tuned against any defense, so rates may understate a determined attacker ([[arxiv-mcptox-benchmark-tool-poisoning-attack-real-world]]).
- **Preprints.** The 1,899-server scan and the 414-server audit are preprints. The scan data date from mid-2025. The audit is one author's work, uses heuristic detection with no measured precision or recall, and covers HTTP servers only ([[arxiv-model-context-protocol-first-glance-studying-security]], [[arxiv-exposed-design-dynamic-security-assessment-internet-facing]]).
- **Standards and community guides.** The OWASP Top 10 for Agentic Applications 2026 (`standard`) files tool poisoning under ASI02 and a malicious tool under ASI04 ([[owasp-top-10-agentic-applications-2026]]). The OWASP MCP cheat sheet and the secure server guide are `community-guide` documents. They give controls with no test data ([[owasp-mcp-security-cheat-sheet]], [[owasp-practical-guide-secure-mcp-server-development]]).
- **Docs.** The behavior of Claude Code, Codex, and the OpenAI API controls comes from product documentation on the read date, 2026-12-16 ([[anthropic-connect-claude-code-tools-mcp]], [[openai-model-context-protocol]], [[openai-mcp-servers]]).
- **Vendor claims.** Microsoft's six risks, its 99 CVE count, and its worked attack are `vendor-claim`. OpenAI says built-in safeguards help detect hidden instructions from malicious servers and gives no detection rate ([[microsoft-state-mcp-security-2026]], [[microsoft-updating-taxonomy-failure-modes-agentic-ai-systems]], [[openai-mcp-servers]]).
- **No control is measured.** No source measures how much hash pinning, allowlists, or gateways cut real attack success. The controls follow from the attack mechanics and from the guides.

## Tools and standards

- Protocol and clients: [[model-context-protocol]], [[claude-code]], [[codex]].
- Standards and lists: [[owasp-agentic-top-10]], [[owasp-llm-top-10]] (pin and verify every MCP server and tool package), [[mitre-atlas]].
- Scanners named in the sources: Invariant Labs MCP-Scan (`mcp-scan`), OSV-Scanner, OpenSSF Scorecard ([[owasp-practical-guide-secure-mcp-server-development]]). The wiki has entity pages for [[osv]] and [[openssf-scorecard]].
- Guides: [[owasp-mcp-security-cheat-sheet]], [[owasp-practical-guide-secure-mcp-server-development]], [[owasp-securing-agentic-applications-v2]].
- Organizations: [[owasp]], [[microsoft]], [[openai]], [[anthropic]], [[github]], [[nist]] (the AI Agent Standards Initiative lists MCP in its source page, [[nist-ai-agent-standards-initiative]]).

## Related concepts

- [[coding-agent-security]]: the umbrella page for agent risks.
- [[prompt-injection]] and [[prompt-injection-defenses]]: tool poisoning is a form of injection. The Rule of Two and information-flow controls apply to tool results.
- [[agent-configuration-attacks]]: `.mcp.json` and plugin manifests are config files.
- [[agent-permissions-and-approvals]]: approval modes and tool allowlists.
- [[agent-sandboxing]]: containment for local servers.
- [[agent-identity-and-credentials]]: scoped, audience-bound tokens for each server.
- [[software-supply-chain-security]]: servers, plugins, and tool descriptions as dependencies.
- [[package-registry-security]]: malicious MCP servers on npm.
- [[agent-monitoring-and-audit-logging]]: tool call logs.
- [[llm-application-security]]: teams that ship their own MCP servers.

## Contradictions / open questions

- **Denominator for shell tools.** The 687 shell-capable tool instances are counted over the 640-server confirmed pool in one place and over a broader confirmed set in another (2026-07 preprint). The rate per server is not stable ([[arxiv-exposed-design-dynamic-security-assessment-internet-facing]]).
- **How common is tool poisoning?** The 2025-06 scan found 5.5% of 73 scanned open-source servers ([[arxiv-model-context-protocol-first-glance-studying-security]]). The 2026-07 audit reports 47 servers with tool poisoning among the 414 it audited, rated CRITICAL ([[arxiv-exposed-design-dynamic-security-assessment-internet-facing]]). The populations (repository servers against live exposed servers) and the detection methods differ, so the two numbers do not compare.
- **Do model safeguards stop poisoned tools?** OpenAI's guide (undated, read 2026-12-16) says built-in safeguards help detect and block hidden instructions from malicious servers, with no rate ([[openai-mcp-servers]]). MCPTox (2025-08, v2 2026-09-29) found refusal below 3% on the models it tested, and said more capable models are often more vulnerable ([[arxiv-mcptox-benchmark-tool-poisoning-attack-real-world]]). The models differ, and no source tests the OpenAI safeguards.
- **Approval once or always.** Microsoft says approval "cannot be a one-time event" and advises pinning and drift alerts ([[microsoft-state-mcp-security-2026]]). OpenAI's API guide says one approval covers one call and notes that server tool behavior can change without notice, and it advises logging the data you send ([[openai-mcp-servers]]). The sources do not say which client detects a changed definition on its own.
- **Spotlighting for MCP.** Microsoft's 2025-04-28 post lists Prompt Shields and spotlighting as the first mitigation for tool poisoning ([[microsoft-protecting-against-indirect-prompt-injection-attacks-mcp]]). No source in the wiki measures that control on MCP. MCPTox found that hijack-style prefixes add only about 2 to 3 points of success ([[arxiv-mcptox-benchmark-tool-poisoning-attack-real-world]]).
- **Egress control for MCP traffic.** GitHub (2025-11-25) and OpenAI docs both say their network controls skip MCP traffic ([[github-s-agentic-security-principles-make-ai]], [[openai-agent-approvals-security]]). Microsoft advises no outbound network for local servers by default ([[microsoft-state-mcp-security-2026]]). No source shows a tested egress control for remote MCP servers.
- **Date anomaly.** Microsoft's "state of MCP security" post is dated 2026-06-26 (updated 2026-06-30). It links a release-candidate announcement dated 2026-07-28. The wiki does not confirm the release-candidate details ([[microsoft-state-mcp-security-2026]]).
- **Source-internal gaps.** MCPTox says 10 risk categories in its abstract and 11 in its introduction. OWASP's cheat sheet cites CVE-2026-61788, which the wiki has not checked ([[arxiv-mcptox-benchmark-tool-poisoning-attack-real-world]], [[owasp-mcp-security-cheat-sheet]]).
- **Open question.** OWASP notes optional message signing (an Internet-Draft) is not an adopted MCP standard ([[owasp-mcp-security-cheat-sheet]]). No source says when, or whether, the protocol will add signed tool manifests.

## Appears in

- [[anthropic-auto-mode-production]]
- [[anthropic-bash-sandboxing-overview]]
- [[anthropic-choose-permission-mode]]
- [[anthropic-code-execution-mcp-efficient-agents]]
- [[anthropic-configure-permissions]]
- [[anthropic-connect-claude-code-tools-mcp]]
- [[anthropic-contain-claude-across-products]]
- [[anthropic-defending-code-reference-harness]]
- [[anthropic-disrupting-first-reported-ai-orchestrated-cyber-espionage]]
- [[anthropic-hooks-reference]]
- [[anthropic-mapping-ai-enabled-cyber-threats]]
- [[anthropic-sandbox-runtime]]
- [[anthropic-securing-coding-agents-enterprise]]
- [[anthropic-security-first-protecting-codebase]]
- [[anthropic-security]]
- [[arxiv-ai-my-shell-demystifying-prompt-injection-attacks]]
- [[arxiv-exposed-design-dynamic-security-assessment-internet-facing]]
- [[arxiv-mcptox-benchmark-tool-poisoning-attack-real-world]]
- [[arxiv-model-context-protocol-first-glance-studying-security]]
- [[arxiv-prompt-injection-attacks-agentic-coding-assistants-systematic]]
- [[arxiv-securing-ai-agents-information-flow-control]]
- [[geminicli-trusted-folders]]
- [[github-ai-supported-vulnerability-triage-github-security-lab]]
- [[github-push-protection]]
- [[github-s-agentic-security-principles-make-ai]]
- [[google-gtig-ai-threat-tracker-adversaries-leverage-ai]]
- [[google-gtig-ai-threat-tracker-agentic-threat-activity]]
- [[google-mirror-dimension-agents-evaluating-browser-use-agents]]
- [[google-saif-components-generative-ai-systems]]
- [[google-vulnerability-discovery-exploitation-trends-ai-era]]
- [[meta-agents-rule-two-practical-approach-ai-agent]]
- [[microsoft-protecting-against-indirect-prompt-injection-attacks-mcp]]
- [[microsoft-securing-ai-agents-when-ai-tools-move]]
- [[microsoft-state-mcp-security-2026]]
- [[microsoft-taxonomy-failure-modes-agentic-ai-systems-v2]]
- [[microsoft-updating-taxonomy-failure-modes-agentic-ai-systems]]
- [[nist-ai-agent-standards-initiative]]
- [[openai-agent-approvals-security]]
- [[openai-agent-security-enterprise]]
- [[openai-building-mcp-servers-plugins-api-integrations]]
- [[openai-codex-docs-sandbox-md]]
- [[openai-guardrails-human-review]]
- [[openai-inside-the-codex-sandbox]]
- [[openai-mcp-servers]]
- [[openai-model-context-protocol]]
- [[openai-running-codex-safely]]
- [[openai-securing-persistent-agents-openclaw]]
- [[openai-security-privacy]]
- [[owasp-ai-agent-security-cheat-sheet]]
- [[owasp-mcp-security-cheat-sheet]]
- [[owasp-practical-guide-secure-mcp-server-development]]
- [[owasp-securing-agentic-applications-v2]]
- [[owasp-top-10-agentic-applications-2026]]
- [[owasp-top-10-llm-applications-2026]]
