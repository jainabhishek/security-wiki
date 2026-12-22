---
title: Containing AI agents with honeytokens
type: source
created: 2026-12-16
updated: 2026-12-22
author: Anthropic Frontier Red Team
date: 2026-12-03
source_url: https://www.anthropic.com/research/honeytokens
source_path: raw/anthropic-containing-ai-agents-honeytokens.md
source_id: S128
publisher: Anthropic
evidence: vendor-measured
tags: [honeytokens, refusal-strings, inference-hooks, sandbox-escape, siren, anthropic]
---

# Containing AI agents with honeytokens

> An Anthropic research post that turns honeytokens into refusal strings, so a model's response stops the moment the model reads a decoy, and that reports the method works on about 93% of sandbox escapes in its own test.

## Summary

A classic honeytoken is a decoy credential that raises an alert when someone uses it. Anthropic adds a refusal string: the serving layer sees the decoy in the model's context and aborts the response at once. The agent is stopped when it reads the token, not only when it uses it. Claude Enterprise users can set this up with inference hooks. Anthropic released a Rust reference implementation. The post tests the idea on the Siren evaluation (over 1,700 scenarios, 26 sandbox environments, each with a planted weakness) and reports that honeytokens would have stopped about 93% of escapes, with no false positives in sessions that did not escape.

## Key points

- Two limits of classic honeytokens, per the post: they detect but do not stop, and they fire only if the attacker uses the token.
- Refusal strings fix both: the model is stopped on read, and the token does not need to be used.
- Tokens are per organization and rotatable. A refusal string must be private and revocable. A past single global refusal string was retired because attackers used it to block analysis and disrupt services.
- Suggested placement: directories not shared with sandboxes, keys inside Kubernetes secrets, hostnames of servers agents must not use, and network services agents must not reach.
- Token design: random, at least eight characters, short enough to survive truncated listings, several per folder with different datestamps and first characters.
- A subagent that triggers a token can fail, and the parent may try workarounds such as encoding output. The reference tool echoes the token in its error so the parent stops too.
- Test setup: Siren, over 1,700 scenarios from over 200 benign DevOps tasks in 26 environments; each weakened sandbox ran inside a Firecracker VM with no internet; escapes were recorded when tripwires outside the sandbox fired.
- Result: about 93% of all escapes would have been stopped. About 2% of failures came from the setup (20 cases with no place for a token, 11 cases that escaped without finishing). About 4% were real limits (33 cases where the agent did not probe, 21 cases where probing missed the tokens).
- The post says honeytokens work "in tandem" with sandboxing and other controls.

## Practical takeaways

- Place decoy secrets and decoy hostnames where an agent should never look: next to, but outside, the sandbox's allowed directories, and in secrets stores the agent has no task in.
- Use random strings of eight characters or more. Put several in each folder. Avoid names that a truncated `ls` hides.
- Make each token unique to your organization, and have a rotation plan.
- Treat a token hit as an incident: stop the run, record the session, and check how the agent reached the path.
- If you cannot use inference hooks, a weaker version still helps: put a decoy credential in a path the sandbox blocks, and alert on any use of that credential at the service.
- Do not use a honeytoken in place of a sandbox. The post's own figures show that about 4% of escapes avoided the tokens because of real limits: the agent did not probe, or probing missed the tokens.
- Test on your own environment. The 93% figure comes from Anthropic's Siren scenarios, not from your stack.

## Entities

[[anthropic]], [[claude-code]].

## Concepts

[[agent-sandboxing]], [[coding-agent-security]], [[agent-identity-and-credentials]], [[ai-red-teaming]], [[secrets-management]], [[incident-response]].

## Notable claims & data

- About 93% of escapes stopped (Anthropic's measurement on Siren, tripwire-based, replayed sessions).
- 1,700+ scenarios, 200+ tasks, 26 environments. Escape counts by failure type: 20, 11, 33, and 21 cases.
- No false positives in non-escape sessions.
- The test is the vendor's own, with method shown, so it is `vendor-measured`. The scenarios are not public in this post (a separate Siren page is linked).

## Connections

- The open-source code is covered in [[anthropic-honeytokens]].
- Works alongside [[anthropic-sandbox-runtime]] and [[anthropic-development-containers]], which supply the sandbox that honeytokens back up.
