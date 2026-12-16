---
title: "Project C2: new AWS technique spots the rare bugs the most advanced models miss"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Marc Brooker, Soonho Kong
date: 2026-11-30
source_url: https://www.aboutamazon.com/news/aws/aws-project-c2-finds-bugs-ai-models-miss
source_path: raw/aws-project-c2-new-aws-technique-spots-rare.md
source_id: S280
publisher: Amazon (aboutamazon.com)
evidence: vendor-claim
edition: Project C2 announcement, re:Invent 2026 (limited customer access)
models: []
as_of:
status:
superseded_by: []
tags: [aws, project-c2, automated-reasoning, lean, concurrency, bug-finding]
---

# Project C2: new AWS technique spots the rare bugs the most advanced models miss

> AWS describes Project C2, a service that pairs LLM agents with automated reasoning (including the Lean theorem prover) to find rare concurrency and distributed-systems bugs, and reports over 800 bugs in 22 open-source projects.

## Summary

AWS reports that Project Code Confidence (C2) finds bugs in race-prone code that plain AI code review misses. The tool builds a statement of what the code should do, tries to prove the code matches it, and turns each mismatch into a failing test, a severity rating, and a tested fix. AWS reports over 800 bugs in 22 open-source projects and says the approach found similar bugs in nearly all of hundreds of codebases. These are reliability bugs, not attacker-facing vulnerabilities. Nobody outside AWS has checked the numbers, and the post gives no Lean version or proof assumptions.

## Key points

- Method: read code and docs, state the intended behavior, try to prove the implementation matches it, then build a test that shows the bug in the real code, rate severity, and produce a tested fix.
- Reason given for the approach: concurrent and distributed code has huge numbers of event orderings (a single three-machine Paxos round can run in over 90,000 orders). AWS says frontier-model agents cannot reason over that many cases.
- Use of Lean: a model writes a proof of what can happen under every possible order. The post links to Amazon's Lean FRO investment.
- Results (AWS): over 800 bugs in 22 open-source projects; nine thread-safety bugs in a Rust profiling library; a durable-write bug in an in-memory database (a retried flush can clear an error flag while earlier data is still unsaved); a leader-lease TOCTOU bug in a Raft-based key-value store.
- AWS also uses it on Aurora, DynamoDB, and EBS.
- Access: select customers first, wider later.
- AWS says each report includes a reproduction and a tested patch.

## Practical takeaways

- Scope: this targets concurrency and failure-handling bugs, not injection or authentication bugs. Use it next to, not instead of, a security scanner.
- If you run distributed or multithreaded code, focus review and tests on error and failure paths. AWS says the bugs cluster there.
- Ask any vendor that says "proved" for the tool and version, the property proved, the code covered, and the assumptions, as CLAUDE.md requires. The post gives none of these.
- Ask for a failing test with each AI-found concurrency bug. AWS says every C2 report has one.
- You cannot buy this today unless AWS admits you to the program. Treat it as a design example.

## Entities

[[aws]], [[lean]], [[lean-fro]]

## Concepts

[[formal-verification]], [[ai-assisted-formal-verification]], [[proof-trust-base]], [[specification-gap]], [[ai-vulnerability-discovery]], [[ai-patching]]

## Notable claims & data

- `vendor-claim`: over 800 bugs in 22 projects; similar bugs in "nearly all" of hundreds of codebases. No count of confirmed or accepted bugs is given.
- The post uses "proof" and "proving the correctness of a fix" with no scope. Under the wiki's rule, treat these as unscoped: no Lean version, checker, property, or assumptions are stated.
- The 2015 anecdote (a one-in-a-million error a few times a second, now thousands of times a second) is AWS's own observation.

## Connections

Related AWS pages: [[aws-amazon-investing-lean-focused-research-organization]], [[aws-lean-verified-software-development]], [[aws-project-c2-product-page]]. Lean background: [[lean-fro]]. The Lean kernel bug that affects any Lean-based proof claim: [[lean-postmortem-kernel-soundness-bug-14576]].
