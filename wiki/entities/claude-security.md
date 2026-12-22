---
title: Claude Security
type: entity
subtype: product
created: 2026-12-16
updated: 2026-12-16
tags: [anthropic, ai-security-agent, vulnerability-discovery, code-review]
models: [claude-mythos-5-2, "Claude Opus 4.8", "Claude Opus 4.7", "Claude Opus 4.6"]
as_of: 2026-12-16
---

# Claude Security

> Anthropic's family of security scanning and review tools for code: a plugin, a managed Enterprise product, a GitHub Action, and two review commands.

## Overview

"Claude Security" names more than one thing. The sources use these names:

- The Claude Security plugin runs a multi-agent scan in a Claude Code session, from the shell, or in GitHub Actions ([[anthropic-scan-codebase-vulnerabilities]]).
- A separate managed product, also called Claude Security, is on the Enterprise plan. It monitors repositories and can run scans on Claude Mythos ([[anthropic-scan-codebase-vulnerabilities]]).
- Claude Code Security was the first name. Anthropic announced it on 2026-02-20 as a limited research preview for Enterprise and Team customers ([[anthropic-making-frontier-cybersecurity-capabilities-available-defende]]).
- The `/security-review` command and the `claude-code-security-review` GitHub Action are the older review route ([[anthropic-automated-security-reviews-claude-code]], [[anthropic-claude-code-security-review]]).
- The `security-guidance` plugin checks code as Claude writes it ([[anthropic-catch-security-issues-as-claude-writes-code]]).

## Key facts

- Default plugin scan: agents map the architecture, hunt for vulnerabilities, and verify each finding independently before the report. The effort levels are `low`, `medium` (default), and `high` ([[anthropic-scan-codebase-vulnerabilities]]).
- Plugin patches are never applied automatically. A separate agent must vouch that each patch fixes only its finding and adds no new vulnerability ([[anthropic-scan-codebase-vulnerabilities]]).
- Output includes SARIF 2.1.0 with CWE categories for GitHub code scanning ([[anthropic-scan-codebase-vulnerabilities]]).
- The docs say scans are nondeterministic. Two scans of the same code can differ ([[anthropic-scan-codebase-vulnerabilities]]).
- The docs say the plugin does not replace existing static analysis and dependency scanners ([[anthropic-scan-codebase-vulnerabilities]]).
- GitHub Actions use: run it only where you trust everyone who can push. Text on a PR branch can steer the scan and spend the credential. Fork PRs fail by default ([[anthropic-scan-codebase-vulnerabilities]]).
- The older Action README says it is not hardened against prompt injection and should review only trusted pull requests ([[anthropic-claude-code-security-review]]).
- The `security-guidance` plugin has three layers: a per-edit pattern check with no model call, an end-of-turn diff review, and a commit-time agentic review. None of them block writes or commits ([[anthropic-catch-security-issues-as-claude-writes-code]]).
- Public beta: Anthropic reports (`vendor-measured`) that Claude Security entered public beta for Claude Enterprise customers. In three weeks Claude Opus 4.7 patched over 2,100 vulnerabilities through it ([[anthropic-project-glasswing-initial-update]], 2026-05-22).
- Models: the system card says Claude Mythos 5.2 powers Claude Security, available to all Claude Enterprise customers ([[anthropic-claude-fable-5-2-claude-mythos-5]], 2026-11-09). A June 2026 post says it uses the latest public frontier models, such as Claude Opus 4.8 ([[anthropic-expanding-project-glasswing]]).
- Anthropic points to Claude Security as the managed option for its unmaintained reference harness ([[anthropic-defending-code-reference-harness]]). It also names it with the Cyber Verification Program as a defender tool ([[anthropic-introducing-anthropic-cyber-mission]]).
- Anthropic's free open-source scanning service differs from Claude Security: it audits open-source projects at no cost ([[anthropic-opt-vulnerability-finding-service-open-source-software]]).
- Anthropic reports (`vendor-claim`) that Claude Opus 4.6 found more than 500 vulnerabilities in production open-source code. Triage with maintainers was in progress ([[anthropic-making-frontier-cybersecurity-capabilities-available-defende]]).
- Anthropic argues that rule-based analysis misses business-logic flaws and broken access control. This is a `vendor-claim` with no measurement in the post ([[anthropic-making-frontier-cybersecurity-capabilities-available-defende]]).

## Relationships

- The Anthropic counterpart of [[codex-security]] and [[codemender]].
- Runs next to deterministic scanners such as [[codeql]]. The docs place it beside "your existing static analysis and dependency scanners" ([[anthropic-scan-codebase-vulnerabilities]]).
- Concepts: [[ai-vulnerability-discovery]], [[ai-patching]], [[secure-code-review]], [[ci-cd-security]], [[prompt-injection]].
- Program context: [[project-glasswing]] ([[anthropic-project-glasswing-initial-update]], [[anthropic-expanding-project-glasswing]]).

## Appears in

- [[anthropic-scan-codebase-vulnerabilities]]
- [[anthropic-making-frontier-cybersecurity-capabilities-available-defende]]
- [[anthropic-automated-security-reviews-claude-code]]
- [[anthropic-claude-code-security-review]]
- [[anthropic-automate-security-reviews-claude-code]]
- [[anthropic-catch-security-issues-as-claude-writes-code]]
- [[anthropic-code-review]]
- [[anthropic-project-glasswing-initial-update]]
- [[anthropic-expanding-project-glasswing]]
- [[anthropic-claude-fable-5-2-claude-mythos-5]]
- [[anthropic-defending-code-reference-harness]]
- [[anthropic-introducing-anthropic-cyber-mission]]
- [[anthropic-opt-vulnerability-finding-service-open-source-software]]
- [[anthropic-llms-secure-source-code]]
- [[anthropic-partnering-mozilla-firefox-security]]

## Contradictions / open questions

- Naming: the announcement (2026-02-20) says "Claude Code Security", built into Claude Code on the web ([[anthropic-making-frontier-cybersecurity-capabilities-available-defende]]). The docs read 2026-12-16 say "Claude Security" for both a plugin and an Enterprise product ([[anthropic-scan-codebase-vulnerabilities]]). The sources do not say how the research preview maps to the managed product.
- Model behind the product: the system card (2026-11-09) says Mythos 5.2 ([[anthropic-claude-fable-5-2-claude-mythos-5]]). The June 2026 post says public frontier models such as Opus 4.8 ([[anthropic-expanding-project-glasswing]]). The plugin docs say the managed product "can run scans on Claude Mythos" ([[anthropic-scan-codebase-vulnerabilities]]). The sources do not say which model is the default.
- Model: the Action README defaults to `claude-opus-4-1-20250805` (last push 2026-02-11) ([[anthropic-claude-code-security-review]]). The plugin runs on the session's model ([[anthropic-scan-codebase-vulnerabilities]]). Treat the README default as dated.
- The plugin documentation lists a version of 0.13.1 or later for its commands. The docs did not state the release date of that version.
