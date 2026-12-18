# Project C2: new AWS technique spots the rare bugs the most advanced models miss — Amazon (aboutamazon.com) (raw capture)

> Source: https://www.aboutamazon.com/news/aws/aws-project-c2-finds-bugs-ai-models-miss
> Publisher: Amazon (aboutamazon.com; Marc Brooker, VP and Distinguished Engineer; Soonho Kong, Principal Applied Scientist) · Date: 2026-11-30
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200; whole page read, 7 min post). The manifest says WebFetch; `fetch_text.py` worked. Condensed paraphrase.

## Key takeaways (as listed on the page)

- Project Code Confidence (Project C2) combines large language models with automated reasoning (mathematical logic that proves, disproves, or analyzes system behavior) to find hard bugs.
- AWS reports over 800 bugs across 22 popular open-source projects, with fixes shared with maintainers.
- AWS opens Project C2 to select customers, with later expansion. Sign-up page: aws.amazon.com/ai/agentic-ai/c2/.

## Introduction

- AWS tested the approach on 22 open-source projects (bugs from complex race conditions to thread-safety issues) and applies it to Amazon Aurora, Amazon DynamoDB, and Amazon Elastic Block Store (EBS).
- The tool needs no AI or automated reasoning expertise, and can examine a single library or a whole distributed system.

## How much damage can these bugs do

- In 2015 AWS saw a one-in-a-million error happen a few times a second. Now such errors happen thousands of times a second, and agents will raise the load.
- These are reliability bugs, not the vulnerability bugs attackers use, but equally important. They cluster in code that handles errors and failures. More agentic automation raises the need for low bug density.

## What today's best models miss and why

- Concurrent and distributed systems have huge numbers of event orderings (the post compares them to the 8 x 10^67 orders of a card deck). A single Paxos round among three machines can run in over 90,000 orders before lost packets, retries, and duplicates are added.
- AWS says that even frontier-model agents cannot diagnose and fix subtle distributed-systems bugs, because there are too many variables and orders.
- C2 combines neural models with mathematical tools such as the Lean theorem prover (the post links the Amazon Lean FRO investment). A model writes a proof of what can happen under every possible order, which generalizes without trying every order.
- Other tools rely on known patterns (static analysis, security scanners) or an AI model's raw judgment (AI code review, coding agents, AI security agents).
- C2 process: read the code and documents to build a statement of intended behavior; try to prove that the system as built matches it. A mismatch means either the intent is wrong (so the system loops and improves it) or a real bug exists. For a real bug it builds a test that exercises the bug in the real implementation, rates severity, then develops, tests, and "proves" a fix. The service adds retries, guardrails, and parallelization.
- The post does not name the Lean version, the properties proved, or the assumptions behind these proofs.

## Real bugs in widely used projects

- A Rust performance profiling library: nine local thread-safety bugs, including one that could panic the reporting thread and lose later data.
- Example 1, an in-memory database: after a failed durable write (fsync) the database sets an error flag and refuses writes. A background retry can clear the flag when the second attempt succeeds, but on Linux the second success covers only new data after the failure, so critical data can be lost on reboot.
- Example 2, an open-source Raft-based key-value store: the leader revokes expired leases in batches and checks leadership once per batch. A leader that loses leadership mid-batch can revoke leases that a new leader already reassigned. This is a time-of-check to time-of-use bug and could, for example, give a cluster two payment processors and double-charge customers.
- AWS says it ran C2 on hundreds of codebases and found similar bugs in nearly all. Every report includes a reproduction (often an automated test) and a tested patch.

## Where next

- More automated reasoning techniques from bug finding to regression testing.
