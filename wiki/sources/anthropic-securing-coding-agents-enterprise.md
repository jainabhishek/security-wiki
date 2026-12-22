---
title: "The enterprise guide to securing coding agents"
type: source
created: 2026-12-16
updated: 2026-12-22
author: unknown (no byline; quotes Jason Clinton and Patrick Collison)
date: 2026-11-23
source_url: https://claude.com/resources/articles/enterprise-guide-to-securing-coding-agents
source_path: raw/anthropic-securing-coding-agents-enterprise.md
source_id: H10
publisher: Anthropic (claude.com articles)
evidence: vendor-claim
edition: Claude Code, Team and Enterprise plans, November 2026
models: ["Claude Fable 5.2", "Claude Opus 5.5", "Claude Fable 5", "Claude Opus 5", "Claude Sonnet 5", "GPT-5.6 Sol"]
as_of: 2026-11-23
status:
superseded_by: []
tags: [coding-agents, managed-settings, sandbox, permissions, hooks, egress, enterprise]
---

# The enterprise guide to securing coding agents

> Anthropic's guide for security leaders: six questions to ask any coding agent vendor, four agent risks, and the Claude Code settings that enforce each control.

## Summary

The guide separates two control layers. The judgment layer decides whether something looks wrong: alignment training, prompt injection probes, and the auto mode classifier. The fixed-boundary layer caps what any command can do: permission rules, Bash command analysis, hooks, the sandbox, and the egress allowlist. Judgment catches new attacks but is probabilistic. Fixed boundaries are deterministic but block only what you configure.

Salesforce reports, after standardizing on Claude Code, 79% more pull requests merged per developer and 5% fewer total incidents (Salesforce Ventures is an investor in Anthropic). The numbers below are Anthropic's, or studies Anthropic funded or ran.

## Key points

**Six questions for every coding agent (chapter 1).** Does the model refuse when it should? Does something outside the model inspect actions before they run? Does the environment bound blast radius? Can policy be locked centrally? Is the code the agent writes secure? Can you reconstruct an incident? A weak answer is a system prompt, an honor-system policy document, or "logs can be requested".

**Four risks (chapter 2).**
- *Leaked credentials and privilege abuse.* Remove standing secrets. Use workload identity or OIDC for short-lived tokens. Apply "least agency". The agent runs under its developer's identity by default, so give CI agents their own identity (the Claude Code GitHub Action runs as its own GitHub App).
- *Unvetted dependencies and extensions.* MCP servers, plugins, skills, subagent definitions, and a repository's `CLAUDE.md` are dependencies too, and they reach the agent at load time. Point agents at an internal registry through the egress allowlist. Pin versions. Use marketplace allowlisting.
- *Data exfiltration.* A domain allowlist cannot tell your account from an attacker's: allowing github.com lets the agent push to an attacker repository. DNS is a second route. A leaked token needs no agent network. Allowlist narrowly, filter DNS, use DLP.
- *Prompt injection.* OWASP's LLM Top 10 has ranked it #1 in each edition since 2023. Channels include issue trackers, PR comments, dependency READMEs, fetched pages, MCP responses, and code comments.

**Judgment layer numbers (chapter 3).**
- Alignment training: with production safeguards off, current Claude models declined 81% to 85% of malicious requests and completed 98% to 100% of dual-use and benign requests.
- Gray Swan indirect-injection benchmark (up to 15 attempts per scenario), probes off: Claude Opus 5.5 1.0%, Claude Fable 5.2 4.1%.
- Injection probes (November 2026 system card, 40 scenarios with 200 attempts each, Gray Swan Shade): Fable 5.2 attack success 89.8% to 28.2% with probes on; Opus 5.5 54.6% to 11.1%.
- Auto mode (Trajectory Labs, July 2026, agents public as of 2026-07-17): 0 of 720 attempts worked for each of Fable 5, Opus 5, and Sonnet 5. GPT-5.6 Sol in Codex: 5.83% in automated review mode, 19.03% in full-access mode. Tests covered agents only, not browser extensions.
- Auto mode is the start mode on all plans. Manual stays the default for headless `claude -p`, the Agent SDK, and the HIPAA configuration. The permission-mode page differs on HIPAA: it says auto mode from v2.1.326 ([[anthropic-choose-permission-mode]]).
- August 2026 study: 1,053 testers caught 13.6% of dangerous commands; auto mode blocked 89%.
- Rule for human approval: require it when the action is irreversible and one mistake costs more than reviewing every instance. Examples: production database migrations, IAM changes and credential rotation, infrastructure definition edits.

