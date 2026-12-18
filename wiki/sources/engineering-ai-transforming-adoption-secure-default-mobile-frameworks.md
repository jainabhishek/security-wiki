---
title: How AI Is Transforming the Adoption of Secure-by-Default Mobile Frameworks
type: source
created: 2026-12-16
updated: 2026-12-16
author: Tanu Jain, Alex Kube, Timotej Kapus (Meta)
date: 2025-12-15
source_url: https://engineering.fb.com/2025/12/15/android/how-ai-transforming-secure-by-default-mobile-frameworks-adoption/
source_path: raw/engineering-ai-transforming-adoption-secure-default-mobile-frameworks.md
source_id: S023
publisher: Engineering at Meta
evidence: vendor-claim
tags: [meta, android, secure-by-default, llm-codemod, intents, securelinklauncher]
---

# How AI Is Transforming the Adoption of Secure-by-Default Mobile Frameworks

> Meta describes its secure-by-default Android frameworks, the SecureLinkLauncher example, and an LLM loop that migrates call sites to them.

## Summary

Meta's Product Security team wraps risky OS functions in frameworks that are the easy choice for developers. The post gives three design principles, then shows SecureLinkLauncher (SLL), which blocks Android intent hijacking by checking the target scope before it calls `startActivity()`.

To move existing code to SLL, Meta uses a Llama model (`llama4-maverick-17b-128e-instruct`) in a loop. The model gets 10 to 20 lines around a call site and returns a migrated snippet. Lint, compile, and format checks run with and without the change. Errors return to the model for up to five tries. A human reviews each patch. The post gives no accuracy or adoption numbers. All claims are Meta's.

## Key points

- Three principles: the secure API resembles the existing API; build on public and stable APIs only; cover the most users, not the most security use cases.
- Lessons come from 10+ years and about 15 frameworks for Android and iOS.
- SLL scopes: Family, Same-key, Internal, Third-party.
- The model runs with a retry limit of five. After five failures, it gives up.
- Validation reports only the difference between the "before" and "after" runs.
- Meta admits wrong-scope and wrong-syntax errors still happen.

## Practical takeaways

- Wrap a risky platform API once (for example, intent launch, HTML rendering, or file open) and make the wrapper look like the original call. Then a codemod can switch call sites mechanically.
- Add a lint rule that flags direct use of the risky API, and point its message at the wrapper.
- Use an LLM only for the judgment part of a migration (here, picking the scope). Keep imports and dependency edits as small deterministic "actions".
- Run lint, build, and the nearby tests before and after each AI patch. Send the differences back to the model. Set a retry limit (Meta uses five).
- Keep a code owner in the loop. Meta submits each patch for human review.
- For Android senders, set an explicit target package or use a wrapper scope so an intent with sensitive extras cannot reach another app.

## Entities

[[meta]], [[google]]

## Concepts

[[secure-by-design]], [[ai-patching]], [[secure-coding]], [[static-analysis]]

## Notable claims & data

- About 15 secure-by-default frameworks over 10+ years (Meta's figure).
- The AI prompt uses 10 to 20 lines before and after a call site.
- Retry loop: five attempts, then give up.
- Meta links this work to AutoPatchBench, a benchmark for AI patch generators.

## Connections

- [[engineering-patch-me-if-you-can-ai-codemods]] is a podcast show note about the same program.
- [[engineering-zoncolan-static-analysis-prevent-security-issues]] is Meta's static analysis that finds the unsafe patterns that these frameworks remove.
