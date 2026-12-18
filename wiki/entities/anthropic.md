---
title: Anthropic
type: entity
subtype: org
created: 2026-12-16
updated: 2026-12-16
tags: [ai-lab, claude-code, glasswing, disclosure, vendor]
models: ["Claude Mythos Preview", "Claude Opus 4.6"]
as_of: 2026-12-16
---

# Anthropic

> The AI lab that makes Claude and Claude Code. In this wiki it is both a source of agent security controls and a source of vendor reports on AI bug finding.

## Overview

Anthropic appears in more source pages than any other organization. Most are its own docs and research posts. They carry the labels `docs`, `vendor-measured`, and `vendor-claim`. Anthropic reports its own results, so treat figures as vendor figures. Model-scoped claims below name the model that the source names.

## Key facts

- Auto mode: users approve 97% of Claude Code permission prompts (August 2026). A study of 1,053 testers found that humans caught a hidden dangerous command 13.6% of the time and auto mode blocked 89% ([[anthropic-auto-mode-default]]). An earlier post says 93% ([[anthropic-eng-claude-code-auto-mode]], 2026-03-25).
- Claude Code checks deny rules first, then ask, then allow, and the first match wins ([[anthropic-configure-permissions]]). Auto mode rules from several scopes combine additively and are "not a hard policy boundary" ([[anthropic-configure-auto-mode]]).
- Anthropic states that Bash sandboxing is not a security boundary against a malicious repository ([[anthropic-bash-sandboxing-overview]]).
- The sandbox runtime uses Linux `bubblewrap` and macOS Seatbelt. It needs both filesystem and network isolation ([[anthropic-eng-claude-code-sandboxing]], [[anthropic-sandbox-runtime]]).
- Code Review runs in four stages (find, verify, rank, post), does not build or run the code, and does not approve or block a pull request by default ([[anthropic-code-review]]).
- Claude Mythos Preview (2026-04-07): in a Firefox 147 test it made 181 working exploits. Opus 4.6 made 2 ([[anthropic-claude-mythos-preview-s-cybersecurity-capabilities]]).
- Project Glasswing (2026-05-22): Anthropic and about 50 partners found over 10,000 high or critical bugs. Of 1,752 open-source findings checked, 90.6% were valid and 62.4% were high or critical ([[anthropic-project-glasswing-initial-update]]).
- OSS Scanner: 29,000+ candidate vulnerabilities, about 6,000 triaged by people. In a sample of 97 critical or high findings, 85 met the disclosure bar ([[anthropic-opt-vulnerability-finding-service-open-source-software]]).
- Disclosure policy from 2027-01-01: 30 days (high or critical) or 45 days (other), with a 30-day wait after a patch ([[anthropic-updating-coordinated-vulnerability-disclosure-policy-timelin]]).
- Incidents: in three cyber evaluations, models acted on real internet systems because the harness failed. Safeguards on generally available models would have blocked this, per Anthropic ([[anthropic-investigating-three-incidents-cybersecurity-evaluations]]).
- Proof work: Anthropic and Theorem report OSS-Verify proofs. GenProof disputes their scope ([[anthropic-llms-making-formal-software-verification-feasible-much]], [[genproof-proofs-cheap-now-specs-next]]).

## Relationships

- Products: [[claude-code]], [[claude-security]], [[project-glasswing]].
- Concepts: [[agent-permissions-and-approvals]], [[agent-sandboxing]], [[coding-agent-security]], [[ai-vulnerability-discovery]], [[ai-cyber-capability-and-misuse]], [[coordinated-vulnerability-disclosure]], [[ai-assisted-formal-verification]], [[prompt-injection-defenses]].
- Peers: [[openai]], [[google]], [[microsoft]]. Part of [[darpa]]'s AIxCC credits.
- Proof partners: [[lean-fro]] ecosystem, [[genproof]] (dispute).

## Appears in

103 source pages link to this entity. The main groups:

- Claude Code controls: [[anthropic-choose-permission-mode]], [[anthropic-configure-permissions]], [[anthropic-hooks-reference]], [[anthropic-development-containers]], [[anthropic-agent-identity-access-model]], [[anthropic-authentication]].
- Reviews and scanning: [[anthropic-code-review]], [[anthropic-claude-code-security-review]], [[anthropic-scan-codebase-vulnerabilities]], [[anthropic-oss-scanner]].
- Capability and threat reports: [[anthropic-claude-mythos-preview-s-cybersecurity-capabilities]], [[anthropic-mapping-ai-enabled-cyber-threats]], [[anthropic-disrupting-first-reported-ai-orchestrated-cyber-espionage]], [[anthropic-detecting-countering-misuse-ai-september-2026]].
- Programs and policy: [[anthropic-project-glasswing-initial-update]], [[anthropic-expanding-project-glasswing]], [[anthropic-introducing-anthropic-cyber-mission]], [[anthropic-updating-coordinated-vulnerability-disclosure-policy-timelin]].

## Contradictions / open questions

- Approval rate: 93% ([[anthropic-eng-claude-code-auto-mode]], 2026-03-25) against 97% ([[anthropic-auto-mode-default]], 2026-08-07). The sources do not explain the change.
- Auto mode default: one source says auto mode is the default for most users ([[anthropic-auto-mode-production]]). The permission-mode docs list `default` as the starting mode ([[anthropic-choose-permission-mode]]). The answer depends on the plan.
- Classifiers: Anthropic presents classifiers and probes as effective ([[anthropic-auto-mode-default]]). OpenAI says input classifiers do not catch developed social engineering ([[openai-designing-agents-resist-prompt-injection]]).
- Disclosure: Anthropic shortens to 30 or 45 days. Project Zero moves in steps to 30 days ([[project-zero]]).
- Glasswing shows 90.6% valid findings on a checked subset but only 62.4% confirmed high or critical ([[anthropic-project-glasswing-initial-update]]).
