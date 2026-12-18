# Daybreak: Tools for securing every organization in the world — OpenAI (raw capture)

> Source: https://openai.com/index/daybreak-securing-the-world/
> Publisher: OpenAI · Date: 2026-06-22
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200; whole page read). Condensed paraphrase.

## Introduction (no heading)

- OpenAI expands Daybreak to "democratize" patching at machine speed. It says its models found and patched critical bugs in major browsers, network infrastructure, FreeBSD, and the Linux kernel.
- Four launches: (1) an update to the Codex Security plugin; (2) the full version of GPT-5.5-Cyber for trusted defenders (after a permissive-only preview); (3) the Daybreak Cyber Partner Program; (4) Patch the Planet, founded with Trail of Bits with HackerOne and Calif.
- Patch the Planet: more than 30 open-source projects committed; first participants include cURL, Go, Python, Sigstore, pyca/cryptography.

## Cyber defense at an inflection point

- OpenAI says the bottleneck moved from finding bugs to patching them. A report alone protects no one; value comes from validating, assessing impact, patching, testing, coordinating disclosure, and deploying.
- Daybreak combines OpenAI's frontier models, Trusted Access for Cyber, Codex Security workflows, and partners.

## From findings to fixes with Codex Security

- Since the March 2026 research preview, Codex Security cloud scanned over 30 million commits in more than 30,000 codebases. Human reviewers marked over 70,000 findings fixed; over 500,000 findings were determined fixed automatically.
- Workflow: learn the code and threat model (or generate one), find plausible bugs, check reachability, gather validation evidence, write a targeted patch, verify. Humans decide which findings to investigate and which changes to apply.
- Plugin update: deep scans or review of recent changes; reports with severity, locations, evidence, and fix guidance; attack-path tracing; threat models; patches for review. It can triage findings from scanners, advisories, bug-bounty reports, or tickets. Export: SARIF files, CodeQL queries, existing vulnerability management systems. Runs in Codex CLI pipelines or the Codex app.

## GPT-5.5-Cyber

- More permissive and more capable than the preview, for authorized cyber work. Retains GPT-5.5's general ability.
- CyberGym: 85.6% (single model) versus 81.8% for GPT-5.5. OpenAI says this is its highest single-model CyberGym score.
- ExploitGym (turn known bugs into working exploits): 39.5% versus 25.95% for GPT-5.5.
- SEC-bench Pro (long-horizon discovery and PoC generation): 69.8% versus 63.1%.
- OpenAI works with CAISI on pre-deployment tests of GPT-5.5 and 5.5-Cyber, and with ONCD and OSTP on a June 2026 Executive Order.
- For most defenders, GPT-5.5 with Trusted Access for Cyber plus Codex Security is the starting point. GPT-5.5-Cyber is for verified defenders and comes with stronger verification, monitoring, scoped controls, and review.
- Early Daybreak work helped find and validate bugs in Firefox, V8, Safari, OpenBSD, FreeBSD, and HTTP/2 implementations.

## Daybreak Cyber Partner Program

- Security vendors and service providers can use GPT-5.5 with Trusted Access for Cyber in their products. Direct model access stays with the partner. OpenAI works with partners on safeguards, monitoring, and abuse prevention.

## Patch the Planet

- Funds expert researchers who use Codex Security and OpenAI models to work with maintainers. Cited research: 94% of widely used projects in a Linux Foundation and Harvard study had fewer than ten developers writing over 90% of the code added in a year.
- Process: consult maintainers on priorities and disclosure; researchers validate and deduplicate bugs and patches before maintainers see them.
- Projects get ChatGPT Pro, conditional Codex Security access, and API credits.
- First five-day sprint: hundreds of issues for review, dozens of patches merged, reusable fuzzing, variant-analysis, differential-testing, and specification-based testing workflows (see the Trail of Bits post of 2026-06-22).

## Critical infrastructure

- Trusted Access for Cyber partnerships set up in the past month with Australia, Canada, France, Germany, Japan, Republic of Korea, and EU institutions such as ENISA. Growing UK partnership.
- OpenAI plans safeguards tailored to critical infrastructure operators and to enterprise customers' systems.
