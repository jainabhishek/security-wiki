# Introducing Aardvark: OpenAI's agentic security researcher — OpenAI (raw capture)

> Source: https://openai.com/index/introducing-aardvark/
> Publisher: OpenAI · Date: 2025-10-30
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200; whole page read). Condensed paraphrase.

## Update banner

- Update of 2026-03-06: Aardvark is now Codex Security, available as a research preview (see the Codex Security post).

## Introduction (no heading)

- Aardvark is an autonomous agent powered by GPT-5 that helps developers and security teams find and fix vulnerabilities at scale. It starts as a private beta. OpenAI says tens of thousands of vulnerabilities appear each year and wants to favor defenders.

## How Aardvark works

- It watches commits and changes, finds vulnerabilities, judges exploitability, ranks severity, and proposes patches.
- It does not use fuzzing or software composition analysis. It uses LLM reasoning and tool use: reading code, writing and running tests, using tools.
- Four stages: (1) Analysis: build a threat model of the repository's security goals and design. (2) Commit scanning: check commit-level changes against the whole repository and threat model; on first connection it scans history; it explains each finding step by step and annotates code. (3) Validation: try to trigger the bug in an isolated sandbox to confirm exploitability and reduce false positives. (4) Patching: use OpenAI Codex to attach a scanned patch to each finding for human review and one-click patching.
- It integrates with GitHub, Codex, and existing workflows. OpenAI says it also finds logic flaws, incomplete fixes, and privacy issues.

## Real impact

- Ran for several months across OpenAI's internal code and external alpha partners.
- Benchmark on "golden" repositories: found 92% of known and synthetically introduced vulnerabilities (OpenAI's figure).

## Aardvark for open source

- Used on open-source projects: vulnerabilities responsibly disclosed, ten with CVE IDs. OpenAI plans free scanning for selected non-commercial open-source repositories.
- OpenAI updated its outbound coordinated disclosure policy to a developer-friendly stance without rigid disclosure deadlines.

## Why it matters

- Over 40,000 CVEs were reported in 2024. OpenAI's testing says about 1.2% of commits introduce bugs.
- Private beta open to select partners; sign-up form on the page.

## Contributors

- Akshay Bhat, Andy Nguyen, Dave Aitel, Harold Nguyen, Ian Brelinsky, Tiffany Citra, Xin Hu, Matt Knight.
