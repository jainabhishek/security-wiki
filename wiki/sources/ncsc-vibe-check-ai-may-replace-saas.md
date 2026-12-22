---
title: "Vibe check: AI may replace SaaS (but not for a while)"
type: source
created: 2026-12-16
updated: 2026-12-18
author: Dave Chismon (UK NCSC, CTO for Architecture)
date: 2026-03-24
source_url: https://www.ncsc.gov.uk/blogs/vibe-check-ai-may-replace-saas-but-not-for-a-while
source_path: raw/ncsc-vibe-check-ai-may-replace-saas.md
source_id: S208
publisher: UK National Cyber Security Centre
evidence: community-guide
edition: NCSC blog post, 2026-03-24 (opinion piece by a named author, not formal NCSC guidance)
tags: [ncsc, vibe-coding, saas, ai-generated-code, policy]
---

# Vibe check: AI may replace SaaS (but not for a while)

> An NCSC technical director argues that cheap AI-written software will change buy-or-build choices, and asks the security community to shape the safeguards now.

## Summary

The post is an opinion piece, not formal guidance. The author expects vibe coding to spread along three axes: how complex the service is, how important it is, and how risk-averse the organisation is. He says today's AI code is far from perfect and that the advice "all AI code must be reviewed by a human" will not hold for firms that build aggressively. He lists safeguards the security field needs: secure-by-default code from models, trusted model provenance, AI review of code, deterministic limits on what code can do, and hosting platforms that contain poor code. He gives no data. The label `standard` applies only because the NCSC is a government body.

## Key points

- SaaS moved patching and hosting to providers but left costs, poor fit, and security features locked in higher tiers (logging, monitoring, single sign-on, MFA).
- Vibe coding can replace simple non-core SaaS. Example: a startup replaced a tool in a couple of hours after a renewal quote at twice the price.
- Spread follows three axes: complexity, importance, and organisational risk aversion.
- Blanket human review of AI code is "creaking at the seams". Unreviewed AI code in production will be common within about 5 years, in the author's view.
- Named risks today: poor code, weak security, and slopsquatting.
- Wanted safeguards: secure-by-default model output, model provenance, AI code review, deterministic architecture that limits what code can do, and hosting platforms that tolerate poor code.
- AI could also do hygiene (docs, tests, fuzzing, threat models), keep URL allow-lists, and help rewrite critical code in a memory-safe language.
- The author does not advise anyone to start vibe coding. Risks are beyond most organisations' tolerance today.

## Practical takeaways

- Set a written policy for AI-built internal tools: who may build them, what data they may touch, where they run, and who owns them. Tools built in an afternoon still need an owner.
- Host AI-written tools on a platform that enforces limits outside the code: network allow-lists, least-privilege credentials, and no production secrets.
- Give small, fast projects the same test, scan, and documentation baseline as core projects. Let AI generate the tests and docs.
- Keep a URL or egress allow-list for each tool.
- Plan now for reviews that cannot cover every AI change: automated checks and runtime limits must carry more weight.

## Entities

[[ncsc-uk]]

## Concepts

[[ai-generated-code-risks]], [[package-hallucination]], [[secure-by-design]], [[memory-safety]], [[secure-code-review]], [[agent-sandboxing]]

## Notable claims & data

- The author predicts, and gives no measurements. Claims about productivity and startup cases are anecdotes.
- The post names slopsquatting and "horrific security" in vibe-coded output as current problems, with links to news articles.
- The NCSC has other vibe coding pieces: see [[ncsc-vibe-coding-spectrum-approach-ai-assisted-software]] and [[ncsc-prompt-injection-not-sql-injection]].

## Connections

- Extends the NCSC line in [[ncsc-vibe-coding-spectrum-approach-ai-assisted-software]].
- Names the risk measured in [[arxiv-range-shrinks-threat-remains-re-evaluating-llm]].
- Related to the OpenSSF and CNCF guide "Securing Open Source in the Age of AI" (S199, not captured).
