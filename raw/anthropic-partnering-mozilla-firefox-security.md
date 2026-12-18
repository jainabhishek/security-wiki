# Partnering with Mozilla to improve Firefox's security — Anthropic (raw capture)

> Source: https://www.anthropic.com/news/mozilla-firefox-security
> Publisher: Anthropic (Security) · Date: 2026-03-06
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200, whole page read). Condensed paraphrase.

## Introduction (no heading)

- Anthropic says Claude found more than 500 zero-days in well-tested open-source software (earlier post). Here, Claude Opus 4.6 found 22 vulnerabilities in Firefox over two weeks. Mozilla rated 14 as high severity (advisory mfsa2026-13). Anthropic says that is almost a fifth of all high-severity Firefox bugs fixed in 2025. The 22 findings came in February 2026, more than Firefox received in any single month of 2025.
- Mozilla fielded many reports, advised on which findings merit a bug report, and shipped fixes to hundreds of millions of users in Firefox 148.0.

## From model evaluations to a security partnership

- In late 2025 Opus 4.5 nearly solved all tasks in the CyberGym benchmark (reproduce known vulnerabilities). Anthropic built a harder test from past Firefox CVEs. Opus 4.6 reproduced a high share of them. Anthropic notes training-data contamination as a doubt.
- Anthropic then searched current Firefox for new bugs, first in the JavaScript engine, later elsewhere.
- After 20 minutes Opus 4.6 reported a use-after-free in the JavaScript engine. One researcher validated it in an independent virtual machine, two more confirmed it. Anthropic filed it in Bugzilla with a description and a Claude-written patch that the team validated.
- While the team validated that first bug, Claude produced 50 more unique crashing inputs. A Mozilla researcher then told Anthropic to submit findings in bulk without validating each one.
- Totals: nearly 6,000 C++ files scanned, 112 unique reports submitted. Most are fixed in Firefox 148; the rest in later releases. Anthropic thanks Mozilla for transparent triage and says Mozilla now experiments with Claude internally.

## From finding bugs to writing primitive exploits

- Anthropic gave Claude the submitted bugs and asked for an exploit for each. Success meant reading and writing a local file on the target system.
- Several hundred runs with different starting points cost about $4,000 in API credits. Opus 4.6 made an exploit in only two cases.
- Anthropic draws two points: Claude finds bugs far better than it exploits them, and finding costs about an order of magnitude less than exploiting.
- The exploits were "crude". They worked only in a test environment that removed the browser sandbox and other protections, so Firefox defense in depth would have stopped them.

## What's next: best practices

- Task verifiers: a trusted tool that tells an agent whether its output reaches the goal. Claude works best when it can check its own work. Task verifiers helped find the Firefox bugs and help with patching (Mozilla patched independently).
- A patching agent must verify two things: the vulnerability is gone (a tool reruns the original trigger) and the program still works (the test suite runs for regressions).
- Passing those checks gives a plausible patch, not a merge-ready one. Anthropic says maintainers should review AI patches like any outside patch.
- For maintainers who are overloaded, Mozilla named three things that built trust in the reports: minimal test cases, detailed proofs of concept, and candidate patches.
- Anthropic points to its published Coordinated Vulnerability Disclosure operating principles and says they follow industry norms for now and may change as models improve.

## The urgency of the moment

- Anthropic calls frontier models "world-class vulnerability researchers". It also used Opus 4.6 on the Linux kernel and other projects.
- Opus 4.6 is much better at finding and fixing than at exploiting, which favors defenders. Claude Code Security is in limited research preview.
- Anthropic expects the gap between discovery and exploitation ability to close soon. It urges developers to use the window to harden software, and says it will expand triage tooling and patch proposals for maintainers.
