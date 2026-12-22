---
title: OpenAI
type: entity
subtype: org
created: 2026-12-16
updated: 2026-12-21
tags: [ai-lab, codex, daybreak, cyber-defense, vendor]
models: ["GPT-6.3 Astra", "GPT-5.6 Sol", "GPT-5.5-Cyber"]
as_of: 2026-12-16
---

# OpenAI

> The AI lab that makes Codex, Codex Security, and the GPT models. It runs Daybreak, its cyber-defense program.

## Overview

OpenAI appears in this wiki through its Codex docs, Daybreak program posts, system cards, and security research. Most posts are `vendor-claim`. System cards are `vendor-measured`. Model names follow the source text. A capture report notes that the sources use "Astra" names that do not resolve into one clear model line (see below).

## Key facts

- Codex Security (renamed from Aardvark) builds a repository threat model, ranks findings, validates them in a sandbox, and proposes patches. OpenAI reports a noise cut of 84% in one repository during beta ([[openai-codex-security-now-research-preview]]).
- Aardvark: OpenAI reports 92% recall on known and synthetic bugs in "golden" repositories. It gives no method. It uses no fuzzing and no software composition analysis ([[openai-introducing-aardvark-openai-s-agentic-security-researcher]]).
- Daybreak (2026-06-22): OpenAI reports Codex Security scanned over 30 million commits in over 30,000 codebases. It lists Patch the Planet, with over 30 projects committed ([[openai-daybreak-tools-securing-every-organization-world]]).
- Trusted Access for Cyber uses refusal training, classifier monitors, and identity checks for high-risk work ([[openai-introducing-trusted-access-cyber]]).
- Codex sandbox: the `:workspace` profile keeps `.git` and `.codex` read-only. Network is off by default for it. Per-command `require_escalated` runs outside the sandbox with a justification ([[openai-inside-the-codex-sandbox]]).
- Auto-review: OpenAI reports 99.1% of escalated actions auto-approved and prompt-injection recall of 99.3% for three attack types. A footnote lowers the score to 90.2% when deletions and data transfers are included ([[openai-auto-review-agent-actions-without-synchronous-human]]).
- GPT-6.3 Astra system card (2026-12-11): it resists 99.66% of individual injection attacks on a held-out benchmark and 82.41% in model-generated environments. The Chrome renderer test passes at 90.0% pass@1 ([[openai-gpt-6-3-astra-system-card]]).
- On 2026-08-07, OpenAI said earlier models, including GPT-5.6-Sol, were rated High and not Critical, and paused internal Astra activity that missed stricter controls ([[openai-responding-next-frontier-critical-cyber-capabilities]]).
- Enterprise paper: five principles, including "Assume context is untrusted" and "Constrain authority to the task at hand" ([[openai-agent-security-enterprise]]).
- Disclosure case (2026-12-08): OpenAI used Codex on a .NET flaw chain (NemesIIS) in Exchange and SharePoint. It reported to Microsoft with Searchlight Cyber and notified CISA ([[openai-scaling-coordinated-response-critical-vulnerabilities]]).
- An OpenAI researcher helped find extra Lean kernel bugs ([[lean-postmortem-kernel-soundness-bug-14576]]).

## Relationships

- Products: [[codex]], [[codex-security]], [[daybreak]].
- Concepts: [[ai-vulnerability-discovery]], [[ai-cyber-capability-and-misuse]], [[agent-sandboxing]], [[agent-permissions-and-approvals]], [[prompt-injection-defenses]], [[coding-agent-security]], [[coordinated-vulnerability-disclosure]].
- Peers: [[anthropic]], [[google]], [[microsoft]]. Cooperates with [[enisa]] and other governments through Trusted Access for Cyber ([[openai-daybreak-tools-securing-every-organization-world]]).
- Work on proofs: [[lean-fro]].

## Appears in

88 source pages link to this entity. The main groups:

- Codex controls: [[openai-agent-approvals-security]], [[openai-inside-the-codex-sandbox]], [[openai-codex-windows-sandbox]], [[openai-running-codex-safely]], [[openai-auto-review]].
- Security products: [[openai-codex-security]], [[openai-codex-security-review-sdlc]], [[openai-codex-github-action]].
- Programs: [[openai-daybreak-tools-securing-every-organization-world]], [[openai-patch-planet-daybreak-initiative-support-open-source]], [[openai-expanding-daybreak-as-cyber-defense-window-narrows]].
- System cards and risk framing: [[openai-gpt-6-3-astra-system-card]], [[openai-gpt-6-cyber-system-card]], [[openai-updated-preparedness-framework]], [[openai-s-frontier-governance-framework]].
- Prompt injection: [[openai-designing-agents-resist-prompt-injection]], [[openai-self-replicating-prompt-injections-exist]], [[openai-hardening-atlas-prompt-injection]].

## Contradictions / open questions

- Naming: one page says "GPT-6 Astra" for safety monitoring ([[openai-gpt-6-cyber-advancing-frontier-aligned-cybersecurity]]), and the system card says GPT-6.3 Astra ([[openai-gpt-6-3-astra-system-card]]). This wiki does not equate them.
- Preparedness: on 2026-08-07 OpenAI says it cannot rule out Critical for "Astra" ([[openai-responding-next-frontier-critical-cyber-capabilities]]). On 2026-08-10 it rates GPT-5.6-Cyber High ([[openai-expanding-daybreak-as-cyber-defense-window-narrows]]).
- Windows sandbox: the 2026-05-13 doc describes one design ([[openai-codex-windows-sandbox]]). The 2026-11-18 doc says MXC replaces it ([[openai-inside-the-codex-sandbox]]).
- Input classifiers: OpenAI says they do not catch developed social engineering ([[openai-designing-agents-resist-prompt-injection]]). Anthropic presents classifiers and probes as effective ([[anthropic-auto-mode-default]]).
- Prompt-injection figures from system cards use different benchmarks. Do not compare them across vendors ([[openai-gpt-6-3-astra-system-card]], [[anthropic-claude-fable-5-2-claude-mythos-5]]).
- Pinned actions: OpenAI's own codex-action example uses tags (`@v5`, `@v7`), while Anthropic's examples pin by commit SHA ([[openai-codex-github-action]], [[anthropic-claude-code-github-actions]]).
