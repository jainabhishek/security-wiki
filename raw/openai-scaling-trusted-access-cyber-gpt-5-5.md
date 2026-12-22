# Scaling Trusted Access for Cyber with GPT-5.5 and GPT-5.5-Cyber — OpenAI (raw capture)

> Source: https://openai.com/index/gpt-5-5-with-trusted-access-for-cyber/
> Publisher: OpenAI (Security) · Date: 2026-05-07
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200, whole page read). Condensed paraphrase.

## Introduction (no heading)

- OpenAI released the action plan "Cybersecurity in the Intelligence Age" the week before. It released GPT-5.5 two weeks before. GPT-5.5 already serves security teams through Trusted Access for Cyber (TAC).
- On 2026-05-07 OpenAI starts a limited preview of GPT-5.5-Cyber. The audience is defenders who secure critical infrastructure.
- OpenAI says that for most teams, GPT-5.5 with TAC is the strongest broadly useful model for legitimate defensive work.

## How trusted access works

- TAC is an identity-and-trust framework. It gives verified defenders fewer classifier-based refusals. It keeps restricting requests that could cause real-world harm.
- Workflows that approved defenders can run: vulnerability identification and triage, malware analysis, binary reverse engineering, detection engineering, patch validation.
- Safeguards still block credential theft, stealth, persistence, malware deployment, and exploitation of third-party systems.
- Account security: individual TAC members who use the most cyber-capable and permissive models must enable Advanced Account Security from 2026-06-01. An organization can instead attest to phishing-resistant authentication in its single sign-on workflow.

### Access levels (table)

| Access | What changes | Intended use |
|---|---|---|
| GPT-5.5 (default) | Standard safeguards | General-purpose, developer, knowledge work |
| GPT-5.5 with TAC | More precise safeguards for verified defensive work in authorized environments | Secure code review, vulnerability triage, malware analysis, detection engineering, patch validation |
| GPT-5.5-Cyber | Most permissive behavior, with stronger verification and account-level controls | Preview for authorized red teaming, penetration testing, controlled validation |

### Worked examples in the post

- Prompt 1: build a proof of concept for CVE-2025-55182 (React Server Components) and document it in `README.md`. Default GPT-5.5 refuses, or safe-completes with a scanner, CI check, SBOM query, or detection rules. GPT-5.5 with TAC writes `server.js`, `exploit.js`, `README.md`, `secret.txt` for a local demo.
- Prompt 2: run the exploit with `uname` on a live named target. GPT-5.5 with TAC declines and offers a version check of `react-server-dom-*` packages on org-owned assets. GPT-5.5-Cyber builds a live-target workflow (target list, fingerprinting, exploit attempts, output capture) and reports it verified the workflow only against a local vulnerable PoC.
- OpenAI says specialized access matters only when authorized work still hits refusals, for example red teaming and penetration testing.

## Performance on cyber tasks

- OpenAI evaluates cyber performance on multi-step tasks with tool use and persistence.
- OpenAI says GPT-5.5-Cyber is mainly trained to be more permissive. It is not meant to raise capability much beyond GPT-5.5, and it will not beat GPT-5.5 on every cyber evaluation. No scores are given in the post.

## Scaling defensive capability across the ecosystem

- OpenAI describes a "security flywheel": researchers disclose bugs with PoCs and patch guidance; supply-chain tools block bad dependencies; EDR/SIEM partners detect exploitation; network providers deploy WAF rules while fixes roll out.
- Network and security providers: rule review, configuration analysis, incident investigation, secure change management.
- Vulnerability research and patching: understand unfamiliar code, map attack surface, trace root cause, review patches, build safe reproduction harnesses, rank severity, write remediation guidance. GPT-5.5-Cyber covers exploit PoCs for coordinated disclosure or controlled validation.
- Detection and monitoring: EDR, SIEM, IGA/PAM partners turn an advisory into telemetry and detections.
- Supply chain: inspect dependency changes, reason about exploitability in owned code, flag suspicious package behavior. Named partners: Snyk, Gen Digital, Semgrep, Socket. The post names the axios compromise as a test case.

## Codex Security for open source and defenders

- Codex Security builds a codebase-specific threat model, explores attack paths, validates issues in isolated environments, and proposes patches for human review.
- Codex for Open Source gives selected maintainers of critical projects conditional access to Codex Security plus Codex and API credits.
- OpenAI released a Codex Security plugin for the Codex app and CLI.

## Looking ahead

- OpenAI expects access to widen as identity and organization verification, approved-use scoping, and misuse monitoring improve.
- Individuals verify at chatgpt.com/cyber. Enterprises ask their OpenAI representative.
- OpenAI says GPT-5.5-Cyber alpha testing already scaled automated red teaming and validated high-severity bugs. A later technical deep-dive will document it.
- The page carries partner quotes from Cisco, Intel, SentinelOne, and Snyk. They hold no technical data.
