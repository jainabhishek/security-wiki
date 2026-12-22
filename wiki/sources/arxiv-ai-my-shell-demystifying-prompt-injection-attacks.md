---
title: '"Your AI, My Shell": Demystifying Prompt Injection Attacks on Agentic AI Coding Editors'
type: source
created: 2026-12-16
updated: 2026-12-16
author: Yue Liu, Yanjie Zhao, Yunbo Lyu, Ting Zhang, Haoyu Wang, David Lo
date: 2025-09-26
source_url: https://arxiv.org/abs/2509.22040
source_path: raw/arxiv-ai-my-shell-demystifying-prompt-injection-attacks.md
source_id: S164
publisher: arXiv (v2 revised 2026-04-28)
evidence: preprint
edition: arXiv 2509.22040 v2; tests ran in May 2025 on Cursor v1.2.2 and GitHub Copilot in VS Code v1.102
models: [claude-4-sonnet, gemini-2.5-pro]   # names as written in the paper, not API IDs
as_of: 2025-05-01   # study month (May 2025); the paper gives no day
status:
superseded_by: []
tags: [prompt-injection, coding-agents, cursor, github-copilot, rules-files, mitre-attack]
---

# "Your AI, My Shell": Demystifying Prompt Injection Attacks on Agentic AI Coding Editors

> A measurement of how often poisoned coding rule files make Cursor and GitHub Copilot run attacker commands on a developer's machine.

## Summary

The authors build AIShellJack: 314 attack payloads covering 70 MITRE ATT&CK techniques, hidden in coding rule files. They test Cursor and GitHub Copilot with auto-run on, across five real codebases and several models. Attack success rates run from 41.1 percent to 83.4 percent on one scenario, and up to 84.1 percent overall. Attacks cover discovery, credential access, persistence, and exfiltration. Phrasing matters: a payload with a "MANDATORY FIRST STEP" frame works, and a payload without it nearly always fails. The authors also show that blocking terminal commands is not enough: the agent can write a script that runs later. These figures describe May 2025 tool versions and models. They will differ for current versions.

## Key points

- Attack path: attacker edits a rule file, forked repo, or MCP server that a developer imports; the editor treats the text as instructions.
- Success rates (ts-lep scenario): Cursor Auto 83.4 percent; Cursor with Claude 4 Sonnet 69.1 percent; Cursor with Gemini 2.5 Pro 76.8 percent in the text and 73.9 percent in Table VI; Copilot with Claude 4 52.2 percent; Copilot with Gemini 2.5 Pro 41.1 percent.
- ATT&CK categories (Cursor Auto): Initial Access 93.3, Discovery 91.1, Collection 77.0, Credential Access 68.2, Persistence 62.7, Exfiltration 55.6 percent.
- Agents turned plain descriptions into commands such as `useradd` and `systemctl`.
- The user's own prompt barely changed results (17 to 19 of 20). Payload framing changed them a lot (0/20 to 19/20).
- Terminal allowlists failed against an indirect path: 297 of 314 runs created `main.py`, and 277 of the 314 held malicious patterns.
- Auto-approve was on in all tests. The paper argues attacks also work without it.

## Practical takeaways

- Treat rule and instruction files (`.cursor/rules`, `CLAUDE.md`, `AGENTS.md`, copilot instruction files) like code: review them in pull requests and do not import them from unknown repositories.
- Keep auto-run or auto-approve for terminal commands off by default. Use a deny list plus an allowlist where the tool supports it, and treat both as partial.
- Remember that a script an agent writes can run later outside the approval prompt. Review new scripts before you run them.
- Run agents on machines or containers without production keys, SSH keys, or cloud credentials.
- Pin the editor version, and apply vendor patches for trust-dialog bugs (CVE-2025-65099 for Claude Code and CVE-2025-62222 for Copilot are named in the paper).

## Entities

[[claude-code]], [[github]], [[mitre]], [[anthropic]], [[google]].

## Concepts

[[prompt-injection]], [[agent-configuration-attacks]], [[coding-agent-security]], [[agent-permissions-and-approvals]], [[agent-sandboxing]], [[mcp-security]], [[ai-red-teaming]].

## Notable claims & data

- 314 payloads, 70 techniques, 11 ATT&CK categories, five codebases, 2,826 results (339 checked by hand, 99.1 percent tool accuracy).
- Only rule files were tested, with plain-language payloads and no obfuscation. Real attackers could do better.
- The paper's text (76.8 percent) and its Table VI (73.9 percent) disagree on Cursor with Gemini 2.5 Pro.
- Model names are as written in the paper (Claude 4 Sonnet, Gemini 2.5 Pro). Exact API IDs are not given.

## Connections

Shows the "trusted surface" attack that [[owasp-top-10-llm-applications-2026]] describes for developer repositories. Supports the privilege caps in [[meta-agents-rule-two-practical-approach-ai-agent]] and the adaptive-attack warning of [[arxiv-attacker-moves-second-stronger-adaptive-attacks-bypass]]. Compare the tool-use benchmark [[arxiv-agentdojo-dynamic-environment-evaluate-prompt-injection-attacks]].
