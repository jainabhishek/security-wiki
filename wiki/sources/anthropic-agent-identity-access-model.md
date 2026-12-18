---
title: "Agent identity in Claude Tag: a new access model for autonomous, team-wide AI"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Noah Zweben
date: 2026-06-24
source_url: https://claude.com/resources/articles/agent-identity-access-model
source_path: raw/anthropic-agent-identity-access-model.md
source_id: H01
publisher: Anthropic (claude.com articles)
evidence: docs
edition: Claude Tag (Claude in Slack), as described on 2026-06-24
models: []
as_of:
status:
superseded_by: []
tags: [agent-identity, access-control, claude-tag, least-privilege]
---

# Agent identity in Claude Tag: a new access model for autonomous, team-wide AI

> Anthropic describes how Claude Tag (Claude in Slack) gives the agent its own admin-managed accounts, instead of acting with the credentials of whoever tags it.

## Summary

Anthropic says an agent that acts "as the user" breaks down in shared channels, because no single person's permissions are the right ones. The article describes the "agent identity" model. Claude holds its own account in each connected system. It posts to Slack as the Claude app, opens pull requests as the Claude GitHub App, and queries the data warehouse through an admin-provisioned service account.

Admins set a workspace-wide baseline identity. Each channel inherits it and can override it. The question changes from "what can this user do?" to "what can this agent do in this compartment?". The article also lists planned features: just-in-time credential grants and an identity-aware overlay.

## Key points

- Anthropic cites task length doubling about every four months. Agents now schedule their own work and react to events after the requester logs off.
- Each private channel gets its own identity. Public channels share one workspace identity. Access and memory stay isolated per channel.
- Admins configure repository access (read and write scope), connectors, skills, plugins, and standing instructions per channel.
- Connectors can use different API keys for the same service. Example: a read-only warehouse key in general channels and a write key in a private data-team channel.
- By default anyone in a channel can tag Claude. Admins can scope a channel profile to its least-privileged member. On Enterprise plans, role-based access control (RBAC) can limit who may invoke Claude.
- Direct messages run under the individual user's claude.ai account, with that user's connectors and credentials.
- Anthropic stores connection credentials separately. It injects them at the network boundary at request time. It blocks outbound traffic to hosts the admin has not allowed.
- Routines, memory writes, and network calls made with agent credentials are logged. The agent's service accounts also leave records in each connected system's own logs.
- Revoking one identity cuts the agent's access everywhere it was used.
- Planned (not shipped when the article was written): just-in-time grants for one sensitive action, and an overlay that requires both the channel profile and the requesting user's own permissions to allow an action.

## Practical takeaways

- Give each AI agent its own service account or app identity in GitHub, Slack, and the data warehouse. Do not reuse a person's token.
- Start with a baseline profile in a few channels. Review the audit trail. Then widen access one grant at a time.
- Use separate read-only and write credentials for the same service. Attach the write credential only to a small private channel.
- Keep personal or team-specific tools in direct messages, not in shared channels.
- Log agent actions in the connected systems' own logs, so you can tell agent actions from human actions.

## Entities

[[anthropic]], [[github]]

## Concepts

[[agent-identity-and-credentials]], [[coding-agent-security]], [[repository-access-control]], [[agent-permissions-and-approvals]]

## Notable claims & data

- Anthropic reports that the page is a design description. The shipped behavior and the "planned" items are mixed in one article, so check the current product documentation before you rely on a feature.
- The task-length doubling figure is cited without a method in this article.

## Connections

- Extends the identity controls in [[anthropic-securing-coding-agents-enterprise]] (agent runs as its own GitHub App) and [[anthropic-securing-ai-native-sdlc]] (single-purpose agent identities).
- Matches the OpenAI view in [[openai-agent-security-enterprise]] and [[openai-securing-persistent-agents-openclaw]] that agents need identities separate from users.
