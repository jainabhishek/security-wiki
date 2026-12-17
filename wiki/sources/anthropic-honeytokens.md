---
title: honeytokens (reference implementation)
type: source
created: 2026-12-16
updated: 2026-12-16
author: Anthropic
date: 2026-09-29 (manifest: last push)
source_url: https://github.com/anthropics/honeytokens
source_path: raw/anthropic-honeytokens.md
source_id: S133
publisher: Anthropic (github.com/anthropics)
evidence: docs
edition: main branch at 2026-12-16 (single commit); marked "Not maintained"
tags: [honeytokens, inference-hooks, rust, canary, agent-containment, anthropic]
---

# honeytokens (reference implementation)

> The open-source Rust server that blocks a Claude request when its transcript contains a planted decoy string, as described in the Anthropic honeytokens post.

## Summary

The repository is a single Rust file (about 400 lines) that answers Claude's Inference hooks API. Anthropic sends the transcript of each governed request before the model sees it. The server searches the body for any string in a token list and returns `deny` or `allow`. The README says it is a reference implementation, "not maintained and not accepting contributions". It covers build, token format, exposing the endpoint safely, connecting it to an organization, secret rotation, and the trade-off of echoing the token in the error.

## Key points

- Tokens: 8 to 256 printable ASCII characters, no spaces, none of `" \ / < > &`. Matching is exact and case-sensitive. Use long random strings, for example `openssl rand -hex 16`.
- The signature check (Standard Webhooks, secret `whsec_...`) is always on. A bad signature gets `401`.
- Anthropic calls only a public `https://` URL on port 443 with a public CA certificate, with no redirects. Put a TLS proxy in front, and allow only Anthropic's range `160.79.106.0/24`.
- The README warns: if the endpoint is stuck, a failed request goes to the model unscreened under the default failure handling ("Allow the request"). Enough failures trip a circuit breaker that stops screening until reset.
- Failure handling "Block the request" blocks users during secret-rotation gaps. The README gives a safe order: turn "Enforce verdicts" off, wait a minute, rotate, restart, turn it on. Prompts are not screened while it is off.
- By default the deny message includes the token, so a parent agent that sees a subagent's error is also blocked. The cost is that anyone reading the error learns the token. `--no-echo-token` removes it.
- Up to about 1.5 GiB of memory at the default 16 threads (64 MiB per request body).
- Speed guide: about 15 ms for a 4 MB transcript on one connection (about 250 to 300 MB/s) on a shared 2.6 GHz machine, with 16 tokens.
- The server never logs token values or transcript contents.

## Practical takeaways

- Use this only if you are a Claude Enterprise customer with Inference hooks. Otherwise copy the idea: decoy secrets outside the sandbox with alerts on use.
- Generate tokens with `openssl rand -hex 16`, keep the token file out of the agent's reach, and rotate on a schedule.
- Put the server behind a TLS proxy with the `160.79.106.0/24` allowlist, and raise the nginx body limit to 64 MB.
- Decide the failure mode on purpose: "Allow the request" keeps work moving but lets requests through unscreened on failure; "Block the request" is safer but stops work.
- Do not use `--no-echo-token` if you need subagent blocks to stop the parent agent too. Use it if your logs are widely readable.
- Because the project is unmaintained, review the code (about 400 lines) before you run it, and plan your own fixes.

## Entities

[[anthropic]], [[claude-code]].

## Concepts

[[agent-sandboxing]], [[coding-agent-security]], [[secrets-management]], [[incident-response]].

## Notable claims & data

- The performance figures are the maintainer's rough guide, from one shared machine.
- Repository state on the read date: 1 commit, 71 stars, 13 forks. The manifest date (2026-09-29) comes before the blog post date (2026-12-03).

## Connections

- Implements the method in [[anthropic-containing-ai-agents-honeytokens]].
