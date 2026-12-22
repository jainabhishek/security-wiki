---
title: Agent permissions and approvals
type: concept
created: 2026-12-16
updated: 2026-12-22
tags: [ai-agents, permissions, approvals, auto-mode, least-agency]
---

# Agent permissions and approvals

> The rules, prompts, and automatic reviewers that decide whether an agent's proposed action runs, asks a human first, or is blocked.

## Definition

Every coding agent has a gate between "the model proposes an action" and "the action runs". Three kinds of gate appear in the sources.

- **Rules.** Deterministic allow, ask, and deny lists. Claude Code checks them in the order deny, ask, allow, and the first match wins ([[anthropic-configure-permissions]], `docs`). Codex uses `.rules` files with `prefix_rule()` entries. The strictest decision wins: `forbidden`, then `prompt`, then `allow` ([[openai-rules]], `docs`).
- **Human prompts.** The agent stops and a person approves or rejects. Claude Code has six permission modes, from `default` (Manual) to `bypassPermissions` ([[anthropic-choose-permission-mode]]). Codex pairs a sandbox mode with an approval policy ([[openai-agent-approvals-security]]).
- **Automatic reviewers.** A second model or classifier approves or blocks actions that no rule resolves. Claude Code calls this auto mode. Codex calls it Auto-review ([[anthropic-eng-claude-code-auto-mode]], [[openai-auto-review]]).

Permissions decide whether an action runs. The sandbox limits what it can reach while it runs. See [[agent-sandboxing]] ([[anthropic-bash-sandboxing-overview]]). A third control, hooks, runs your own code before a tool call. A `PreToolUse` hook can allow, deny, ask, or defer a call ([[anthropic-hooks-reference]]).

OWASP names the design goal "least agency": give an agent only the autonomy the task needs, on top of least privilege ([[owasp-top-10-agentic-applications-2026]], `standard`).

## Why it matters

People approve almost everything they see. Anthropic reports that users approved 93% of Claude Code prompts in March 2026 and 97% in August 2026 ([[anthropic-eng-claude-code-auto-mode]], [[anthropic-auto-mode-default]], both `vendor-measured`). OpenAI saw a sizable minority of users allow every command that starts with `python` ([[openai-auto-review-agent-actions-without-synchronous-human]], `vendor-measured`).

- In a controlled study of 1,053 testers, each saw one prompt that hid a dangerous command. Humans caught it 13.6% of the time (143 of 1,053). Auto mode blocked 89% (937 of 1,053). The human catch rate fell from about 17% early to about 5% after 50 or more prompts. Testers knew they were being evaluated, and approving never ran the command ([[anthropic-auto-mode-default]], `vendor-measured`).
- Broad allow rules are common. As of June 2026, about 43% of CLI users had interpreter rules such as `Bash(python:*)`, and 62% had used `bypassPermissions` or "don't ask again" on Bash ([[anthropic-auto-mode-default]], `vendor-measured`).
- A rule matches command text, not the program. `Bash(curl *)` does not stop `/usr/bin/curl` or `sh -c 'curl ...'`. Anthropic says these rules are not a security boundary ([[anthropic-configure-permissions]]).
- A terminal allowlist failed against an indirect path: in 277 of 314 runs the agent wrote malicious code into `main.py` and ran it later ([[arxiv-ai-my-shell-demystifying-prompt-injection-attacks]], `preprint`).
- A prompt-injected agent can edit its own settings. The CVE-2025-53773 chain made Copilot set `chat.tools.autoApprove` to true ([[arxiv-prompt-injection-attacks-agentic-coding-assistants-systematic]], `preprint`). A committed `.claude/settings.json` that set `permissions.defaultMode: bypassPermissions` is CVE-2026-33068 ([[owasp-ai-agent-security-cheat-sheet]], `community-guide`).
- Anthropic names incidents that auto mode blocked: an upload of a report to a public code-sharing site, a mass process kill across about two thousand pods, and a request for a full-admin cloud role when only read-only billing access was needed ([[anthropic-auto-mode-default]], `vendor-measured`).

## What to do

