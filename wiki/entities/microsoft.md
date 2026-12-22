---
title: Microsoft
type: entity
subtype: org
created: 2026-12-16
updated: 2026-12-21
tags: [vendor, sdl, agent-security, mcp, verification]
---

# Microsoft

> The company behind the Security Development Lifecycle (SDL), SymCrypt, GitHub, and a body of guidance on agent and MCP security.

## Overview

Microsoft pages in this wiki are mostly `vendor-claim`. They cover AI-era SDL changes, agent failure modes, indirect prompt injection, and AI-driven vulnerability research. GitHub is a Microsoft company and has its own page ([[github]]).

## Key facts

- SDL update (2026-02-03): unsafe input enters through prompts, plugins, retrieved data, model updates, memory states, and external APIs. Training data and model weights need protection equal to source code ([[microsoft-sdl-evolving-security-practices-ai-powered]]).
- Agentic security system (2026-05-12): stages are prepare, scan, validate, dedupe, and prove. Microsoft reports 16 new Windows vulnerabilities in the networking and authentication stack, and 21 of 21 planted bugs found with no false positives on a private driver ([[microsoft-defense-ai-speed-microsoft-s-new-multi]]).
- Lessons from research (2026-10-07): optimize for reproducible findings, not scans. AST-based deduplication cut about 45% of duplicates in one project ([[microsoft-3-lessons-frontier-ai-vulnerability-research]]).
- State of MCP security (2026): six risks, including tool poisoning, the confused deputy, shadow MCP, and rug pulls. Pin tool definitions and alert on drift ([[microsoft-state-mcp-security-2026]]).
- Failure-mode taxonomy v2 (2026-04) adds seven failure modes, such as agentic supply chain compromise and inter-agent trust escalation ([[microsoft-taxonomy-failure-modes-agentic-ai-systems-v2]]).
- FIDES enforces policy with deterministic taint tracking, not the model. The repository is tutorial code ([[microsoft-fides]]).
- Incident response for AI systems (2026-11-09): run at least one containment action within 60 minutes of declaring an incident ([[microsoft-incident-response-ai-systems]]).
- SymCrypt Rust proofs (2026-07-13): functional correctness against a Lean spec, plus memory safety from Rust, for x86-64 and aarch64. Microsoft claims this ([[microsoft-verifying-rust-cryptography-symcrypt-standards-code]]).
- Microsoft calls AIxCC a "$29.5 million challenge" and says Team Atlanta members joined its team ([[microsoft-defense-ai-speed-microsoft-s-new-multi]]).

## Relationships

- Owns [[github]]. Funds Lean work with [[aws]] ([[lean-fro]]).
- Concepts: [[secure-development-lifecycle]], [[mcp-security]], [[prompt-injection-defenses]], [[incident-response]], [[ai-vulnerability-discovery]], [[verified-cryptography]], [[threat-modeling]].
- Tools: [[model-context-protocol]], [[codeql]].
- Peers: [[google]], [[anthropic]], [[openai]]. OpenAI's Windows sandbox work moves to Microsoft's MXC ([[openai-inside-the-codex-sandbox]]).

## Appears in

52 source pages link to this entity. The main groups:

- SDL and agents: [[microsoft-evolving-microsoft-security-development-lifecycle-continuous]], [[microsoft-agents-newest-insiders-security-must-move-their]], [[microsoft-securing-ai-agents-when-ai-tools-move]], [[microsoft-red-teaming-network-agents-understanding-what-breaks]].
- Prompt injection: [[microsoft-protecting-against-indirect-prompt-injection-attacks-mcp]], [[microsoft-defends-against-indirect-prompt-injection-attacks]], [[microsoft-defend-against-indirect-prompt-injection-attacks]].
- Progress: [[microsoft-securing-future-july-2026-progress-report-microsoft]], [[microsoft-note-this-month-s-patch-tuesday]].

## Contradictions / open questions

- Prompt Shields and spotlighting: a 2025-04 post lists them as a first mitigation ([[microsoft-protecting-against-indirect-prompt-injection-attacks-mcp]]). A preprint finds a spotlighting-style marker did not stop execution ([[arxiv-attacker-moves-second-stronger-adaptive-attacks-bypass]], 2025-10-10).
- The MCP security post is dated 2026-06-26 but links an MCP release-candidate post dated 2026-07-28. The date does not fit ([[microsoft-state-mcp-security-2026]]).
- OpenAI's post on coordinated response links a Microsoft security update as CVE-2026-142748. Nobody has checked that number against Microsoft's page ([[openai-scaling-coordinated-response-critical-vulnerabilities]]).
