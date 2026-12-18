---
title: "Agentic Hacks, Real Proofs: Inside Google's PageBreak Project"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Michal Bentkowski (Google Product Security)
date: 2026-09-24
source_url: https://blog.google/security/agentic-hacks-real-proofs-inside-googles-pagebreak-project/
source_path: raw/google-agentic-hacks-real-proofs-inside-google-s.md
source_id: S241
publisher: Google (Security Blog)
evidence: vendor-claim
models: ["Gemini 3.1 Pro", "Gemini 3.5 Flash"]
as_of: 2026-12-16
tags: [ai-vulnerability-discovery, validation, xss, web-security, google, secure-by-design]
---

# Agentic Hacks, Real Proofs: Inside Google's PageBreak Project

> Google describes PageBreak, an internal agent that finds web vulnerabilities and sends a report only after a non-AI validator confirms the flaw by running a real payload.

## Summary

PageBreak is a Google Product Security agent for first-party web applications. It began as a pilot in November 2025 and became a project in January 2026. Most of its use runs on Gemini models. It sends a finding to a product team only after a hand-written validator confirms it against a running environment. Google reports a near-zero false positive rate and more than 500 XSS vulnerabilities found. On applications built with Google's high-assurance web frameworks, PageBreak found only 2 XSS bugs across hundreds of applications (as of 2026-09-04).

## Key points

- Problem: LLM scanners send "AI slop" (unverified hypotheses) that overloads product teams.
- Fix: deterministic validators that execute a real payload. They cover XSS, SQL injection, path traversal, remote code execution, and SSRF.
- Unverified findings stay inside the security team. They seed later scans and drive new validators.
- Framework result: 2 XSS bugs, both in internal applications or debug endpoints, across hundreds of framework-based applications.
- Google runs agents with identical seeds over many iterations, because models drift into unproductive paths.
- Google-specific advantages: mono-repo, Security Signals from live HTTP traffic, and an existing authenticated scanner.
- Next step: connect PageBreak to CodeMender so that product teams only validate proposed fixes.

## Practical takeaways

- Put an executing check between any AI scanner and your developers. A report should include proof, such as a payload that ran.
- Start with a few validators for classes you see often: XSS, SQL injection, path traversal, SSRF. Run them in a test environment.
- Keep unverified AI findings out of the developers' queue. Use them to improve prompts and validators.
- Run the agent several times with the same task and keep the runs that reach a validated result.
- Prefer a web framework that blocks XSS by default (such as the Trusted Types and auto-escaping style frameworks that Google describes). Google reports that this left almost nothing for PageBreak to find.
- Give agents what they need to validate: a running test environment, authenticated test accounts, and logs.

## Entities

[[google]], [[codemender]]

## Concepts

[[ai-vulnerability-discovery]], [[ai-patching]], [[secure-by-design]], [[secure-coding]], [[static-analysis]], [[secure-code-review]]

## Notable claims & data

- Google reports "near-zero" false positives and more than 500 XSS vulnerabilities. No count of rejected candidates or missed bugs is given, and Google says false negatives are possible.
- The framework result (2 XSS across hundreds of applications) is a count of PageBreak findings. It is not a proof that the frameworks are free of XSS.
- The post names the models "Gemini 3.1 Pro" and "Gemini 3.5 Flash" as printed. It prints no API model IDs.
- The post says some of Google's advantages (mono-repo, traffic-based Security Signals) are unique to Google.

## Connections

- Similar "validate before reporting" approach in [[anthropic-finding-logic-bugs-without-general-purpose-bug]], where tests grade proof-of-concept inputs.
- Related Google data on AI-found CVEs: [[google-vulnerability-discovery-exploitation-trends-ai-era]].
- Compare [[arxiv-patchbench-evaluating-ai-agents-vulnerability-patching]] on how a weak validation check inflates results.
