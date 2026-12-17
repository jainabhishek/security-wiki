---
title: Prompt Injection Attacks on Agentic Coding Assistants (SoK)
type: source
created: 2026-12-16
updated: 2026-12-16
author: Narek Maloyan, Dmitry Namiot
date: 2026-01-24
source_url: https://arxiv.org/abs/2601.17548
source_path: raw/arxiv-prompt-injection-attacks-agentic-coding-assistants-systematic.md
source_id: S180
publisher: arXiv (cs.CR)
evidence: preprint
edition: arXiv v1, 2026-01-24
tags: [prompt-injection, coding-agents, mcp, taxonomy, survey]
---

# Prompt Injection Attacks on Agentic Coding Assistants (SoK)

> A survey of 78 studies that sorts prompt injection attacks on coding agents into a three-part taxonomy and argues for architectural defenses.

## Summary

The paper is a Systematization of Knowledge. It does not run new attacks. All success rates come from earlier work (MCPSecBench, IDEsaster, and Nasr et al.). The authors build a taxonomy with three axes: how the attack arrives (delivery vector), what form it takes (modality), and how it spreads (propagation). They describe case studies on rules files, the GitHub MCP server, and the CVE-2025-53773 Copilot chain. They then review defenses and conclude that filters fail against adaptive attackers. They propose six layered controls, and they assign each of five coding agents a risk rating from their own judgment.

## Key points

- Scope: 78 studies, Jan 2024 to Dec 2025, picked from 183 search results. The abstract claims 42 attack techniques and 18 defenses. The body text says 31 and 12. The two counts disagree.
- The abstract reports adaptive attack success above 85% against state-of-the-art defenses.
- Table III (from Nasr et al.): six detectors reported under 12% attack success, then reached 78% to 93% under adaptive attack.
- AIShellJack: 314 payloads over 70 MITRE ATT&CK techniques, with 41% to 84% success by platform.
- CVE-2025-53773: injected text makes Copilot set `chat.tools.autoApprove` to true in `.vscode/settings.json`. Microsoft patched this in August 2025.
- Skills define tool types, not tool targets. A skill with `Read` can read any file.
- Authors' ratings (Table IV): Claude Code Low, Gemini CLI Medium, Copilot High, Codex CLI High, Cursor Critical. The authors say these come from black-box tests and their own judgment.
- Proposed controls: signed tool identity, capability scoping, runtime intent checks by a guardian agent, sandboxing, provenance tracking, and tiered human gates.

## Practical takeaways

- Treat any repository file that an agent loads (rules files, `CLAUDE.md`, `AGENTS.md`, `.cursorrules`, `.vscode/settings.json`) as code that needs review. Add a `CODEOWNERS` rule for these paths.
- Block agent writes to its own settings files. The CVE-2025-53773 chain needs that write.
- Apply the Rule of Two: an agent session should not hold untrusted input, sensitive data, and outbound or state-changing power all at once.
- Scope tokens that MCP servers use. A repository-wide token lets one poisoned issue reach every file in the repo.
- Use the four-tier gate for approvals: allow reads silently, log project writes, confirm shell and network use, block credential access.
- Do not buy a prompt injection classifier as your main control. Table III shows a large gap between reported and adaptive results.

## Entities

[[claude-code]], [[codex]], [[gemini-cli]], [[github]], [[microsoft]], [[meta]], [[agentdojo]], [[mitre-atlas]], [[owasp-llm-top-10]], [[nist]]

## Concepts

[[prompt-injection]], [[prompt-injection-defenses]], [[coding-agent-security]], [[agent-configuration-attacks]], [[mcp-security]], [[agent-permissions-and-approvals]], [[agent-sandboxing]]

## Notable claims & data

- Adaptive attack bypass rates in Table III are second-hand, taken from Nasr et al.
- The paper quotes the Claude 3.7 system card figure of 88% injection blocking and calls it a vendor claim on an internal benchmark.
- The paper says 73% of tested platforms fail to enforce at least one trust boundary. It does not show per-platform data in the text read.
- Ratings of each product describe the products as the authors tested them in 2025. They do not describe current versions.

## Connections

- Builds on [[arxiv-attacker-moves-second-stronger-adaptive-attacks-bypass]] for the adaptive attack numbers.
- Cites the ideas in [[arxiv-defeating-prompt-injections-design]] (CaMeL) and [[meta-agents-rule-two-practical-approach-ai-agent]] (Rule of Two).
- Related to [[arxiv-ai-my-shell-demystifying-prompt-injection-attacks]] (AIShellJack) and [[arxiv-agentdojo-dynamic-environment-evaluate-prompt-injection-attacks]].
- Related to [[owasp-top-10-llm-applications-2026]] and [[owasp-top-10-agentic-applications-2026]].
