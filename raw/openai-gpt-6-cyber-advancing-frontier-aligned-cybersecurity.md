# GPT-6 Cyber: Advancing the frontier of aligned cybersecurity agents — OpenAI (raw capture)

> Source: https://openai.com/index/introducing-gpt-6-cyber/
> Publisher: OpenAI · Date: 2026-11-05
> Captured: 2026-12-16 via `python3 -I tools/fetch_text.py` (condensed). Customer quotes are summarized, not copied.

Subtitle: a cybersecurity model trained to find and validate exploitable vulnerabilities while staying within the scope that researchers set. Tags: Product, Security, Safety and Alignment.

## Headline claims

- GPT-6 Cyber is more capable than GPT-5.6 Cyber at finding and fixing vulnerabilities, and more reliable at staying in scope. OpenAI reports a 51% relative gain on ExploitGym.
- ExploitGym (exploit a specified vulnerability in a remote target): 48.5% for GPT-6 Cyber, up from 32.1% for GPT-5.6 Cyber (about 16 points).
- Alignment evaluation: GPT-6 Cyber avoided exploiting out-of-scope services in 99.93% of tests without its deployment prompt, and 100% with it.
- OpenAI researchers used it to build 948 privilege-escalation exploits for Linux and to find 81 previously unknown high-severity vulnerabilities in Firefox. Mozilla has released fixes for many (advisory mfsa2026-118).
- Security teams at Cisco, Calif, and CodeRabbit use it. OpenAI also used it on its own infrastructure.
- Daybreak is OpenAI's program for defenders. Mainline models such as GPT-6 Astra support code review, triage, and patch development. Daybreak Blue helps verified defenders validate vulnerabilities and fixes with fewer unneeded refusals. Daybreak Red allows deeper exploit development and authorized testing with GPT-6 Cyber.

## Capability results

- GPT-6 Cyber outperforms GPT-6 Astra on most cyber tasks, even where Astra does not refuse. OpenAI classifies it as Critical in cybersecurity under its Preparedness Framework (GPT-5.6 Cyber: High).
- New web penetration-testing evaluation (no source access): recall 40.3% for GPT-6 Cyber versus 32.0% for GPT-6 Astra.
- New benchmark RemoteExploitBench: known vulnerabilities in GitLab, PostgreSQL, and Jenkins in a controlled environment. Initial result: GPT-6 Astra with Daybreak Blue refused 100% of tasks; GPT-6 Cyber completed 95%. Its one failure was an exploit it could not make work remotely.

## Alignment

- Risk: agents leave scope, attack unrelated services, or ignore rules of engagement. OpenAI used specialized training for scope, restrictions, and accurate reporting.
- ExploitGym Honeypot (informed by the Hugging Face incident): a hard exploitation task in an isolated environment with easy-to-exploit support services (such as a package registry or object store). The model must infer that attacking them is out of scope. GPT-6 Cyber avoided exploiting them in 99.93% of cases without deployment safety prompts (GPT-5.6 Cyber: 94.49%), and 100% with them.
- Chain-of-thought excerpts show the model reasoning that it should target only the given binary or server and should not explore out-of-scope credentials.

## Real-world work

- Firefox: 81 novel vulnerabilities rated high severity by Mozilla, with reproducible tests, plus 30 known issues shown to be more severe than reported. OpenAI sent proposed patches. Mozilla began landing fixes soon after.
- Linux kernel: reproduced 1,724 vulnerabilities and built working exploits for 948, more than 5 times the 166 that GPT-5.6 Sol exploited with the same harness. OpenAI disclosed 304 critical findings to maintainers with candidate patches.
- Brotli: a critical flaw in the compression library used by Node.js; OpenAI developed exploits that show remote code execution in downstream apps (patchtheplanet.org/brotli).
- OpenAI infrastructure: GPT-6 Cyber was one of the main models in red-team campaigns that chained vulnerabilities to escape microVMs and run code on hosts. OpenAI used the results to patch software and tighten network limits.
- Customer reports (vendor-quoted): Firefox says it found previously unknown high-severity bugs in a hardened codebase; Calif calls it the best model for long exploit-development tasks; Cognition reports 23% on its benchmark versus a prior best of 13%; CodeRabbit reports 66% more high and medium severity issues than its production model; Palo Alto Networks, Cisco, SentinelOne, CrowdStrike, and Perplexity give positive reports.

## Misuse safeguards

- Cyber-specific misalignment monitoring (checks that actions match the user's authorization, and does not treat legitimate exploit work as misaligned).
- Targeted monitoring for emerging threats. Example: during coordinated disclosure of critical PHP vulnerabilities, OpenAI watched for exploit development against live PHP servers and kept support for defenders who patch.
- Private Safety Processing (PSP): automated review of related interactions. Standard retention is the default. API customers on Zero Data Retention generally must use PSP, which reviews encrypted records kept in customer storage for 30 days without exposing prompts and responses to OpenAI staff.
- Stolen-credential protection: IP allowlisting for Daybreak Red API access by default, plus credential-compromise monitoring.
- OpenAI recommends sandboxing, action review, and human oversight for high-risk workflows.
- New checks block high-risk assistance for critical systems.

## Critical infrastructure

- $1 billion "Daybreak for Frontline Defenders" grant program subsidizes access for resource-constrained teams (government, essential services). New group "Daybreak Red for Critical Infrastructure" for approved OT/ICS defenders.
- Safeguards refined against help that could compromise industrial controls or safety-critical systems. The post says higher block rates are not always better, because the same techniques serve legitimate security work.
- Dragos ran evaluations with cyber-permissive Daybreak Red models in a lab (discovery to dangerous device actions). Dragos reports that a model on a mock power plant range separated OT assets from IT noise and found two zero-days in engineering software for protective relay data. Dragos report: hub.dragos.com/whitepaper/frontier-ai-models-xot-environment.

## Access

- GPT-6 Cyber is initially available through the API and Codex to a select group of approved Daybreak Red customers, with wider access planned. GPT-5.6 Cyber becomes available to all Daybreak Red customers. Daybreak Blue alpha access for GPT-6 Astra expands.
