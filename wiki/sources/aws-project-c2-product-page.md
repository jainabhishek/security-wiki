---
title: AWS Project C2 product page (with launch post)
type: source
created: 2026-12-16
updated: 2026-12-16
author: AWS; launch post by Marc Brooker and Soonho Kong
date: 2026-11-30
source_url: https://aws.amazon.com/ai/agentic-ai/c2/
source_path: raw/aws-project-c2-product-page.md
source_id: S333
publisher: Amazon Web Services
evidence: vendor-claim
tags: [aws, project-c2, automated-reasoning, agentic-ai, concurrency, bug-finding]
---

# AWS Project C2 product page (with launch post)

> The AWS page for Project Code Confidence (C2), a gated preview that pairs agentic AI with automated reasoning to find concurrency bugs. The launch post gives the method and the numbers.

## Summary

AWS reports that Project C2 reads code and docs to infer intent, tries to prove the system matches it, and treats a mismatch as either a wrong intent or a bug. For a bug, it builds a test that triggers it in the real code, rates severity, and proposes and tests a fix. AWS says the Lean theorem prover supplies model-written proofs over all event orders. AWS reports over 800 bugs in 22 open source projects, and says it ran the method on hundreds of codebases. It covers concurrency bugs first, and access is a gated preview. These figures are AWS's own and nobody outside AWS can check them yet. AWS says the bugs are mostly reliability bugs, not the kind attackers use to steal data.

## Key points

- Claim: over 800 bugs across 22 popular open source projects, fixes shared with maintainers.
- Claim: concurrency and error-handling code hold many of the bugs.
- Examples: a Rust profiling library with 9 thread-safety bugs; an in-memory database that can lose data after a retried `fsync` clears an error flag; a Raft-based key-value store whose old leader can revoke leases (time-of-check to time-of-use).
- Each reported bug comes with a reproducing test, per the page.
- Scope today: concurrency bugs only. More bug types are "coming soon". Access: sign-up form for a gated preview.

## Practical takeaways

- Treat this as a lead, not a tool you can adopt yet. If you run distributed or multithreaded code, ask for preview access and compare its findings with your own model checker or fuzzing runs. Require a reproducing test for every reported bug before you accept it.

## Entities

[[aws]], [[lean]]

## Concepts

[[ai-vulnerability-discovery]], [[formal-verification]], [[ai-patching]], [[static-analysis]]

## Notable claims & data

- The product page is undated; the launch post is dated 2026-11-30. The page itself says the focus is reliability and concurrency, so do not read the 800-bug figure as a count of security vulnerabilities.

## Connections

The launch post is its own manifest entry: [[aws-project-c2-new-aws-technique-spots-rare]]. Same Lean-at-AWS thread: [[aws-lean-verified-software-development]], [[aws-amazon-investing-lean-focused-research-organization]]. Compare AI bug finders: [[anthropic-finding-logic-bugs-without-general-purpose-bug]].
