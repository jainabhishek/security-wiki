# Architecting Security for Agentic Capabilities in Chrome — Google Chrome Security Team (raw capture)

> Source: https://blog.google/security/architecting-security-for-agentic/
> Publisher: Google (Chrome Security Team) · Date: 2025-12-08
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200, full text read; condensed paraphrase). The manifest says WebFetch; the Python fetcher worked.

Author: Nathan Parker (Chrome security team). The post covers agentic browsing in Chrome with Gemini; it is a design description, not a measurement report.

## Introduction

- Chrome says the main new threat to agentic browsers is indirect prompt injection. It can come from malicious sites, third-party iframes, or user-generated content such as reviews, and can cause actions such as financial transactions or data exfiltration.
- Google answers with a layered defense that mixes deterministic and probabilistic controls, meant to make attacks "difficult and costly". Layers: a User Alignment Critic, origin gating, user confirmations for critical steps, real-time threat detection, and red-teaming and response.

## User Alignment Critic

- The planning model (Gemini) reads page content, so it is exposed to injection. Google uses spotlighting (the model is told to prefer user and system instructions over page text) and trains Gemini on known attacks.
- The User Alignment Critic is a separate Gemini-based model that acts as a high-trust component. The design draws on the dual-LLM pattern and Google DeepMind's CaMeL research.
- It runs after planning and vets each proposed action for task alignment: does the action serve the user's stated goal? It can veto. It sees only metadata about the proposed action, never raw untrusted web content, so a web page cannot poison it. It has less context but a simpler job: approve or reject.
- On rejection it gives feedback so the planner re-plans. After repeated failures the planner returns control to the user.

## Agent Origin Sets

- Extends Site Isolation and the same-origin policy. An unrestricted compromised agent could act as a Site Isolation bypass, with logged-in sites exposed to exfiltration.
- A trusted gating function (not exposed to untrusted web content) decides which origins are relevant to a task. Two sets per session: read-only origins (the model may consume content; unlisted iframes are not shown to the model) and read-writable origins (the agent may also click and type). Data from the readable set can be passed only to writable origins. Non-web tool calls are split into read and write calls and checked the same way.
- Navigation: if the planner picks an origin not yet readable, a variant of the critic checks relevance first. A deterministic check limits model-generated URLs to known, public URLs, because a generated URL could carry private data out. Self-initiated page navigations to a new origin are vetted by the same critic.
- Status: the first release tracks only the read-writable set. Google plans to tune the gating to reduce friction.

## Transparency and user control

- The agent shows a work log. The user can pause, take over, or stop.
- Confirmations: (1) before navigating to sensitive sites (banking, medical), via a deterministic list; (2) before signing in through Google Password Manager (the model cannot see stored passwords); (3) before sensitive actions such as purchases, payments, or sending messages, the agent pauses for permission or asks the user to finish the step.

## Social-engineering detection

- A prompt-injection classifier checks every page the agent sees. It runs in parallel with the planning model's inference and blocks actions based on content it judges to target the model against the user's goal. Google says it cannot flag everything. It adds to Safe Browsing and on-device AI scam detection.

## Auditing and response

- Automated red teaming: LLM-generated malicious sandboxed sites, built on seed attacks from researchers (a technique adapted for browser agents). Priority: broad-reach vectors (social media user content, ads) and attacks that cause lasting harm (payments, credential leaks). Attack success rate guides engineering changes. Chrome auto-update ships fixes quickly.
- The Chrome Vulnerability Rewards Program guidelines now cover agentic features. Google pays up to USD 20,000 for serious breaches of the security boundaries.

## Looking forward

- Google calls web agent security "an emerging domain" and commits to continued work. No attack success rates are given in the post.
