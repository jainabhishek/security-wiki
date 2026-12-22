# AWS Project C2 product page — Amazon Web Services (raw capture)

> Source: https://aws.amazon.com/ai/agentic-ai/c2/
> Publisher: Amazon Web Services · Date: undated (the linked launch post is dated 2026-11-30)
> Pages read: https://aws.amazon.com/ai/agentic-ai/c2/ · https://www.aboutamazon.com/news/aws/aws-project-c2-finds-bugs-ai-models-miss (launch post by Marc Brooker and Soonho Kong, 2026-11-30)
> Captured: 2026-12-16 via `tools/fetch_text.py` (both pages, full text). The product page alone is short marketing copy, so the launch post supplies the substance. Condensed paraphrase.

## Product page

- Name: Project Code Confidence (Project C2). Tagline: "Find the bugs AI models can't always detect."
- Gated preview with a sign-up form. Claim: it pairs automated reasoning with agentic AI to catch hidden bugs. AI agents work out what the code is supposed to do, and automated reasoning checks the code across millions of possible orders of events. Each bug comes with a test that reproduces it.
- Today it covers concurrency bugs in popular programming languages. More bug types and techniques are "coming soon."
- It calls the method a "Neurosymbolic AI" technique built on more than 10 years of automated reasoning at AWS.

## Launch post (AWS reports)

- AWS reports finding over 800 bugs across 22 popular open source projects (race conditions, thread-safety issues) and sharing fixes with maintainers. It also applies the method to Amazon Aurora, DynamoDB, and EBS. It says it ran the method on hundreds of codebases and found similar bugs in nearly all.
- The post says these are reliability bugs, not the kind attackers use to steal data, but still important. The bugs concentrate in error and failure handling code.
- Argument: even frontier models, in AWS's experience, cannot diagnose subtle distributed-systems bugs because there are too many orderings. Example count: Paxos can process one round among three machines in over 90,000 orders, more with lost packets and retries.
- How it works: read the code and docs to build a model of intent; try to prove the system does what it should; when a mismatch appears, either the intent is wrong (loop and refine) or a real bug exists. It then builds a test that triggers the bug in the real code, rates severity, and develops, tests, and proves a fix. The Lean theorem prover is named as the math tool for model-written proofs.
- Examples: a popular Rust profiling library with 9 local thread-safety bugs; an open source in-memory database that clears its write-error flag after a retried `fsync` and can lose data on reboot; a Raft-based key-value store whose old leader keeps revoking leases after losing leadership (a time-of-check to time-of-use bug).
- Access: limited customers first, with plans to expand.
