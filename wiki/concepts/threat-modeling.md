---
title: Threat modeling
type: concept
created: 2026-12-16
updated: 2026-12-22
tags: [threat-modeling, design, stride, trust-boundaries, ai-agents]
---

# Threat modeling

> Threat modeling is a repeatable process in which a team draws its system, lists what can go wrong, picks a response for each threat, and checks that the work was good enough.

## Definition

OWASP describes a threat model as a repeatable process that models a system, finds threats, and picks responses. The team builds it at design time and keeps it current ([[owasp-threat-modeling-cheat-sheet]]). The sheet builds on the four questions of the Threat Modeling Manifesto ([[owasp-threat-modeling-cheat-sheet]]):

1. What are we working on?
2. What can go wrong?
3. What are we going to do about it?
4. Did we do a good enough job?

The usual steps are: draw a data flow diagram with trust boundaries, find threats with a method such as STRIDE, choose a response, and review. STRIDE has six categories, and each violates one property: Spoofing (authentication), Tampering (integrity), Repudiation (accounting), Information Disclosure (confidentiality), Denial of Service (availability), and Elevation of Privileges (authorization) ([[owasp-threat-modeling-cheat-sheet]]). The sheet also lists attack trees, abuse cases, LINDDUN, PASTA, OCTAVE, and VAST as other methods ([[owasp-threat-modeling-cheat-sheet]]).

A response to a threat is one of four: mitigate, eliminate, transfer, or accept. Transfer does not reduce likelihood or harm ([[owasp-threat-modeling-cheat-sheet]]).

MITRE CAPEC and ATLAS give catalogs to draw from. CAPEC holds 559 attack patterns (list version 3.9, last reviewed 2023-07-06), and its meta-level patterns suit design-level modeling ([[mitre-capec-common-attack-pattern-enumeration-classification]]). ATLAS (release 2026.11) holds 16 tactics, 137 techniques, and 85 case studies for attacks on AI systems ([[mitre-atlas]]).

## Why it matters

Design flaws survive code scanning, because no line of code looks wrong. Threat modeling is where a team finds them.

- OWASP ranks Insecure Design as A06 in the Top 10:2025, with 39 mapped CWEs. Its prevention list names threat modeling of authentication, access control, and key flows ([[owasp-top-10-2025]]). OWASP says it saw "noticeable improvements" in threat modeling since 2021. That is OWASP's judgment, not a measurement ([[owasp-top-10-2025]]).
- NISTIR 8397 puts threat modeling first in its list of eleven minimum verification techniques. It also uses the model to flag small risky code, typically under 100 lines, for manual review ([[nist-guidelines-minimum-standards-developer-verification-software]]).
- AI tools need the model as input. Anthropic reports that most false positives in AI scans come from the model misreading trust boundaries. One team saw findings exploitable about 90% of the time on systems with documented threat models. One large project had a 40% false-positive rate even with reproducible exploits, because owners dismissed bugs outside their threat model (`vendor-claim`) ([[anthropic-llms-secure-source-code]]).
- AI systems add threats that older models miss. Microsoft says traditional threat models miss prompt injection, data poisoning, and malicious tool interactions ([[microsoft-sdl-evolving-security-practices-ai-powered]]). Microsoft's AI Red Team reports seven new agent failure modes in its 2026-04 taxonomy, including supply chain compromise of plugins and inter-agent trust escalation (`vendor-claim`) ([[microsoft-taxonomy-failure-modes-agentic-ai-systems-v2]]).
- Red teaming results point the same way. Microsoft reports that real attacks on AI systems are usually simple and aimed at the whole system, not the model. Its example is SSRF (CWE-918) from an outdated FFmpeg in a video app ([[arxiv-lessons-red-teaming-100-generative-ai-products]]).

## What to do

This checklist suits a software company of 20 to 200 people.