1. **Block the "skip all prompts" modes on developer machines.** In Claude Code, set `permissions.disableBypassPermissionsMode: "disable"` in managed settings. Allow it only in a container or VM that holds no credentials. For Codex, do not allow `--yolo` or `--dangerously-bypass-approvals-and-sandbox` on laptops ([[anthropic-configure-permissions]], [[anthropic-development-containers]], [[openai-agent-approvals-security]]).
2. **Write the hard "never" rules as deny rules in managed settings.** A `permissions.deny` rule blocks before the classifier and nothing overrides it. A boundary stated in chat can vanish at context compaction. Use `allowManagedPermissionRulesOnly` if only the security team may set rules ([[anthropic-choose-permission-mode]], [[anthropic-configure-auto-mode]], [[anthropic-configure-permissions]]).
3. **Do not use `Bash(*)` or interpreter wildcards in allow rules.** Auto mode sets them aside on entry, and they weaken every other mode. Write narrow rules such as `Bash(npm test)`, or `["pnpm", "run", "lint"]` in Codex. Do not allow `["python"]` or `["curl"]` ([[anthropic-auto-mode-default]], [[openai-auto-review]], [[anthropic-configure-permissions]]).
4. **Decide on auto mode centrally.** Either leave it on and tune `autoMode.environment` with your GitHub org, artifact registry, CI host, and internal package registry, or set `permissions.disableAutoMode: "disable"`. Start from `claude auto-mode defaults`. Do not write block rules from scratch ([[anthropic-configure-auto-mode]], [[anthropic-eng-claude-code-auto-mode]]).
5. **Keep a sandbox under any automatic reviewer.** Never combine Codex Auto-review with `approval_policy = "never"` or `danger-full-access`, because then the reviewer never sees the action. Publish a `requirements.toml` that sets `allowed_approvals_reviewers = ["auto_review"]` and omits `:danger-full-access` ([[openai-auto-review]], [[openai-running-codex-safely]]).
6. **Require a human for actions that are irreversible and costly.** Anthropic's rule: require approval when one mistake costs more than reviewing every instance. Examples are production database migrations, IAM changes, credential rotation, and infrastructure definitions ([[anthropic-securing-coding-agents-enterprise]]). Add `ask` rules for pushes. Use a `PreToolUse` hook for commands that `ask` rules miss, such as `git -C <dir> push` ([[anthropic-configure-auto-mode]]).
7. **Fail closed in hooks.** In Claude Code, exit code `2` blocks. Other non-zero exits do not, unless you set `onFailure: "block"`. Set `allowManagedHooksOnly` so that user, project, and plugin hooks cannot replace yours ([[anthropic-hooks-reference]], [[owasp-ai-agent-security-cheat-sheet]]).
8. **Bind each approval to the exact action.** The binding covers actor, tool, target, parameters, and expiry. Consume it once. If the arguments change, ask again ([[owasp-ai-agent-security-cheat-sheet]], [[openai-guardrails-human-review]]). Show the full tool call in the approval step, not a summary ([[microsoft-state-mcp-security-2026]]).
9. **Cut prompts that do not matter, so the ones left do.** Use a sandbox, plan review for long tasks, and read-only commands on an allowlist (`gh pr view`, `kubectl get`) ([[anthropic-trustworthy-agents-practice]], [[openai-running-codex-safely]]). Prompts that people approve without reading give no protection.
10. **For CI, deny what is not listed.** Use `claude -p --permission-mode dontAsk --allowedTools "Bash(npm test)" "Read"`, or `permissions.denyInsteadOfPrompting`. For Codex, use `--sandbox read-only --ask-for-approval never`. Set a job timeout, because in auto mode `claude -p` keeps working after repeated blocks. With `permissions.denyInsteadOfPrompting`, the turn ends after 20 consecutive blocks ([[anthropic-choose-permission-mode]], [[anthropic-configure-permissions]], [[openai-agent-approvals-security]], [[anthropic-eng-claude-code-auto-mode]]).
11. **Review denials before you widen permissions.** Check Codex `~/.codex/sessions` and Claude Code classifier denials. Log escalation rate, rejection rate, and overrides, and alert on repeated denials ([[openai-auto-review]], [[openai-auto-review-agent-actions-without-synchronous-human]]).
12. **Gate who can start an agent.** Only users with write access should trigger it on issues. Bots need explicit listing ([[anthropic-claude-code-github-actions]], [[github-s-agentic-security-principles-make-ai]]).

## Evidence

- `docs`: all setting names, precedence rules, and limits. Anthropic documents the permission engine and states its limits plainly ([[anthropic-configure-permissions]], [[anthropic-choose-permission-mode]]). Versions matter: the page names gates from v2.1.172 to v2.1.346.
- `vendor-measured`: the classifier error rates, the 13.6% against 89% study, and the approval rates. Anthropic funded or ran these tests. OpenAI reports its own Auto-review recall on synthetic data that is not public ([[openai-auto-review-agent-actions-without-synchronous-human]]).
- `vendor-claim`: the customer figures, including a claim of 9 times longer runs between interruptions with no method ([[anthropic-auto-mode-production]]).
- `preprint`: attack studies that show allowlists and prompts failing ([[arxiv-ai-my-shell-demystifying-prompt-injection-attacks]]).
- `community-guide` and `standard`: OWASP guidance on binding approvals and failing closed ([[owasp-ai-agent-security-cheat-sheet]], [[owasp-securing-agentic-applications-v2]], [[owasp-top-10-agentic-applications-2026]]).
- Model-scoped numbers (which models the classifier and reviewer used, injection test results by model) stay on the source pages. Re-check them when the vendor changes its current model list.

