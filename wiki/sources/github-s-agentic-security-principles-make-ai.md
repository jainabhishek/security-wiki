---
title: How GitHub's agentic security principles make our AI agents as secure as possible
type: source
created: 2026-12-16
updated: 2026-12-16
author: Rahul Zhade
date: 2025-11-25
source_url: https://github.blog/ai-and-ml/github-copilot/how-githubs-agentic-security-principles-make-our-ai-agents-as-secure-as-possible/
source_path: raw/github-s-agentic-security-principles-make-ai.md
source_id: S138
publisher: GitHub Blog
evidence: vendor-claim
tags: [agents, copilot, prompt-injection, exfiltration, design-principles]
---

# How GitHub's agentic security principles make our AI agents as secure as possible

> GitHub describes the threat model and six design rules behind Copilot coding agent, as a template for teams that build their own agents.

## Summary

GitHub lists three risks for hosted agents: data exfiltration, impersonation and action attribution, and prompt injection. It then states six rules for its agent products. The rules limit what the agent can see, where it can connect, and what it can change without a human. GitHub reports how it applies each rule to Copilot coding agent and Copilot Chat. The post gives no test data, so each statement is a `vendor-claim`.

## Key points

- Threats: data exfiltration (for example a leaked write-access GitHub token), unclear whose permissions an agent uses, and prompt injection through issues and repository files.
- Rule 1, visible context: GitHub tries to strip invisible Unicode and HTML content before text reaches the agent, and shows the files that context comes from.
- Rule 2, firewall: the coding agent has a configurable network firewall. GitHub says MCP interactions bypass it automatically, a stated usability trade-off.
- Rule 3, least data: CI secrets and files outside the repository do not pass to the agent. The agent's GitHub token is revoked at session end.
- Rule 4, no irreversible change alone: the agent can only open pull requests. It cannot commit to the default branch. CI does not run on its pull requests until a human starts it.
- Rule 5, attribution: pull requests are co-committed by the initiating user and use the Copilot identity.
- Rule 6, authorized context only: only users with write access can assign the agent to an issue. The agent reads comments only from users with write access.

## Practical takeaways

- Run agent-written pull requests through the same branch protection as human ones. Do not let any agent push to the default branch.
- Require a human to start CI on agent pull requests, at least for repositories where workflows can read secrets.
- Give the agent a short-lived token that expires at session end. Do not pass CI secrets or other repositories to it.
- Restrict agent network access to an allowlist. Treat any bypass (GitHub's MCP exception) as a gap to review.
- Strip or flag invisible Unicode and hidden HTML in issues and comments before an agent reads them.
- Limit who can trigger an agent on an issue to people with write access. Ignore comments from other users on public repositories.
- Record in the commit both the person who started the agent and the agent identity.

## Entities

[[github]] · [[microsoft]]

## Concepts

[[coding-agent-security]] · [[agent-sandboxing]] · [[agent-permissions-and-approvals]] · [[agent-identity-and-credentials]] · [[prompt-injection]] · [[prompt-injection-defenses]] · [[mcp-security]] · [[repository-access-control]] · [[secrets-management]]

## Notable claims & data

- GitHub says Copilot coding agent can only create pull requests and cannot commit to a default branch.
- GitHub says Copilot-created pull requests do not run GitHub Actions until a human runs them.
- GitHub says MCP interactions bypass the agent firewall by default, to balance security and usability.
- The post gives no measurements or incident counts.

## Connections

- The rules match the Rule of Two and approval themes in [[microsoft-taxonomy-failure-modes-agentic-ai-systems-v2]] (consent hardening, zero-trust identity).
- The Copilot firewall and token revocation parallel the sandbox and internet-access controls in [[openai-codex-cloud-internet-access]].
- The invisible-Unicode and issue-text attack is studied in [[arxiv-issuetrojanbench-benchmarking-ai-coding-agents-against-malicious]] and [[arxiv-gitinject-real-world-prompt-injection-attacks-ai]].
