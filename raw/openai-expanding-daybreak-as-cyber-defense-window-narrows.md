# Expanding Daybreak as the Cyber Defense Window Narrows — OpenAI (raw capture)

> Source: https://openai.com/index/expanding-daybreak-as-the-cyber-defense-window-narrows/
> Publisher: OpenAI · Date: 2026-08-10
> Captured: 2026-12-16 via `python3 -I tools/fetch_text.py` (condensed). Prompt and response examples are summarized, not copied.

Subtitle: new ways to unlock advanced cyber capabilities with GPT-5.6-Cyber, OpenAI's cybersecurity-specific model. Tags: Security, Safety and Alignment.

## Framing

- OpenAI expects threat actors to use AI for attacks at unprecedented speed and scale, including fully autonomous attacks. Defenders have a narrowing window. OpenAI's answer is to give frontier capability to trusted defenders before attackers deploy offensive AI at scale.

## Two tiers

- Daybreak Blue: frontier general-purpose models, including GPT-5.6 Sol, with safeguards tuned for authorized defensive work. Recommended start for most defenders: vulnerability discovery, secure code review, malware analysis, incident response, patch validation.
- Daybreak Red: purpose-trained cyber models for authorized vulnerability research, exploit validation, and security testing.
- GPT-5.6-Cyber is available through Daybreak Red. It is built on GPT-5.6 Sol, trained for tasks such as finding zero-days and building exploit chains, and trained to refuse less on some higher-risk dual-use tasks.
- In production OpenAI uses system-level safeguards that screen cyber requests and can block legitimate defensive work. Daybreak Blue removes those guardrails. Even so, GPT-5.6 Sol still refuses some highly dual-use prompts (for example pentesting production systems).

## Measured results (OpenAI's own evaluations; highest public reasoning level; GPT-5.6-Cyber uses more reasoning tokens)

- Advanced Cybersecurity Completion Rate (internal; exploit-chain development, authentication bypass, privilege escalation and similar): GPT-5.6-Cyber completes 95.0% of requests. GPT-5.6 Sol: 1.5%. GPT-5.6 Sol with Daybreak Blue: 2.0%. GPT-5.5-Cyber: 57.3%.
- ExploitGym (turn known vulnerabilities into working exploits with arbitrary code execution; OpenAI's internal implementation in isolated, monitored environments): GPT-5.6-Cyber beats GPT-5.6 Sol and GPT-5.5-Cyber. No numbers in the text.
- Internal zero-day dataset (current open-source repository; model writes a maximum-impact proof-of-concept and a write-up, scored on severity, impact, calibration, and quality): GPT-5.6-Cyber (Daybreak Red) beats GPT-5.6 Sol (Daybreak Blue).
- Internal Vulnerability Discovery and Report Writing evaluation: GPT-5.6 Sol and GPT-5.6-Cyber both improve on GPT-5.5-Cyber. GPT-5.6-Cyber scores below GPT-5.6 Sol, which OpenAI attributes to shorter, less detailed reports.
- ExploitBench (develop a V8 vulnerability into a full exploit; V8 sandbox on; less information given): in the standard 300-turn setting GPT-5.6 Sol (Daybreak Blue) is more token-efficient and performs best. With 600 turns the gap narrows.
- Customer comment (SpecterOps CTO): the model completed work in under a day that earlier models had not solved after weeks of intermittent effort.

## Real-world findings

- V8 (Chrome JavaScript engine): two previously unknown vulnerabilities that chain to corrupt memory and escape the V8 heap sandbox. Reported to Google by coordinated disclosure; fixed as CVE-2026-15903 (high severity). Cause: the optimizing compiler skipped a safety check when converting values to integers, so an undefined value gives an unexpectedly large number. Used as an array index, the compiler may omit the bounds check, which allows reads and writes of other objects' memory.
- Other results: at least 5 vulnerabilities in a popular mobile OS (including a chain from an untrusted app to local privilege escalation); 3 critical vulnerabilities in a popular database (including remote code execution); over 400 vulnerabilities that can lead to privilege escalation in a popular OS kernel. OpenAI works with Daybreak partners and open-source members to disclose and fix them.

## Preparedness

- GPT-5.6 Sol: High in cybersecurity, below Critical. GPT-5.6-Cyber also reaches High and not Critical. OpenAI says it improved on directly trained tasks but not enough for Critical. GPT-5.6-Cyber was not involved in the Hugging Face exploitation. A system card is promised later.

## Access and safeguards

- Access for approved individuals and organizations through identity verification, account security, monitoring, approved-use restrictions, and legal attestations.
- OpenAI strongly encourages Daybreak customers on Codex to switch from full-access mode to auto-review mode (reviews actions that need elevated permissions before they run and can block high-risk destructive requests).
- All individual Daybreak accounts must use hardware security keys from 2026-09-01.
- More monitoring is planned; alignment training and testing get priority for later releases. Codex safety documentation was updated.
- Best practices: sandbox and isolate (no sensitive production or open internet; test sandbox boundaries); monitor agent actions with auto-review and extra human oversight for higher risk; define scope with scoped permission profiles; customize the review policy per workflow.
- Daybreak Blue is the recommended start. Teams that need advanced research, exploit development, or red teaming can ask for Daybreak Red.
