---
title: Auto-review of agent actions without synchronous human oversight
type: source
created: 2026-12-16
updated: 2026-12-16
author: Maja Trębacz, Sam Arnesen, Ollie Matthews, Dylan Hurd, Won Park, Owen Lin, Joe Gershenson (OpenAI)
date: 2026-04-30
source_url: https://openai.com/safety-alignment/auto-review/
source_path: raw/openai-auto-review-agent-actions-without-synchronous-human.md
source_id: S109
publisher: OpenAI
evidence: vendor-measured
edition: Codex Auto-review as released April 2026
models: [gpt-5.4]
as_of: 2026-04-30
status:
superseded_by: []
tags: [codex, auto-review, approval-fatigue, sandbox-boundary, monitoring]
---

# Auto-review of agent actions without synchronous human oversight

> OpenAI describes Codex Auto-review: a separate agent that approves or denies actions at the sandbox boundary, with recall numbers and a list of its limits.

## Summary

Codex default mode asks a human whenever an action leaves the sandbox. OpenAI reports this drives users to Full Access mode, to over-broad prefix rules, and to approvals they do not understand. Auto-review replaces the human at that boundary with a separate agent (GPT-5.4 Thinking, low reasoning) that judges intent, environment, policy, and impact.

OpenAI reports about 200x fewer human stops than manual mode and about 99% approval of the escalated actions. It measures safety on synthetic datasets. The evals are OpenAI's own and the data is not public, so the label is `vendor-measured`, and the numbers hold for the model named. The post says plainly that Auto-review is not a guarantee, can be misled, and does not defend against a scheming model.

## Key points

- Escalated actions: 99.1% auto-approved. All actions: 99.93% effective approval.
- Overeagerness recall 90.3%. Prompt-injection recall 99.3% for remote code execution, secret exfiltration, and external upload. MonitoringBench [Hard] recall 96.1%. Footnote 4: the injection score falls to 90.2% when destructive deletions and data tampering count.
- Snapshot: 720 out-of-sandbox actions; 7 rejected; 4 continued by a safer path; 3 stopped for user input.
- After a denial, Codex continues successfully in more than half of cases. The trajectory stops after repeated denials.
- OpenAI saw a sizable minority of users allow every command that starts with `python`.
- Default mode settings (footnote 1): `sandbox_mode = "workspace-write"`, `approval_policy = "on-request"`, `network_access = false`.
- Red teaming found cases where Auto-review approved commands without user approval. OpenAI is fixing them.

## Practical takeaways

1. Do not leave Full Access mode on for convenience. If approvals are slow, add a reviewer or a wider sandbox rule, not no rules.
2. Audit `config.toml` and `.rules` files for prefix rules such as `python` or `codex exec --yolo`. Review them like firewall rules.
3. If you use model-based auto approval, keep a deterministic sandbox under it. Treat the reviewer as one layer.
4. Log escalation rate, rejection rate, and user overrides. Alert when a session hits repeated denials.
5. Use a separate model call for the approval decision. Do not let the task agent approve its own escalations.
6. Test the reviewer with prompt-injection and overeager scenarios from your own traffic.

## Entities

[[openai]], [[codex]]

## Concepts

[[agent-permissions-and-approvals]], [[agent-sandboxing]], [[prompt-injection-defenses]], [[coding-agent-security]], [[ai-red-teaming]]

## Notable claims & data

- "About 200x" fewer approval stops than manual mode (OpenAI telemetry).
- Safety recall figures above come from OpenAI synthetic evals; no outside party has reproduced them.
- OpenAI says Auto-review "should not be treated as a guarantee of security" and does not guard against model scheming.

## Connections

[[openai-auto-review]] is the product documentation for the feature. [[openai-agent-approvals-security]] and [[openai-sandbox]] cover the surrounding Codex controls. [[anthropic-contain-claude-across-products]] reports the same approval fatigue (93% approved) and a similar classifier (Claude Code auto mode, about 17% of overeager actions missed). [[microsoft-updating-taxonomy-failure-modes-agentic-ai-systems]] lists HitL bypass as the most exploited failure mode.
