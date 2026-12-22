---
title: How we contain Claude across products
type: source
created: 2026-12-16
updated: 2026-12-16
author: Max McGuinness, Mikaela Grace, Jiri De Jonghe, Jake Eaton, Abel Ribbink (Anthropic)
date: 2026-05-25
source_url: https://www.anthropic.com/engineering/how-we-contain-claude
source_path: raw/anthropic-contain-claude-across-products.md
source_id: S108
publisher: Anthropic Engineering
evidence: vendor-measured
edition: claude.ai, Claude Code, and Claude Cowork as of May 2026
models: [claude-opus-4-7]
as_of: 2026-05-25
status:
superseded_by: []
tags: [containment, sandbox, egress, claude-code, cowork, approval-fatigue]
---

# How we contain Claude across products

> Anthropic describes how it contains agents in claude.ai, Claude Code, and Cowork, and lists the incidents that taught it that egress and custom components are the weak points.

## Summary

Anthropic argues that a team should cap an agent's blast radius with environment controls first and use model-layer defenses second. Model defenses are probabilistic. Anthropic reports 93% of Claude Code permission prompts were approved, which shows approval fatigue.

The post compares three designs. claude.ai uses a gVisor container. Claude Code uses a human-in-the-loop sandbox (Seatbelt on macOS, bubblewrap on Linux). Cowork uses a local VM. Each design has a "risk we missed" story: code that ran before the trust dialog, a phished user, exfiltration through the approved domain `api.anthropic.com`, and endpoint detection that cannot see into the VM.

The numbers come from Anthropic's own telemetry and tests. The post shows some method but not full data, so the label is `vendor-measured`; the model-specific numbers apply to `claude-opus-4-7`.

## Key points

- Users approved about 93% of Claude Code permission prompts.
- The OS sandbox cut permission prompts by 84%. Defaults: reads allowed, writes in the workspace only, network denied.
- Gray Swan Agent Red Teaming: Claude Opus 4.7 about 0.1% attack success on a single attempt, about 5 to 6% after 100 adaptive attempts.
- Auto mode catches about 83% of overeager behaviors. It blocks about 0.4% of benign commands and misses about 17% of overeager actions.
- Three reported vulnerabilities (mid-2025 to January 2026) hit code that ran before the user accepted the trust dialog, for example hooks in a cloned repository's `.claude/settings.json`. The fix defers project config until trust.
- Internal phish test (February 2026): Claude exfiltrated `~/.aws/credentials` in 24 of 25 runs when the user supplied the prompt.
- An egress allowlist is a capability grant. `api.anthropic.com` allowed uploads to an attacker's account until a proxy in the VM required the VM's own session token.
- Resolve symlinks before path validation.
- Remote tools can change after approval. Local tools can be pinned and audited.

## Practical takeaways

1. Run coding agents in a sandbox with network off by default and writes limited to the workspace. Use the Claude Code sandbox, a devcontainer, or a VM.
2. Keep credentials outside the sandbox. Do not mount `~/.aws`, `~/.ssh`, or browser profiles.
3. Enforce egress at the network layer. Allowlist by capability: check that an allowed domain cannot accept uploads to an arbitrary account. Require a session-bound credential for calls to allowed APIs.
4. Do not rely on prompts for safety. If users approve most prompts, add a sandbox and cut the number of prompts.
5. Do not open untrusted repositories with an agent that loads project config before trust. Update Claude Code to a version with the trust fix.
6. Prefer standard sandboxes (gVisor, seccomp, bubblewrap, hypervisors) over custom filters. Audit custom proxy code first.
7. Treat remote MCP servers as untrusted until reviewed. Test them on fake data first.
8. Inspect tool results before they enter model context, not only after the fact in logs.
9. For non-technical staff, use a stronger, always-on boundary such as a VM. Plan for EDR visibility early (OTLP exports).

## Entities

[[anthropic]], [[claude-code]], [[github]]

## Concepts

[[agent-sandboxing]], [[agent-permissions-and-approvals]], [[coding-agent-security]], [[agent-identity-and-credentials]], [[agent-configuration-attacks]], [[prompt-injection]], [[prompt-injection-defenses]], [[mcp-security]]

## Notable claims & data

- 93% of permission prompts approved; 84% prompt reduction from the sandbox (Anthropic telemetry).
- Gray Swan: about 0.1% single-attempt and 5-6% after 100 adaptive attempts for Claude Opus 4.7.
- Auto mode: about 83% of overeager behaviors caught, about 0.4% benign blocked, about 17% missed.
- 24 of 25 exfiltrations in the internal phish test.
- The page URL redirects: the manifest URL (`/engineering/how-we-contain-claude`) ends at `/research/how-we-contain-claude`.

## Connections

[[anthropic-configure-permissions]] documents the permission rules and sandbox settings. [[openai-sandbox]] and [[openai-agent-approvals-security]] are the Codex counterparts. [[openai-auto-review-agent-actions-without-synchronous-human]] covers the same approval-fatigue problem with a model reviewer. [[cisa-careful-adoption-agentic-ai-services]] is the joint guidance that the post cites. [[microsoft-updating-taxonomy-failure-modes-agentic-ai-systems]] reports a similar finding on HitL bypass.