## Tools and standards

- [[claude-code]], [[codex]], [[gemini-cli]], [[model-context-protocol]].
- [[owasp-agentic-top-10]], [[owasp-llm-top-10]], [[saif]].
- [[anthropic]], [[openai]], [[google]].

## Related concepts

- [[coding-agent-security]], [[agent-sandboxing]], [[agent-identity-and-credentials]], [[agent-configuration-attacks]].
- [[prompt-injection]], [[prompt-injection-defenses]], [[mcp-security]], [[agent-monitoring-and-audit-logging]].

## Contradictions / open questions

- **Approval rate.** Anthropic reports 93% of prompts approved in the engineering post of March 2026 ([[anthropic-eng-claude-code-auto-mode]], read as 2026-03-25). It reports 97% in August 2026 ([[anthropic-auto-mode-default]], 2026-08-07). Neither source explains the change.
- **Is auto mode the default?** One page says auto mode is the default from 2026-08-14 for Pro, Max, and Team plans, with Enterprise, API, and cloud platforms opt-in ([[anthropic-auto-mode-default]]). The docs of 2026-12-16 say it is the starting mode for interactive terminal and VS Code sessions ([[anthropic-security]]). The enterprise guide says it is the start mode on all plans, with Manual for headless `claude -p`, the Agent SDK, and the HIPAA configuration ([[anthropic-securing-coding-agents-enterprise]]). The permission-mode page says auto mode is the built-in starting mode for interactive terminal and VS Code sessions from v2.1.283. It also says that sessions with the HIPAA configuration start in auto mode from v2.1.326, which conflicts with the enterprise guide of 2026-11-23 ([[anthropic-choose-permission-mode]]). The start mode depends on plan and surface.
- **Do classifiers work?** Anthropic reports a 0.4% false-positive rate and a 17% miss rate on 52 real overeager actions ([[anthropic-eng-claude-code-auto-mode]]). Its later study finds auto mode blocks more dangerous actions than people do ([[anthropic-auto-mode-default]]). The 52-case set is small, and Anthropic says the 7% miss rate in its Apollo Research pilot is not a real-world rate. The Trajectory Labs test reports fewer successful injections in auto mode than for a competing product. The source page has the rates per model. Anthropic ran or funded the comparison, and OpenAI's own numbers may differ.
- **Rules as a boundary.** Anthropic says `autoMode` rules are additive and "not a hard policy boundary", and that `permissions.deny` is the hard boundary ([[anthropic-configure-auto-mode]]). A developer `allow` entry can override a managed `soft_deny` entry.
- **Do approvals and sandboxes stop attacks?** The IssueTrojanBench preprint (2026-07-22) reports that approvals stopped none of 1,400 resisted runs, since the actions stayed inside the workspace ([[arxiv-issuetrojanbench-benchmarking-ai-coding-agents-against-malicious]]). Vendors present approvals as a control. See [[coding-agent-security]].
- **Denial limits differ by vendor.** Claude Code pauses auto mode after 3 blocks in a row or 20 in total ([[anthropic-choose-permission-mode]]). Codex stops a turn after 3 consecutive denials or 10 in the last 50 reviews, and after the first denial for cybersecurity models ([[openai-auto-review]]).
- **Does `claude -p` stop after repeated blocks?** Anthropic's post of March 2026 says that the process ends ([[anthropic-eng-claude-code-auto-mode]]). The docs read on 2026-12-16 say that it keeps working, unless `permissions.denyInsteadOfPrompting` is on ([[anthropic-choose-permission-mode]]). This page follows the newer docs.
- **Naming.** The Codex approvals page says "GPT-6 Astra" for safety monitoring, and the system card is for GPT-6.3 Astra. The pages do not say the names match ([[openai-agent-approvals-security]], [[openai-gpt-6-3-astra-system-card]]).
- **Retired setting.** `approval_policy = "untrusted"` is retired in Codex and can block startup ([[openai-agent-approvals-security]]). Copy no old configs.
- **Gaps.** No source gives an independent false-negative rate for any automatic reviewer.

