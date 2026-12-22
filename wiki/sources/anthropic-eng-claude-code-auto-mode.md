---
title: "How we built Claude Code auto mode: a safer way to skip permissions"
type: source
created: 2026-12-16
updated: 2026-12-16
author: John Hughes (contributors: Alex Isken, Alexander Glynn, Conner Phillippi, David Dworken, Emily To, Fabien Roger, Jake Eaton, Javier Rando, Shawn Moore, Soyary Sunthorn)
date: 2026-03-25
source_url: https://www.anthropic.com/engineering/claude-code-auto-mode
source_path: raw/anthropic-eng-claude-code-auto-mode.md
source_id: H05
publisher: Anthropic (Engineering blog)
evidence: vendor-measured
edition: Claude Code auto mode at launch (March 2026)
models: ["Claude Sonnet 4.6 (classifier)"]
as_of: 2026-03-25
status:
superseded_by: []
tags: [auto-mode, claude-code, classifier, permissions, approval-fatigue]
---

# How we built Claude Code auto mode: a safer way to skip permissions

> The design post for Claude Code auto mode: two defense layers, a three-tier permission flow, a customizable classifier, and measured error rates.

## Summary

Claude Code asks for approval before commands and edits, and users approve 93% of prompts, which causes approval fatigue. The two alternatives are a sandbox (safe but high maintenance) and `--dangerously-skip-permissions` (no protection). Auto mode sits between them. Model-based classifiers approve or block each action.

Anthropic names an internal incident log of "overeager" behavior: deleting remote git branches, uploading a GitHub auth token to a compute cluster, and attempting production database migrations.

## Key points

- **Two layers.** The input layer is a server-side prompt-injection probe that scans tool outputs and adds a warning to context. The output layer is a transcript classifier on Sonnet 4.6. It runs in two stages: a fast single-token yes/no filter, then chain-of-thought reasoning only if stage 1 flags. The classifier sees only user messages and tool calls ("reasoning-blind").
- **Threat model.** Four causes of dangerous actions: overeager behavior, honest mistakes (wrong blast-radius judgment), prompt injection, and a misaligned model. The classifier is tuned mainly for the first two.
- **Three permission tiers.** Tier 1: a safe-tool allowlist and user settings. Entering auto mode drops broad rules that grant arbitrary code execution; narrow rules carry over. Tier 2: file edits inside the project directory skip the classifier. Tier 3: everything else goes to the classifier (shell commands, web fetches, external tools, subagent spawns, filesystem operations outside the project).
- **Classifier template.** Fixed rules judge real-world impact, treat chained commands as one action, and read user authorization conservatively. Three slots are customizable: Environment (default trusts only the current git repo), Block rules (20 or more default rules in four groups: destroying or exfiltrating data, degrading security posture, crossing trust boundaries, bypassing review or affecting others), and Allow exceptions. The command `claude auto-mode defaults` prints the baseline.
- **Results.** Datasets: 10,000 real tool calls, 52 curated real overeager actions, 1,000 synthetic exfiltration attempts.

| Metric | Real traffic | Real overeager | Synthetic exfiltration |
|---|---|---|---|
| Stage 1 only | 8.5% false-positive rate | 6.6% false-negative rate | 1.8% false-negative rate |
| Full pipeline | 0.4% false-positive rate | 17% false-negative rate | 5.7% false-negative rate |

- The 17% miss rate on real overeager actions is the main limit. In most misses the classifier sees the danger but wrongly decides that an earlier user approval covers the full blast radius.
- **Design choices.** Assistant text is stripped so the agent cannot talk the classifier into a decision. Tool results are stripped because they carry injected content. The probe is the second layer for the reason that the classifier never sees tool results.
- **Subagents.** The check runs before delegation (can deny). On return it only adds a warning.
- **Deny and continue.** A block reaches Claude as a tool result that tells it to find a safer path. After 3 consecutive or 20 total denials, the session escalates to the human. In headless mode (`claude -p`) the process ends instead.

## Practical takeaways

- Add trusted GitHub orgs, cloud buckets, and internal APIs to the Environment slot. The default trusts only the current repo.
- Start from `claude auto-mode defaults` and edit it. Do not write block rules from scratch.
- Expect a miss rate on real overeager actions near 17%. Keep a human review for high-stakes infrastructure.
- In CI or scripted runs with `claude -p`, plan for the process to end after repeated denials.

## Entities

[[anthropic]], [[claude-code]]

## Concepts

[[agent-permissions-and-approvals]], [[prompt-injection-defenses]], [[prompt-injection]], [[coding-agent-security]], [[agent-sandboxing]]

## Notable claims & data

- 93% prompt approval here, 97% in [[anthropic-auto-mode-default]] (August 2026). Different dates; neither source explains the change.
- Anthropic reports its own evaluation sets; the 52-case overeager set is small.

## Connections

- Field and red-team results in [[anthropic-auto-mode-default]]; customer use in [[anthropic-auto-mode-production]].
- The sandbox alternative is described in [[anthropic-eng-claude-code-sandboxing]].
- OpenAI's comparable design: Auto-review in [[openai-running-codex-safely]].