1. **Model each new service or major feature before coding.** Draw a data flow diagram with trust boundaries. Walk each element with the six STRIDE prompts ([[owasp-threat-modeling-cheat-sheet]]).
2. **Record each threat with a response and an owner.** Use mitigate, eliminate, transfer, or accept. Turn each mitigation into a ticket or a test ([[owasp-threat-modeling-cheat-sheet]]).
3. **Store the model in the repository.** Use a file such as `THREAT_MODEL.md` or `docs/security/threat-model.md`, so code reviews can update it ([[anthropic-llms-secure-source-code]], [[openai-codex-security-review-sdlc]]). Name the configurations that you forbid or do not support, so you can decline reports that depend on them ([[openssf-securing-open-source-age-ai-practical-guide]], `community-guide`).
4. **Re-run the model when a trust boundary changes.** Add one security-aware person to each session ([[owasp-threat-modeling-cheat-sheet]]). Update it when entry points, trust boundaries, or privileged operations move ([[openai-codex-security-review-sdlc]]).
5. **Make mitigations testable.** The sheet says review involves all stakeholders and that mitigations must be testable ([[owasp-threat-modeling-cheat-sheet]]). Add a "threat model updated" step to design review ([[nist-guidelines-minimum-standards-developer-verification-software]]).
6. **List the assets, entry points, attacker-controlled inputs, and risky operations.** OpenAI's example model records assets, input entry points, attacker-controlled inputs, trust boundaries, and risky operations ([[openai-codex-security-review-sdlc]]). Codex Security shows entry points, trust boundaries, sensitive data, and focus areas, and lets you edit them ([[openai-codex-security]]).
7. **Seed an AI-written model, then add what only a person knows.** Anthropic suggests two steps: bootstrap from code, docs, and vulnerability history, then interview a person who knows the system with the four questions ([[anthropic-llms-secure-source-code]]). Check assumptions that code reading cannot confirm ([[openai-codex-security-review-sdlc]]).
8. **Add AI inputs to the model.** Cover prompts, plugins, retrieved data, model updates, memory, and external APIs ([[microsoft-sdl-evolving-security-practices-ai-powered]]). For each agent feature that reads untrusted content (email, web, issues, documents), note which tools it can reach after reading ([[microsoft-defend-against-indirect-prompt-injection-attacks]]).
9. **For AI systems you run, follow the ETSI rule.** ETSI EN 304 223 requires AI-specific threat modeling that covers data poisoning, model inversion, and membership inference. The UK code adds that you redo it when a setting changes ([[etsi-en-304-223-v2-1-1]], [[gov-code-practice-cyber-security-ai]]).
10. **Limit what AI components can do.** Give an AI system only the permissions it needs on other systems and risk assess them ([[gov-code-practice-cyber-security-ai]], [[ncsc-guidelines-secure-ai-system-development]]).
11. **Publish the threat model or share it under controlled disclosure with customers.** CISA lists threat models as evidence a maker can publish. The SSDF v1.2 draft adds this as an example under PW.1.1 ([[cisa-secure-design-shifting-balance-cybersecurity-risk-principles]], [[nist-sp-800-218-rev-1-ssdf-version]]).
12. **Write security and privacy requirements as testable properties before you aim a scanner at the code.** Define terms such as "deleted". Seed failure modes from your own issue tracker ([[engineering-exploring-ai-assisted-privacy-vulnerability-discovery]]).
13. **Use SAMM Threat Assessment to measure the practice.** It is one of the three Design practices ([[owasp-samm]]).

## Evidence

- `community-guide`: the OWASP cheat sheet is a short method guide with no measured outcomes ([[owasp-threat-modeling-cheat-sheet]]).
- `standard`: SSDF, NISTIR 8397, ETSI EN 304 223, and the UK codes name threat modeling as a requirement or recommendation. They give no measurements ([[nist-sp-800-218-rev-1-ssdf-version]], [[etsi-en-304-223-v2-1-1]]). CAPEC and ATLAS are catalogs, not proof that modeling lowers risk ([[mitre-capec-common-attack-pattern-enumeration-classification]], [[mitre-atlas]]).
- `vendor-claim`: the 90% and 40% figures come from individual partner teams, and Anthropic does not check them independently ([[anthropic-llms-secure-source-code]]). Meta's 76% true-positive rate for its privacy pipeline has no sample size ([[engineering-exploring-ai-assisted-privacy-vulnerability-discovery]]).
- `preprint`: the Microsoft red teaming paper reports case studies and no attack success rates ([[arxiv-lessons-red-teaming-100-generative-ai-products]]).
- No source here compares teams that threat model with teams that do not.

## Tools and standards

- [[owasp]], [[nist-ssdf]], [[mitre]], [[mitre-atlas]], [[etsi-en-304-223-v2-1-1]], [[microsoft]]
- AI threat-model tools: [[codex-security]] (generates and edits a model), [[claude-security]] (threat model and attack surface skills), [[daybreak]] (stores a model per repository).
- Catalogs: [[mitre-capec-common-attack-pattern-enumeration-classification]], [[owasp-llm-top-10]], [[owasp-agentic-top-10]].