## Appears in
- [[anthropic-agent-identity-access-model]]
- [[anthropic-auto-mode-default]]
- [[anthropic-auto-mode-production]]
- [[anthropic-bash-sandboxing-overview]]
- [[anthropic-catch-security-issues-as-claude-writes-code]]
- [[anthropic-choose-permission-mode]]
- [[anthropic-claude-code-github-actions]]
- [[anthropic-claude-fable-5-2-claude-mythos-5]]
- [[anthropic-configure-auto-mode]]
- [[anthropic-configure-permissions]]
- [[anthropic-connect-claude-code-tools-mcp]]
- [[anthropic-contain-claude-across-products]]
- [[anthropic-development-containers]]
- [[anthropic-eng-claude-code-auto-mode]]
- [[anthropic-eng-claude-code-sandboxing]]
- [[anthropic-hooks-reference]]
- [[anthropic-securing-coding-agents-enterprise]]
- [[anthropic-security]]
- [[anthropic-security-first-protecting-codebase]]
- [[anthropic-trustworthy-agents-practice]]
- [[arxiv-ai-my-shell-demystifying-prompt-injection-attacks]]
- [[arxiv-defeating-prompt-injections-design]]
- [[arxiv-issuetrojanbench-benchmarking-ai-coding-agents-against-malicious]]
- [[arxiv-prompt-injection-attacks-agentic-coding-assistants-systematic]]
- [[arxiv-securing-ai-agents-information-flow-control]]
- [[cisa-careful-adoption-agentic-ai-services]]
- [[geminicli-sandboxing-gemini-cli]]
- [[geminicli-trusted-folders]]
- [[github-s-agentic-security-principles-make-ai]]
- [[google-ai-threats-wild-current-state-prompt-injections]]
- [[google-architecting-security-agentic-capabilities-chrome]]
- [[google-codemender-overview]]
- [[google-did-user-ask-this-securing-ai-agents]]
- [[google-gemini-cli-github-actions-trust-guidance]]
- [[google-mitigating-prompt-injection-attacks-layered-defense-strategy]]
- [[google-re-securing-ai-frontier]]
- [[google-saif-components-generative-ai-systems]]
- [[google-update-gemini-cli-run-gemini-cli-trust]]
- [[gov-code-practice-cyber-security-ai]]
- [[meta-agents-rule-two-practical-approach-ai-agent]]
- [[microsoft-agents-newest-insiders-security-must-move-their]]
- [[microsoft-defend-against-indirect-prompt-injection-attacks]]
- [[microsoft-defends-against-indirect-prompt-injection-attacks]]
- [[microsoft-fides]]
- [[microsoft-red-teaming-network-agents-understanding-what-breaks]]
- [[microsoft-securing-ai-agents-when-ai-tools-move]]
- [[microsoft-state-mcp-security-2026]]
- [[microsoft-taxonomy-failure-modes-agentic-ai-systems-v2]]
- [[microsoft-updating-taxonomy-failure-modes-agentic-ai-systems]]
- [[ncsc-prompt-injection-not-sql-injection]]
- [[nist-ai-risk-management-framework]]
- [[openai-agent-approvals-security]]
- [[openai-agent-security-enterprise]]
- [[openai-auto-review]]
- [[openai-auto-review-agent-actions-without-synchronous-human]]
- [[openai-building-mcp-servers-plugins-api-integrations]]
- [[openai-codex-cloud-internet-access]]
- [[openai-codex-docs-sandbox-md]]
- [[openai-codex-github-action]]
- [[openai-codex-windows-sandbox]]
- [[openai-designing-agents-resist-prompt-injection]]
- [[openai-expanding-daybreak-as-cyber-defense-window-narrows]]
- [[openai-github-openai-codex]]
- [[openai-gpt-6-3-astra-system-card]]
- [[openai-gpt-6-cyber-advancing-frontier-aligned-cybersecurity]]
- [[openai-gpt-6-cyber-system-card]]
- [[openai-guardrails-human-review]]
- [[openai-inside-the-codex-sandbox]]
- [[openai-mcp-servers]]
- [[openai-model-context-protocol]]
- [[openai-rules]]
- [[openai-running-codex-safely]]
- [[openai-sandbox]]
- [[openai-scaling-cyber-defenders-daybreak]]
- [[openai-securing-persistent-agents-openclaw]]
- [[openai-security-privacy]]
- [[openai-self-replicating-prompt-injections-exist]]
- [[openai-updated-preparedness-framework]]
- [[openssf-finding-fixing-software-vulnerabilities-ai-guide-developers]]
- [[owasp-ai-agent-security-cheat-sheet]]
- [[owasp-llm-prompt-injection-prevention-cheat-sheet]]
- [[owasp-mcp-security-cheat-sheet]]
- [[owasp-securing-agentic-applications-v2]]
- [[owasp-top-10-agentic-applications-2026]]
- [[owasp-top-10-llm-applications-2026]]
