---
title: Auto-review (Codex concepts)
type: source
created: 2026-12-16
updated: 2026-12-16
author: OpenAI
date: undated live docs, read 2026-12-16
source_url: https://developers.openai.com/codex/concepts/sandboxing/auto-review
source_path: raw/openai-auto-review.md
source_id: S120
publisher: OpenAI Developers
evidence: docs
edition: Codex docs as read 2026-12-16
models: []
as_of:
status:
superseded_by: []
tags: [codex, auto-review, approvals, requirements-toml, reviewer-policy]
---

# Auto-review (Codex concepts)

> The OpenAI product documentation for Auto-review ("Approve for me"): what triggers it, what it blocks, how denials work, and how admins set policy.

## Summary

Auto-review sends eligible approval requests to a separate AI reviewer. The reviewer sees the exact request and a short transcript, without hidden reasoning, and can run read-only checks. It blocks exfiltration of secrets, credential probing, security weakening, and destructive changes. It does not change the sandbox. It only reviews requests at the sandbox boundary.

The page gives exact limits and config keys. A review timeout means the action does not run. The CLI stops a turn after 3 consecutive denials or 10 denials in the last 50 reviews. For models designated for cybersecurity it stops on the first denial. These are product documentation statements, so the label is `docs`. The research evaluation is in a separate post.

## Key points

- Triggers: escalated sandbox permissions; commands matching a rule with `decision = "prompt"`; network destinations that need approval; edits outside writable roots; MCP or app tool calls that need approval.
- Not a trigger by itself: a network destination that is on the allowlist.
- Denial limits (CLI): 3 consecutive, or 10 in the last 50 reviews; first denial for cybersecurity models.
- `/approve` in the CLI approves one retry of one of the last 10 denials.
- Policy replacement: set the full text in `[auto_review].policy` (local) or `guardian_policy_config` (managed, wins). Omitted rules are dropped.
- Managed `requirements.toml` example: `allowed_approval_policies = ["on-request"]`, `allowed_approvals_reviewers = ["auto_review"]`, `allowed_sandbox_modes = ["read-only", "workspace-write"]`, and `[allowed_permission_profiles]` without `":danger-full-access"`.
- With `approval_policy = "never"`, `:danger-full-access`, or `--yolo`, an action can skip the approval request, so review never sees it.
- Prefer prefix rules like `["cargo", "test"]` over `["python"]` or `["curl"]`.
- For cybersecurity models the CLI ignores `allow` prefix rules.
- Transcripts stay in `~/.codex/sessions` by default.

## Practical takeaways

1. Use a managed `requirements.toml` that requires `approvals_reviewer = "auto_review"` and omits `:danger-full-access`, if your policy is to use Auto-review.
2. Keep an enforceable sandbox under Auto-review. Never combine it with `approval_policy = "never"`.
3. Replace the allowlist-only network setup with `decision = "prompt"` rules for sensitive commands, so the reviewer sees them.
4. Write narrow prefix rules such as `["pnpm", "run", "lint"]`. Do not allow `["python"]` or `["curl"]`.
5. If you edit the reviewer policy, copy the full `policy.md`. A partial policy drops the rules you omit.
6. Check `~/.codex/sessions` for denied actions before you widen permissions.
7. For authorized security testing, write the engagement scope first and use a least-privilege profile.
8. Remember the reviewer can be wrong. Keep monitoring and review sensitive results by hand.

## Entities

[[openai]], [[codex]]

## Concepts

[[agent-permissions-and-approvals]], [[agent-sandboxing]], [[coding-agent-security]], [[prompt-injection-defenses]], [[ai-cyber-capability-and-misuse]]

## Notable claims & data

- Denial limits: 3 consecutive or 10 of the last 50 reviews (most models); 1 for cybersecurity models.
- The page links research results to the Alignment post and gives no figures itself.

## Connections

[[openai-auto-review-agent-actions-without-synchronous-human]] is the research post with recall numbers for the same feature. [[openai-agent-approvals-security]] and [[openai-sandbox]] cover the surrounding settings. [[anthropic-contain-claude-across-products]] describes the similar Claude Code auto mode.
