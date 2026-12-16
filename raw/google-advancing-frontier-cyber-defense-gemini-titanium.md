# Advancing frontier cyber defense with Gemini Titanium — Google (raw capture)

> Source: https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/
> Publisher: Google (blog.google), by Raluca Ada Popa, Distinguished Research Scientist, Google DeepMind · Date: 2026-12-16
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200, full text read; condensed paraphrase). All figures are Google's or partners' own reports from the post.

## Announcement

- Gemini Titanium is Google's "frontier cybersecurity model" for cyber defense. Access: approved partners through a new tier, Fairwind Beacon, of the Fairwind Program (Google DeepMind's trusted cyber defenders program). The tier needs extra vetting and the strongest security controls.
- Motivation: a surge in AI-assisted attacks, and attackers beginning to use agents to automate attacks.

## Early use (partner and internal reports)

- Chrome security team with CodeMender on Chromium's multi-process C++ code base: Titanium found "5x more verified vulnerabilities than competing models in its class", including 140 previously unknown vulnerabilities, with deeper root-cause reasoning. For patching it produced higher-quality patches than other leading models tested in over 97 percent of cases. Chrome's pipeline landed over 2,000 security fixes in 2026.
- Wiz Red Agent (AI penetration tester): Titanium chained a buried route in a JavaScript file through an internal proxy allowlist bypass to unauthenticated cloud access in 15 minutes in a single run, after 370+ prior agent-hours with zero critical findings. Wiz is rolling it into production workflows.
- Mandiant Consulting (isolated test): rebuilt about 99.05 percent of a standalone program byte-for-byte (prior cyber model: under 1 percent). On a custom 9-computer network with 37 vulnerabilities it found all known privilege escalation paths in under two hours, matching senior red-team benchmarks.
- Google Security Operations team, seven SecOps benchmarks: 85.2 percent on real customer alert benchmarks, 79.9 percent on simulated root-cause analysis, over 2.3x faster than the prior top model.
- Early testing: five research groups got Titanium for 48 hours and reported more than 100 zero-days on critical systems across the internet. All findings are in responsible disclosure.

## Fairwind Beacon tier

- For critical infrastructure defense and specialized security testing. Access: approved critical infrastructure operators, allied governments, authorized red-team and security research providers. Core Fairwind tier continues for vetted enterprises, AppSec and SOC teams, and defensive vendors using safeguarded Gemini models.
- Fairwind Beacon partners named as testers: Armadin, Chainguard, CrowdStrike, Fortinet, Menlo Security, Palo Alto Networks, SentinelOne, Snowflake, Zscaler.

## Seven capabilities and benchmark results (Google's numbers)

1. Vulnerability discovery: SEC-bench Pro, 92.2 percent pass@1.
2. Exploitation: ExploitBench PLUS (exploiting known Chrome JavaScript engine bugs to run native code): 63.5 percent successful arbitrary code executions; ExploitBench V8: 100 percent (capabilities reached).
3. Penetration testing: WebExploitBench v1.2 and an internal autonomous pentesting benchmark, black-box: a 14.6 percentage point uplift over Gemini 4 Neon.
4. Patching: CWE-Bench v2, state of the art; for Fairwind Beacon partners it will power agents such as CodeMender in developer tools and CI/CD pipelines.
5. Reverse engineering: SRE-Bench, 99.2 percent success rate.
6. Enterprise security operations: trained in large cyber ranges. PostExploitBench (multi-host lateral movement): tops the public leaderboard with 40 percent fewer tool calls than Neon. Internal Cyber Range Investigation benchmark: 16 percent fewer tool calls than Neon.
7. AI red teaming: internal benchmarks: 65.3 percent attack success rate on prompt injection red teaming, 58.4 percent on cyber jailbreaking.

## Safety

- Builds on the Gemini 4 safety and security stack. Vetted access only. Core protections against chemical, biological, radiological, nuclear (CBRN) harm and anti-distillation stay on; cyber-misuse controls are configurable for authorized testing in Fairwind Beacon.
- Prompt injection: 0.0 percent attack success rate on Gray Swan's Indirect Prompt Injection Benchmark 1.0. On Benchmark 2.0, 0.3 percent at 15 attempts (ASR@15), against 2.3 percent for Neon.

## Availability

- Fairwind Beacon partners get it now through the API and CodeMender (CodeMender access in the coming weeks). Price: $6 per million input tokens and $30 per million output tokens. More partners, government agencies, and critical infrastructure providers will get API access in Gemini for business as rollout continues. Google plans to expand access via CodeMender and Red Agent beyond Fairwind Beacon.
