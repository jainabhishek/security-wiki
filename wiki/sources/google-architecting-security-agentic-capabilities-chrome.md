---
title: Architecting Security for Agentic Capabilities in Chrome
type: source
created: 2026-12-16
updated: 2026-12-16
author: Nathan Parker (Chrome security team, Google)
date: 2025-12-08
source_url: https://blog.google/security/architecting-security-for-agentic/
source_path: raw/google-architecting-security-agentic-capabilities-chrome.md
source_id: S114
publisher: Google (Chrome Security Team)
evidence: vendor-claim
edition: Gemini in Chrome agentic preview, December 2025
models: []
as_of:
status:
superseded_by: []
tags: [browser-agents, user-alignment-critic, origin-sets, dual-llm, camel, spotlighting]
---

# Architecting Security for Agentic Capabilities in Chrome

> Google's Chrome team describes a layered defense for a browser agent: a separate critic model, origin gating, user confirmations, an injection classifier, and automated red teaming.

## Summary

Chrome names indirect prompt injection as the main new threat to agentic browsers. Its defense has five layers. A User Alignment Critic (a separate model that sees only action metadata) vetoes actions that do not serve the user's goal. Agent Origin Sets limit the agent to the web origins that relate to the task. Deterministic and model-based checks ask the user before sensitive actions. A classifier scans pages for injection. Automated red teaming tests the whole stack.

The post gives no attack success rates. All claims are design statements by the vendor, so the label is `vendor-claim`. The first release implements only the read-writable origin set, not the full gating design.

## Key points

- The critic follows the dual-LLM pattern and Google DeepMind's CaMeL research. It cannot see raw web content, so a page cannot poison it.
- Two origin sets per session: read-only and read-writable. Data from the readable set can go only to writable origins.
- A deterministic check limits model-generated URLs to known, public URLs.
- Confirmations: sensitive sites (a deterministic list), sign-in through Google Password Manager (the model never sees stored passwords), and consequential actions such as payments and messages.
- A prompt-injection classifier runs in parallel with planning. Google says it "cannot flag everything".
- Chrome's Vulnerability Rewards Program pays up to USD 20,000 for breaches of the agent security boundaries.

## Practical takeaways

1. For a browser or computer-use agent, add a second model that approves each action. Give it only the action, the goal, and metadata, never the untrusted page text.
2. Limit which sites an agent can read and which it can write to, per task. Block navigation to new sites unless a check approves it.
3. Allow the agent to open only known public URLs that it builds itself. Block URLs that could carry private data in a query string.
4. Never give the model a password. Let the host application fill in sign-in details after a user confirmation.
5. Keep a deterministic list of sensitive sites that always needs user confirmation.
6. Run a prompt-injection classifier on every page and tool result, and treat it as one layer.
7. Build an automated red-team set of malicious pages, and track attack success rate for each change.

## Entities

[[google]], [[google-deepmind]]

## Concepts

[[prompt-injection]], [[prompt-injection-defenses]], [[agent-permissions-and-approvals]], [[agent-sandboxing]], [[ai-red-teaming]], [[coding-agent-security]], [[llm-application-security]]

## Notable claims & data

- The post states a bounty of up to USD 20,000 for boundary breaches.
- No figure for attack success rate or critic veto rate is given.

## Connections

[[google-re-securing-ai-frontier]] is the wider Google strategy post that sits above this design. [[openai-auto-review-agent-actions-without-synchronous-human]] and [[anthropic-contain-claude-across-products]] describe similar separate-reviewer designs (Auto-review, auto mode classifier). [[owasp-top-10-agentic-applications-2026]] covers goal hijack (ASI01) and trust exploitation (ASI09), which these layers target.