**Fixed boundaries (chapter 4).**
- Permission rules: allow, ask, deny. Evaluation order is deny, then ask, then allow. A deny rule in managed settings cannot be overridden. Avoid broad allow rules such as `Bash(python:*)`. Subagents inherit the parent's rules and mode.
- Bash command analysis: Claude Code parses each command, so an allow rule for `git status` does not approve `git status && curl attacker.example`. This holds in every mode, including `bypassPermissions`.
- Hooks: `PreToolUse` can block, approve, ask, or defer a tool call. `ConfigChange` can refuse a mid-session settings edit. The default is fail-open, so set `onFailure` to "block". `allowManagedHooksOnly` blocks user, project, and plugin hooks.
- Sandbox: runs on macOS, Linux, and WSL2, not native Windows. With `failIfUnavailable` on, Claude Code will not start on native Windows. Without `failIfUnavailable`, commands run unconfined when the sandbox cannot start. Credential masking lets commands sign in without seeing the secret.
- Cloud sessions: one VM per task, GitHub credentials outside the VM. Not available for zero-data-retention, HIPAA configuration, or customer-managed key setups. Stripe uses disposable "dev boxes" with no production access.

**Central settings (chapter 5).** Baseline means developers may extend. Locked means developers cannot change. Key names include `sandbox.enabled`, `failIfUnavailable`, `allowUnsandboxedCommands: false`, `sandbox.network.allowedDomains`, `allowManagedDomainsOnly`, `permissions.deny`, `permissions.blockReadsOutsideWorkingDirectories`, `sandbox.filesystem.denyRead`, `sandbox.credentials`, `allowedMcpServers`, `allowManagedMcpServersOnly`, `allowManagedPermissionRulesOnly`, `allowManagedHooksOnly`, `permissions.disableBypassPermissionsMode`, and `disableDesktopLocalSessions`. The sandbox domain list governs shell commands only; WebFetch needs separate permission rules. Claude Code uses only the top-ranked managed source that holds a policy key and drops the rest silently, so set `managedSourcesBehavior` to "merge" if you use several routes, then check `/status`.

**Pilot (chapter 6).** Tier repositories. Pick a low-tier repository. Deploy a baseline (strict sandbox, credential-path denies, credential masking, egress allowlist, auto mode, a default cloud environment, the security-guidance plugin, hooks). Turn on OpenTelemetry export. Run two weeks without changing policy. Review classifier denials, sandbox blocks, unsandboxed retries, and refused egress. Add needed allowlist entries instead of relaxing deny rules. The guide says "five questions" in step 7, but chapter 1 lists six.

## Practical takeaways

- Put policy in managed settings, not in a document. Use one delivery route, or set `managedSourcesBehavior` to "merge".
- Turn on `sandbox.enabled` and `failIfUnavailable`. Set `allowUnsandboxedCommands: false` for locked setups.
- Deny reads of credential paths and turn on credential masking.
- Set the egress allowlist per agent, down to organization or path where the proxy allows. Filter DNS.
- Treat MCP servers, plugins, and skills as dependencies. Allowlist them with `allowManagedMcpServersOnly`.
- Set `onFailure` to "block" on security hooks.
- Require human approval for irreversible actions where one mistake costs more than review.
- Give CI agents their own identity. Audit agent identities on your normal access-review schedule.
- Run a two-week pilot on one low-tier repository before you widen.
- Ask Claude for a first-pass gap list against chapter 5 settings, and treat it as a gap list, not an audit.

## Entities

[[anthropic]], [[claude-code]], [[openai]], [[codex]], [[github]], [[owasp-llm-top-10]], [[owasp]]

## Concepts

[[coding-agent-security]], [[agent-sandboxing]], [[agent-permissions-and-approvals]], [[agent-identity-and-credentials]], [[agent-configuration-attacks]], [[mcp-security]], [[prompt-injection]], [[prompt-injection-defenses]], [[secrets-management]], [[dependency-management]], [[software-supply-chain-security]]

## Notable claims & data

- The guide reuses the 13.6% versus 89% study from [[anthropic-auto-mode-default]] and the 0 of 720 test from the same source.
- Gray Swan 1.0% (Opus 5.5) and 4.1% (Fable 5.2) are for probes off; the system-card test with probes off shows 54.6% and 89.8%. These are different benchmarks, so do not compare them directly.
- Most successful attacks on Fable 5.2 hit requests that a safety classifier had rerouted to an older model, per the guide.

## Connections

- Settings detail for sandbox and auto mode: [[anthropic-eng-claude-code-sandboxing]], [[anthropic-eng-claude-code-auto-mode]].
- Companion to [[anthropic-securing-ai-native-sdlc]].
- OpenAI's parallel guide: [[openai-agent-security-enterprise]]; its managed config: [[openai-running-codex-safely]].
