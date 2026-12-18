---
title: "The 'vibe coding spectrum' approach to AI-assisted software development"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Toby W (NCSC Principal Security Architect)
date: 2026-06-18
source_url: https://www.ncsc.gov.uk/blogs/the-vibe-coding-spectrum-approach-to-ai-assisted-software-development
source_path: raw/ncsc-vibe-coding-spectrum-approach-ai-assisted-software.md
source_id: S198
publisher: UK National Cyber Security Centre
evidence: standard
edition: NCSC blog post, 2026-06-18
models: []
as_of:
status:
superseded_by: []
tags: [vibe-coding, ncsc, oversight, ai-generated-code, risk-based]
---

# The 'vibe coding spectrum' approach to AI-assisted software development

> UK government guidance: choose how much to review AI-written code by what the code does, from low-risk prototypes to authentication and secrets.

## Summary

The NCSC describes a spectrum from manual coding with AI autocomplete to full "vibe coding", where an agent controls architecture, code, and tests. It says full vibe coding can be fine for prototypes, demos, and low-exposure internal tools. It says teams should move toward manual control and review for authentication, authorisation, sensitive personal data, secrets and credentials, safety-critical code, and any code where a flaw has large consequences. For higher stakes the human must review, understand, check, and verify the output, and may use another AI agent to help. The post cites two sources for the security gap in AI-written code but gives no data of its own. It points to ETSI TS 104 223 for baseline requirements.

## Key points

- Vibe coding is a spectrum, not a switch. The post defines left, right, and middle positions.
- The risk is missing oversight at high stakes, not the use of AI.
- Move right for prototypes, demos, and limited-exposure internal tools with no sensitive data.
- Move left for authentication and authorisation logic, sensitive data, secrets, tokens, credentials, and safety-critical code.
- Oversight steps: review, understand, check for vulnerabilities, verify behavior. An AI agent may help.
- Design the surrounding system to limit damage if the code is exploited.
- The NCSC expects the spectrum to shift as models improve, and says to calibrate to today.

## Practical takeaways

- Write a short policy that sorts code into tiers (for example prototype, internal tool, customer-facing, auth and secrets) and sets the allowed AI autonomy for each tier.
- Require human review by a named owner for any change to authentication, authorisation, secrets handling, payment, and personal-data code, even when an agent wrote it.
- Label pull requests that an agent wrote, so reviewers adjust their depth.
- Use a second AI reviewer as an extra check, not as the only check.
- Use sandboxes and least privilege around AI-built tools, to limit impact.
- Check the ETSI TS 104 223 requirements when your use sits at the vibe-coding end.

## Entities

[[ncsc-uk]].

## Concepts

[[ai-generated-code-risks]], [[secure-code-review]], [[secure-development-lifecycle]], [[coding-agent-security]], [[secure-coding]].

## Notable claims & data

- The post makes a judgment, not a measurement. It links to arXiv 2510.26103 and an IOActive report (2026) for the security gap in AI-generated code. This capture did not read either.

## Connections

Same family of advice as [[openssf-security-focused-guide-ai-code-assistant-instructions]] (give the assistant security instructions) and the measurement in [[arxiv-baxbench-can-llms-generate-correct-secure-backends]] (functional code is often not secure). Another NCSC post: [[ncsc-prompt-injection-not-sql-injection]].
