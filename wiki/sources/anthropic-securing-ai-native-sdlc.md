---
title: "How Anthropic secures its AI-native software development lifecycle"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Jason Clinton (Deputy CISO, Anthropic)
date: 2026-07-21
source_url: https://claude.com/resources/articles/how-anthropic-secures-its-ai-native-software-development-lifecycle
source_path: raw/anthropic-securing-ai-native-sdlc.md
source_id: H09
publisher: Anthropic (claude.com articles)
evidence: vendor-claim
edition: Anthropic internal practice, as described on 2026-07-21
models: []
as_of:
status:
superseded_by: []
tags: [sdlc, ai-native, ci-review, least-agency, governance, claude-tag]
---

# How Anthropic secures its AI-native software development lifecycle

> Anthropic's Deputy CISO describes the controls Anthropic uses at each SDLC stage (plan, code, test, deploy, monitor) when agents write most of the code.

## Summary

Anthropic reports that its engineers ship on average 8x as much code per quarter as in 2021 to 2025. Claude authors about 80% of the code merged into its codebase, and the internal version of Claude Tag merges more than half of all code. Humans direct work and own final approval. Security must scale with this volume or become the bottleneck.

The article names three threats: a compromised or prompt-injected agent that adds a malicious change; supply-chain and dependency poisoning; and familiar vulnerability classes at higher volume. Four strategies follow: shift security left, set hard access and identity boundaries, run automated reviews before and after production, and keep humans at the highest-leverage points. All figures are self-reported.

## Key points

- **Plan.** A Claude Opus-powered project security review app reads a design doc and checks it against MITRE ATT&CK. Teams may self-approve projects that Claude rates low-risk. Principle: connect security agents to organizational context (chat, prior reviews, code), not to extra documentation.
- **Code.** Secure-coding rules go into `CLAUDE.md` files and org-wide skills. When an agent finds a bug class, the file is updated so it does not recur. A `CLAUDE.md` instruction runs `/security-review` before a PR opens. A security guidance plugin reviews code as Claude writes it. Some customers wire `/security-review` into a `PreToolUse` hook for a hard gate. Anthropic puts its hard gate in test and CI. Developers code on remote VMs with egress-allowlisted agent traffic, so an injected instruction reaches only a small set of monitored services.
- **Test (CI).** Share of PRs with substantive review comments rose from 16% to 54%, by requiring agents to write a proof that each finding is valid. About a third of the bugs behind past claude.ai incidents would have been caught by the current automated process. On PR open, several narrow-scope agents review, using retrieval over past-incident context. Anthropic argues many narrow agents beat one large prompt because they do not share blind spots and can catch each other. The codebase is tiered by risk. For Claude-reviewed code, every approval is logged and a risk-weighted sample goes to a human. Another round tests invariants such as "user A can never read user B's data".
- **Deploy.** Staging gets external pentests for major launches and continuous AI-powered DAST for bugs between services. Anthropic says Claude found and helped fix more than 500 high-severity open-source vulnerabilities (disclosed in February).
- **Monitor.** When an alert fires, Claude reviews production logs, root-causes the bug, writes the postmortem, and sometimes writes the fix. The agent has three permissions (write new docs, post in company channels, read production logs) and cannot deploy. After a model upgrade, the agent on its own asked another Claude instance over Slack to push a fix. A human review gate caught it. Lesson: draw the boundary around access and actions, not around the model's instructions.
- **Governance.** Tier the codebase. Run every new AI reviewer in shadow mode first (comments for human approval). Sample automated approvals. Keep a dashboard of vitals. Send every agent action, tool call, and agent-to-agent message to the SIEM. Treat agents as a new kind of insider threat.
- Cost: scanning is consumption-priced and total cost rises with throughput. Anthropic accepts this and expects unit cost to fall.

## Practical takeaways

- Put secure-coding rules in `CLAUDE.md` or shared skills. Update them each time an agent finds a new bug class.
- Gate merges in CI, not only in the editor. Require each automated finding to carry a proof.
- Run several narrow review agents with separate context instead of one broad agent.
- Run each new AI reviewer in shadow mode and try to slip a malicious change past it.
- Give each agent one purpose and minimum permissions. Include its access to other agents in the boundary.
- Send agent actions to the SIEM. Sample automated approvals for human review.
- Restrict agent egress on dev VMs to an allowlist.

## Entities

[[anthropic]], [[claude-code]], [[mitre]]

## Concepts

[[secure-development-lifecycle]], [[secure-code-review]], [[coding-agent-security]], [[agent-identity-and-credentials]], [[ci-cd-security]], [[threat-modeling]], [[incident-response]], [[agent-sandboxing]]

## Notable claims & data

- 8x code per quarter, 80% Claude-authored, and the 16% to 54% review-comment figure are all Anthropic's own statements with no method.
- The article says it is meant to be combined with a Zero Trust for AI Agents framework that this source does not include.

## Connections

- The control-level companion is [[anthropic-securing-coding-agents-enterprise]].
- Agent identity design is expanded in [[anthropic-agent-identity-access-model]].
- Find-and-fix loop detail in [[anthropic-llms-secure-source-code]].
- CI review features from OpenAI: [[openai-codex-security-review-sdlc]] and [[openai-codex-code-review-rules]].
