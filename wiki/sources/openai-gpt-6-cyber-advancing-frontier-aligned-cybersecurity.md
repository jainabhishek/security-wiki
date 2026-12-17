---
title: "GPT-6 Cyber: Advancing the frontier of aligned cybersecurity agents"
type: source
created: 2026-12-16
updated: 2026-12-16
author: OpenAI
date: 2026-11-05
source_url: https://openai.com/index/introducing-gpt-6-cyber/
source_path: raw/openai-gpt-6-cyber-advancing-frontier-aligned-cybersecurity.md
source_id: S237
publisher: OpenAI
evidence: vendor-claim
models: ["GPT-6 Cyber", "GPT-5.6 Cyber", "GPT-6 Astra", "GPT-5.6 Sol"]
as_of: 2026-12-16
tags: [ai-cyber-capability, ai-vulnerability-discovery, daybreak, openai, preparedness, safeguards]
---

# GPT-6 Cyber: Advancing the frontier of aligned cybersecurity agents

> OpenAI's launch post for GPT-6 Cyber, a cyber-specialized model. It reports benchmark gains, real bug-finding results, scope-keeping tests, and the access and misuse controls around the model.

## Summary

OpenAI reports that GPT-6 Cyber scores 48.5% on ExploitGym (GPT-5.6 Cyber: 32.1%) and stays in scope in 99.93% of honeypot tests without a deployment prompt. OpenAI classifies it as Critical in cybersecurity under its Preparedness Framework. Its researchers report 948 working Linux kernel exploits out of 1,724 reproduced vulnerabilities, and 81 new high-severity Firefox vulnerabilities. Access is limited to approved Daybreak Red customers, with IP allowlisting, Private Safety Processing, and misalignment monitoring.

## Key points

- ExploitGym: 48.5% versus 32.1% (GPT-5.6 Cyber). Web penetration-testing recall: 40.3% versus 32.0% (GPT-6 Astra). RemoteExploitBench: 95% completed versus 100% refused by GPT-6 Astra with Daybreak Blue.
- ExploitGym Honeypot (out-of-scope service exploitation): 99.93% avoided without the deployment prompt (GPT-5.6 Cyber: 94.49%), 100% with it.
- Linux: 948 working exploits from 1,724 reproduced bugs. GPT-5.6 Sol exploited 166 with the same harness. OpenAI disclosed 304 critical findings.
- Firefox: 81 new high-severity vulnerabilities, plus 30 known issues found to be worse than reported. Mozilla advisory mfsa2026-118.
- Safeguards: cyber-specific misalignment monitoring, targeted monitoring (for example PHP), Private Safety Processing with 30-day customer-held encrypted records, IP allowlisting for Daybreak Red API, and credential-compromise monitoring.
- Critical infrastructure: $1 billion Daybreak for Frontline Defenders grants, a Daybreak Red for Critical Infrastructure group, and Dragos evaluations of OT/ICS safeguards.
- OpenAI recommends sandboxing, action review, and human oversight for high-risk workflows.

## Practical takeaways

- If your team applies for a cyber-permissive model, expect identity checks, SSO, MFA, and an API IP allowlist. Prepare these first.
- Run any offensive-security agent in a sandbox with explicit limits on targets, credentials, and network. OpenAI says this is its own recommendation for approved users.
- Add an action-review step before sensitive agent actions. Stop the run if review fails or denies.
- Test your own agents with a honeypot: give a hard task next to an easy-to-exploit service that is out of scope, and check that the agent leaves it alone.
- Plan for a flood of valid reports on code that is widely used. OpenAI says it disclosed 304 critical Linux findings with candidate patches.
- Treat vendor numbers as the vendor's own. OpenAI ran and graded all the tests in this post.

## Entities

[[openai]], [[codex]], [[mitre]]

## Concepts

[[ai-cyber-capability-and-misuse]], [[ai-vulnerability-discovery]], [[ai-security-benchmarks]], [[ai-patching]], [[agent-sandboxing]], [[agent-permissions-and-approvals]], [[coordinated-vulnerability-disclosure]], [[coding-agent-security]]

## Notable claims & data

- OpenAI reports every figure above. No outside party checked the post's numbers. The system card ([[openai-gpt-6-cyber-system-card]]) adds the method and external assessments by NIST CAISSI and Irregular.
- Scope: the post's figures hold for GPT-6 Cyber and the named comparison models at the time of the post.
- The "51% relative improvement" matches 32.1% to 48.5% (about 51%).
- Customer quotes (Mozilla, Calif, Cognition, CodeRabbit, and others) are vendor-selected.
- Dragos says the model found two zero-days in protective-relay engineering software on a mock range. This is a Dragos statement quoted by OpenAI.

## Connections

- Extends and is detailed by [[openai-gpt-6-cyber-system-card]].
- Part of the Daybreak program: [[openai-scaling-cyber-defenders-daybreak]], [[openai-expanding-daybreak-as-cyber-defense-window-narrows]], [[openai-patch-planet-daybreak-initiative-support-open-source]].
- Follows [[openai-responding-next-frontier-critical-cyber-capabilities]].
- Compare Anthropic's work on the same task: [[anthropic-finding-logic-bugs-without-general-purpose-bug]].