## Related concepts

- [[secure-development-lifecycle]], [[secure-by-design]], [[secure-code-review]]
- [[ai-red-teaming]], [[llm-application-security]], [[prompt-injection]]
- [[ai-vulnerability-discovery]], [[coding-agent-security]], [[agent-identity-and-credentials]]

## Contradictions / open questions

- **Where the model lives.** Anthropic and OpenSSF say to keep `THREAT_MODEL.md` in the repository ([[anthropic-llms-secure-source-code]], [[openssf-finding-fixing-software-vulnerabilities-ai-guide-developers]]). OpenAI says Codex regenerates a model for every security review when you name none ([[openai-codex-security-review-sdlc]], 2026-11-23). The designs differ in who owns the model.
- **Is threat modeling an SDL step or an application requirement?** ASVS 5.0 (2025-05-30) lists "threat modeling per design change" as a process it removed, and it points readers to SAMM ([[owasp-application-security-verification-standard-5-0]]). The SSDF, NISTIR 8397, and the UK code (2025-05-07) keep it as a practice ([[gov-software-security-code-practice]], [[nist-guidelines-minimum-standards-developer-verification-software]]).
- **Rise in quality.** OWASP credits improvement to modeling since 2021 without data ([[owasp-top-10-2025]]). Insecure Design still has 39 CWEs and 7,647 CVEs in the same list.
- **Age of catalogs.** The CAPEC page was last reviewed 2023-07-06 and may be stale. Recheck the live catalog before citing the count ([[mitre-capec-common-attack-pattern-enumeration-classification]]). The ATLAS counts come from this wiki's script count of one file, not from MITRE text ([[mitre-atlas]]).
- **Unverified third-party figures.** Microsoft's 99 MCP-related CVEs and its OpenClaw audit numbers come from the paper's text without a cited source ([[microsoft-taxonomy-failure-modes-agentic-ai-systems-v2]]).
- **Gap.** The wiki holds no source on STRIDE tooling, on modeling cost in hours, or on how often small teams re-run models. The "Zero Trust for AI Agents" framework that Anthropic cites ([[anthropic-securing-ai-native-sdlc]]) is not in the wiki.

## Appears in

- [[anthropic-defending-code-reference-harness]]
- [[anthropic-llms-secure-source-code]]
- [[anthropic-scan-codebase-vulnerabilities]]
- [[anthropic-securing-ai-native-sdlc]]
- [[arxiv-lessons-red-teaming-100-generative-ai-products]]
- [[cisa-secure-design-shifting-balance-cybersecurity-risk-principles]]
- [[engineering-exploring-ai-assisted-privacy-vulnerability-discovery]]
- [[enisa-s-view-cybersecurity-frontier-ai-era]]
- [[etsi-en-304-223-v2-1-1]]
- [[gov-code-practice-cyber-security-ai]]
- [[gov-software-security-code-practice]]
- [[microsoft-defend-against-indirect-prompt-injection-attacks]]
- [[microsoft-evolving-microsoft-security-development-lifecycle-continuous]]
- [[microsoft-sdl-evolving-security-practices-ai-powered]]
- [[microsoft-taxonomy-failure-modes-agentic-ai-systems-v2]]
- [[mitre-atlas]]
- [[mitre-capec-common-attack-pattern-enumeration-classification]]
- [[ncsc-guidelines-secure-ai-system-development]]
- [[nist-ai-risk-management-framework]]
- [[nist-guidelines-minimum-standards-developer-verification-software]]
- [[nist-sp-800-218-rev-1-ssdf-version]]
- [[openai-agent-security-enterprise]]
- [[openai-codex-security]]
- [[openai-codex-security-now-research-preview]]
- [[openai-codex-security-review-sdlc]]
- [[openai-daybreak-defense-factory]]
- [[openai-daybreak-tools-securing-every-organization-world]]
- [[openai-github-openai-codex-security]]
- [[openai-introducing-aardvark-openai-s-agentic-security-researcher]]
- [[openai-scaling-cyber-defenders-daybreak]]
- [[openssf-finding-fixing-software-vulnerabilities-ai-guide-developers]]
- [[openssf-securing-open-source-age-ai-practical-guide]]
- [[owasp-application-security-verification-standard-5-0]]
- [[owasp-samm]]
- [[owasp-secure-code-review-cheat-sheet]]
- [[owasp-threat-modeling-cheat-sheet]]
- [[owasp-top-10-2025]]
