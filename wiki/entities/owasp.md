---
title: OWASP
type: entity
subtype: org
created: 2026-12-16
updated: 2026-12-16
tags: [standards, top-10, asvs, cheat-sheets, ai-security]
---

# OWASP

> The Open Worldwide Application Security Project. A non-profit community that publishes security standards, top-10 lists, and cheat sheets.

## Overview

OWASP publishes two kinds of document. Standards and lists carry the label `standard` in this wiki: the Top 10, ASVS, SAMM, and the two AI top-10 lists. Cheat sheets carry the label `community-guide`, because an open working group writes them and they are not formal standards.

## Key facts

- OWASP Top 10:2025 adds A03 Software Supply Chain Failures and A10 Mishandling of Exceptional Conditions. A01 Broken Access Control holds 40 CWEs and now includes SSRF ([[owasp-top-10-2025]]).
- ASVS 5.0.0 has 345 requirements in 17 chapters: 70 at Level 1, 183 at Level 2, and 92 at Level 3. MFA is Level 2 (6.3.3). Secrets in a key vault are Level 2 (13.3.1) ([[owasp-application-security-verification-standard-5-0]]).
- ASVS 15.1.1 (Level 1) requires risk-based time frames to fix vulnerable third-party components ([[owasp-application-security-verification-standard-5-0]]).
- OWASP Top 10 for LLM Applications 2026 puts Prompt Injection first. It says no reliable prevention exists and that defense is architectural: limit what the model can do ([[owasp-top-10-llm-applications-2026]]).
- OWASP Top 10 for Agentic Applications 2026 lists ASI01 to ASI10. ASI03 names the "attribution gap": an agent without its own identity cannot get true least privilege ([[owasp-top-10-agentic-applications-2026]]).
- SAMM has five business functions and 15 security practices. The SAMM team says AI does not remove responsibility and liability for the results ([[owasp-samm]]).
- Cheat sheets used in this wiki cover CI/CD, secrets management, supply chain, MCP, AI agents, threat modeling, secure code review, npm, vulnerable dependencies, and vulnerability disclosure ([[owasp-ci-cd-security-cheat-sheet]], [[owasp-secrets-management-cheat-sheet]], [[owasp-mcp-security-cheat-sheet]], [[owasp-ai-agent-security-cheat-sheet]], [[owasp-threat-modeling-cheat-sheet]]).
- OWASP Top 10 CI/CD Security Risks is a separate community list for pipelines ([[owasp-top-10-ci-cd-security-risks]]).

## Relationships

- Page entities: [[owasp-top-10]], [[owasp-asvs]], [[owasp-llm-top-10]], [[owasp-agentic-top-10]].
- Concepts: [[secure-coding]], [[prompt-injection]], [[mcp-security]], [[ci-cd-security]], [[secrets-management]], [[threat-modeling]], [[secure-code-review]], [[secure-development-lifecycle]].
- Related: [[mitre]] (the CWE and ATLAS lists), [[nist]], [[ncsc-uk]].

## Appears in

- [[owasp-top-10-2025]]
- [[owasp-application-security-verification-standard-5-0]]
- [[owasp-top-10-llm-applications-2026]]
- [[owasp-top-10-agentic-applications-2026]]
- [[owasp-samm]]
- [[owasp-securing-agentic-applications-v2]]
- [[owasp-practical-guide-secure-mcp-server-development]]
- [[owasp-software-supply-chain-security-cheat-sheet]]
- [[owasp-vulnerable-dependency-management-cheat-sheet]]
- [[owasp-vulnerability-disclosure-cheat-sheet]]
- [[owasp-secure-code-review-cheat-sheet]]
- [[owasp-llm-prompt-injection-prevention-cheat-sheet]]

## Contradictions / open questions

- Top 10:2025 disagrees with itself. The introduction says A03 has 5 CWEs, A05 has 38, and A01 averages 3.73%. The category pages say 6, 37, and 3.74% ([[owasp-top-10-2025]]).
- The Top 10:2025 page shows no release date. The wiki date "2025-11" is unconfirmed ([[owasp-top-10-2025]]).
- LLM Top 10 2026: Prompt Injection falls out of the incident-based ranking. The authors read this as a defense effect. The text does not show that ([[owasp-top-10-llm-applications-2026]]).
- ASVS 5.0 requirements (345) and the OWASP Top 10 categories cannot be compared by rank or count ([[owasp-application-security-verification-standard-5-0]]).
