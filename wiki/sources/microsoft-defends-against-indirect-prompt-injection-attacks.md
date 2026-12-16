---
title: How Microsoft defends against indirect prompt injection attacks
type: source
created: 2026-12-16
updated: 2026-12-16
author: Andrew Paverd (MSRC)
date: 2025-07-29
source_url: https://www.microsoft.com/en-us/msrc/blog/2025/07/how-microsoft-defends-against-indirect-prompt-injection-attacks
source_path: raw/microsoft-defends-against-indirect-prompt-injection-attacks.md
source_id: S165
publisher: Microsoft Security Response Center
evidence: vendor-claim
edition: MSRC blog post, 2025-07-29
models: []
as_of:
status:
superseded_by: []
tags: [prompt-injection, microsoft, spotlighting, defense-in-depth]
---

# How Microsoft defends against indirect prompt injection attacks

> Microsoft's own account of how it layers prevention, detection, and impact limits against indirect prompt injection, with a stress on deterministic controls.

## Summary

Microsoft reports a defense-in-depth plan with three layers and a research track. Prevention uses hardened system prompts and Spotlighting. Detection uses the Prompt Shields classifier. Impact limits use data governance, deterministic blocking of known exfiltration methods, and user consent. The post separates probabilistic defenses, which lower attack odds, from deterministic defenses, which guarantee a given attack cannot work. It says Microsoft does not rely on blocking every injection, and it treats deterministic design as the direction for the next generation of defenses. All effectiveness statements are Microsoft's own, with no figures in the post.

## Key points

- Impacts: data exfiltration (image URLs, links, tool calls, covert channels) and unintended actions (phishing from the user's account, remote command execution with the user's privileges).
- Spotlighting modes: delimiting (random delimiter), datamarking (token between words), and encoding (base64 or ROT13).
- Prompt Shields is a classifier offered as an Azure AI Content Safety API and wired to Defender for Cloud and Defender XDR.
- Impact limits: fine-grained permissions (Microsoft 365 Copilot with sensitivity labels, Purview, DLP), blocking exfiltration techniques after the reporter Johann Rehberger showed markdown-image leaks, and human approval of actions.
- Microsoft counts an IPI as a vulnerability only when it has a security impact (AI bug bar).
- Research: TaskTracker, the LLMail-Inject challenge (800+ participants, 370,000+ prompts), design patterns for LLM agents, and FIDES.
- Detecting IPI deterministically is called an open research problem.

## Practical takeaways

- Limit what an LLM feature can read to what the user can read. Use labels or access rules, not prompt text, to enforce this.
- Block known data-leak paths in code: do not render external images or untrusted links from model output.
- Require a person to approve any outbound send or command that the LLM drafts.
- If you use Spotlighting or a classifier, treat them as a lower-odds layer, not as a control that stops attacks.
- Wrap untrusted text in randomized delimiters or datamarks and say so in the system prompt.

## Entities

[[microsoft]], [[owasp]], [[owasp-llm-top-10]].

## Concepts

[[prompt-injection]], [[prompt-injection-defenses]], [[llm-application-security]], [[agent-permissions-and-approvals]].

## Notable claims & data

- LLMail-Inject: more than 800 participants, a dataset of over 370,000 prompts, released as open source (Microsoft reports).
- Microsoft reports that indirect prompt injection is among the most widely used techniques in AI vulnerability reports it receives.
- The post gives no attack-success numbers for Spotlighting or Prompt Shields. Those are in the linked Spotlighting paper (arXiv 2403.14720), which this capture did not read.

## Connections

Agrees with [[ncsc-prompt-injection-not-sql-injection]] on deterministic limits over detection. Points to [[arxiv-securing-ai-agents-information-flow-control]] (FIDES). Compare [[google-mitigating-prompt-injection-attacks-layered-defense-strategy]], a parallel vendor account. The later paper [[arxiv-attacker-moves-second-stronger-adaptive-attacks-bypass]] tests defenses of the kind described here.
