# Introducing Gemini 3.5 Flash Cyber — Google DeepMind (raw capture)

> Source: https://deepmind.google/blog/introducing-gemini-3-5-flash-cyber/
> Publisher: Google DeepMind (Raluca Ada Popa, Four Flynn) · Date: 2026-07-21
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200; whole page read). The benchmark charts are images; the page text gives no chart values. Condensed paraphrase.

## Introduction (no heading)

- Google announces Gemini 3.5 Flash Cyber: a lightweight cybersecurity model built on Gemini 3.5 Flash and fine-tuned to find, validate, and patch vulnerabilities. Google says it beats the mainline Flash models at these tasks.
- Problem: AI agents find vulnerabilities faster than defenders fix them, so defenders need a capable, affordable, scalable model.
- Access: limited-access pilot. It will be available only to governments and trusted partners, through CodeMender, "soon", expanding over time. Reason given: dual-use risk.
- Separately, CodeMender's base capabilities reach customers with generally available Gemini models through the Gemini Enterprise Agent Platform.

## The search space problem: the advantage of lightweight models

- Deep flaws need a large search of execution paths; one expensive call to a very large model is a bottleneck.
- CodeMender calls 3.5 Flash Cyber many times so agents can check many code paths. Sub-agents then write one report.
- The speed and price allow frequent scans, launch gates, and commit scanning at scale.

## Benchmark results

- CyberGym (pass@1): CodeMender configured to call 3.5 Flash Cyber up to five times for one final report. Google says the agent was competitive with much larger models. Competitor scores are provider self-reported. (Chart values not in the page text.)
- Big Sleep evaluation (pass@1): built independently by the Big Sleep team, run without safety guardrails, on hard bugs in codebases such as Chrome and Safari. Google says 3.5 Flash Cyber surpassed mainline 3.5 Flash and 3.6 Flash significantly.
- Chrome production commit scanning pipeline (pass@1): vulnerabilities not publicly disclosed, so no contamination. Google says a significant uplift over 3.5 Flash. Newer competitor models after Opus 4.6 refuse the tasks, so they are not shown.
- V8 test with a fixed number of invocations: 55 unique confirmed issues for 3.5 Flash Cyber, 47 for mainline 3.5 Flash, 36 for Claude Opus 4.6. 10 issues were found by none of the other two. Google says weaker models loop on the same issue.

## Real-world use at Google

- 3.5 Flash Cyber in CodeMender already finds and fixes vulnerabilities in internal codebases: Chrome, Android, Cloud, Ads, YouTube.
- Cloud Vulnerability Research: in 2 hours the model found remote code execution bugs in public APIs and a memory-corruption bug in a sensitive production service. It then wrote an exploit that Google calls 100% reliable and that bypassed ASLR and W^X.
- Early feedback from Wiz and Cloud CISO Security Engineering testers: clear gain over mainline 3.5 Flash.

## Empowering defenders at scale

- Training data: OSV.dev (over 700,000 open-source vulnerabilities) and over 10 years of OSS-Fuzz results. Models learn to run standard tools, read millions of lines (Chromium), and do multi-hour analysis.
