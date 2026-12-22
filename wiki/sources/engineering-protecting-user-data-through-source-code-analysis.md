---
title: Protecting user data through source code analysis at scale
type: source
created: 2026-12-16
updated: 2026-12-16
author: Steven Hsieh, Mudita Khurana
date: 2025-02-18
source_url: https://engineering.fb.com/2025/02/18/security/protecting-user-data-through-source-code-analysis/
source_path: raw/engineering-protecting-user-data-through-source-code-analysis.md
source_id: S038
publisher: Engineering at Meta
evidence: vendor-claim
tags: [meta, static-analysis, zoncolan, pysa, taint-analysis, scraping]
---

# Protecting user data through source code analysis at scale

> How Meta's Anti-Scraping team turns attack-vector rules into taint-analysis checks (Zoncolan, Pysa) that run on its whole codebase before launch.

## Summary

Meta runs in-house static analysis tools, Zoncolan for Hack and Pysa for Python. The tools track data flow from sources to sinks. The Anti-Scraping team writes rules in which a user-controlled parameter (a source) flows back to the user (a sink). A flagged endpoint gets a fix such as a cap on result count. Meta states that static analysis cannot stop all scraping.

## Key points

- Rule model: sources, sinks, and an issue when data can flow from one to the other.
- Example: an unbounded `count` parameter lets a scraper pull an entire follower list in one request. Fix: `min(count, MAX_FOLLOWERS_RESULTS)`.
- In-house tools allow custom rules, and findings reach teams before launch.
- Limits: scrapers imitate real users, so analysis alone is not enough. Meta reports no detection numbers in this post.

## Practical takeaways

- Write custom taint rules (for example in CodeQL or Semgrep) for your own abuse cases, not only for generic bugs such as SQL injection.
- Cap page size and result counts on every API parameter that a client controls.
- Pair code rules with rate limiting and abuse detection. Static rules do not replace them.

## Entities

[[meta]], [[codeql]]

## Concepts

[[static-analysis]], [[secure-coding]], [[secure-by-design]]

## Notable claims & data

None with numbers. The post is a design description by Meta, with no measured results.

## Connections

Related Meta engineering source: [[engineering-llms-key-mutation-testing-better-compliance]].
