# Patch the Planet: a Daybreak initiative to support open source maintainers — OpenAI (raw capture)

> Source: https://openai.com/index/patch-the-planet/
> Publisher: OpenAI · Date: 2026-06-22
> Captured: 2026-12-16 via `python3 -I tools/fetch_text.py` (condensed). The Trail of Bits post and the HackerOne and Calif pages were not read.

## What it is

- Patch the Planet is a Daybreak initiative built with Trail of Bits. It pairs AI-assisted research (OpenAI's most cyber-capable models) with expert human review, to find vulnerabilities in critical open-source software and help patch them.
- Aim: reduce maintainer load. Security engineers review findings before they reach maintainers, build patches and tests with projects, and leave reusable workflows.
- Trail of Bits committed its entire security research organization for the initial surge. HackerOne and Calif help with triage, coordinated disclosure, and extra discovery.

## How it works

- Each engagement starts with the maintainer. Work covers vulnerability validation, patch development, CI/CD improvements, or longer-term security engineering. Disclosure uses the project's own channels.
- Initial projects: cURL, NATS Server, pyca/cryptography, Sigstore, aiohttp, the Go project, freenginx, Python, python.org. More in later rounds.
- Researchers use frontier models and Codex Security. Projects get ChatGPT Pro, conditional access to Codex Security, and API credits for development, maintainer automation, and release workflows. Trail of Bits built AI-assisted workflows for deduplication, triage, and patching.

## Early results (OpenAI and Trail of Bits report)

- Trail of Bits engineers worked full-time with Codex and GPT-5.5-Cyber on 19 open-source projects. They found hundreds of security issues and merged dozens of patches. Many are still in coordinated disclosure.
- Reusable outputs: fuzzing harnesses, historical-CVE analysis pipelines, differential-testing systems, threat models, bigger test suites, and workflows for deduplication, false-positive filtering, severity correction, and patch generation.
- Fuzzing lab in under a day: repeated Codex `/goal` runs with GPT-5.5-Cyber built a lab with dozens of entry points, builds, platforms, and seeds. Trail of Bits estimates the manual job would take at least several weeks.
- Variant pipeline: ingests historical CVEs, extracts patterns, searches target code for related flaws, sends candidates through judging agents that deduplicate and filter, and routes the best evidence to engineers. Models were especially good at variant analysis.
- Differential testing in days: Codex wrote the glue code so several implementations of one protocol could be fuzzed against each other. Past work of this kind took weeks or months.
- Spec-based testing: threat models, attack taxonomies, invariant tests, and property-based tests from specifications and RFCs.
- Human review gate: Trail of Bits engineers manually reviewed every issue before it reached a maintainer: reproduce evidence, check project documentation and threat models, remove duplicates, reassess severity, prioritize. They write patches to maintainer preferences. Maintainers decide what ships and how disclosure goes. The post says models produce many false positives that worsen the maintainer backlog.

## Broader Daybreak findings (details withheld where disclosure continues)

- Linux kernel: GPT-5.5-Cyber examined components across more than 30 million lines, flagged issues, validated dynamically, and produced 8 kernel pointer information leak PoCs and 24 local privilege escalation exploits. Hundreds of issues were found; this is the subset with automatic PoCs.
- OpenBSD: a 23-year-old use-after-free in the kernel's System V semaphores; reproduced as an unprivileged local user to root escalation.
- FreeBSD: Calif used Codex for several local privilege escalations (advisories FreeBSD-SA-26:18, 26:19, 26:21). In a wider campaign OpenAI confirmed 34 vulnerabilities and 7 local privilege escalation PoCs.
- dnsmasq: Codex Security independently found vulnerable patterns matching four of six CVEs fixed in 2.92rel2 (CVE-2026-4890, -4891, -4892, -5172).
- HTTP/2 Bomb: Calif used Codex to find a denial-of-service technique affecting NGINX, Apache, IIS, and Pingora. Calif's analysis suggests over 880,000 Internet-facing sites run affected software with HTTP/2 on.
- Chrome V8: five exploitable vulnerabilities reported, three found and fixed within days of being introduced. Safari/WebKit: over 10 exploitable vulnerabilities in about a week. Firefox: OpenAI Preparedness found a WebAssembly vulnerability (CVE-2026-8390) with GPT-5.5 during safety evaluations; Mozilla patched it two days before Pwn2Own Berlin, and five of six registered Firefox entries withdrew; no Firefox exploit was shown.
- Next: deeper technical reports once disclosures finish. Maintainers can apply at trailofbits.com/patch-the-planet.
