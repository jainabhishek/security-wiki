# Agentic Hacks, Real Proofs: Inside Google's PageBreak Project — Google Security Blog (raw capture)

> Source: https://blog.google/security/agentic-hacks-real-proofs-inside-googles-pagebreak-project/
> Publisher: Google (Security Blog; Michal Bentkowski, Information Security Engineer) · Date: 2026-09-24
> Captured: 2026-12-16 via `python3 -I tools/fetch_text.py` (condensed). The companion post on bughunters.google.com was not read.

## Problem

- LLM scanning created a noise problem. Many candidate reports are "AI slop": unverified hypotheses and false positives from LLMs used as static analyzers. Telling a real flaw from a convincing hallucination adds load on product teams.

## PageBreak

- PageBreak is an internal AI agent of Google's Product Security team. It tests first-party web applications. It started as a pilot in November 2025 and became a full project in January 2026. Goal: scale vulnerability discovery with little manual work.
- It works with different models. Most use is on Gemini models such as Gemini 3.1 Pro or Gemini 3.5 Flash.
- Design choice: deterministic validation first. The agent checks each hypothesis against a running environment. Google reports a near-zero false positive rate and more than 500 Cross-Site Scripting (XSS) vulnerabilities found across first-party web applications, including sensitive domains.

## Validators (non-AI-written)

- When the agent finds a candidate, a validator runs a real payload to confirm it. Examples by class:
  - XSS: inject a JavaScript payload, load the URL in a rendering harness or scanner, and watch whether the code runs.
  - SQL injection: inject payloads and check output or timing.
  - Path traversal: create a file in a world-readable place and check whether the app can read it.
  - Remote code execution: try a sleep delay, writing a file in a world-writable place, or triggering outbound DNS or HTTP requests.
  - SSRF: detect internal backend requests that the app triggers and check for an outbound request to an internal service.

## Non-deterministic findings

- Validators do not cover every class, so false negatives are possible. Unverified findings are kept for internal use only: to seed later scans, to show where new validators are needed, and to let the agent report missing capabilities or environment access. They are not sent to product teams.

## Result against a high-assurance web framework

- Google's 2025 post "Secure by Design: Google's Blueprint for a High-Assurance Web Framework" describes frameworks that remove exploitable web flaws by default.
- As of 2026-09-04, PageBreak found only 2 XSS vulnerabilities across hundreds of applications built on these frameworks. Both were in internal applications or debug endpoints with hardening gaps.

## Lessons and advantages

- Specialized tooling for agents is a key differentiator. Models still drift into unproductive paths, so Google runs agents with identical seeds over many iterations to raise the chance of finding the exploit path.
- Advantages specific to Google: a mono-repo (the agent follows full execution paths and service configuration, such as a cache-poisoning XSS caused by a misconfiguration); Security Signals (data from live HTTP traffic maps HTTP paths to source lines); and existing scanning infrastructure that authenticates to nearly every Google web application.
- Even with verified-only reports, product teams get a large volume. PageBreak works with other agent projects, including CodeMender, that write automated fixes. The plan: product team involvement shrinks to checking proposed fixes.
