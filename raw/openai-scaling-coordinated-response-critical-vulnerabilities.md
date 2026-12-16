# Scaling a coordinated response to critical vulnerabilities — OpenAI (raw capture)

> Source: https://openai.com/index/vulnerability-response-with-ai/
> Publisher: OpenAI (Security) · Date: 2026-12-08
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200; 6,893 characters; whole page). Condensed paraphrase.

## Introduction (no heading)

- OpenAI says AI helps researchers find flaws in software used for decades, so pressure on defenders grows. It wants Codex to help the engineer who receives a vulnerability report as much as the researcher who files it.
- OpenAI continues to coordinate responses to serious vulnerabilities in software that much of the internet uses. It brings researchers, developers, and security providers together to share findings and prepare fixes before public disclosure. It uses Codex and its frontier models to trace a flaw across products, find where customers are exposed, and test protections before a patch exists.

## Understanding how far a vulnerability reaches

- Case: NemesIIS. Adam Kues of Searchlight Cyber found a serious .NET vulnerability on Windows, using Codex and OpenAI's Daybreak models. NemesIIS is a chain of logic flaws in software that Microsoft Exchange Server and SharePoint Server share. The two products use it differently, so confirming one told little about the other.
- OpenAI used Codex to analyze the binaries of both products. It confirmed the findings in controlled lab environments on systems it owns.
- Result: on the Exchange server tested, an attacker could run code without signing in (unauthenticated remote code execution). On the SharePoint server tested, the attacker needed an account that can add or edit site content.
- OpenAI and Searchlight Cyber reported jointly to Microsoft, and OpenAI notified CISA. While Microsoft built a patch, OpenAI used Codex to design and test temporary protections in its lab.
- Update note: Microsoft released a security update (CVE-2026-142748 in the link). It says the vulnerability extends beyond Exchange and SharePoint. OpenAI tells organizations to check where affected .NET Framework versions are installed and to apply the updates.

## A narrowing window for defenders

- OpenAI expects such finds to become common and attackers to get the same capabilities. Defender speed depends on many organizations working together.
- October example: researchers at Calif used an OpenAI model to find a critical PHP vulnerability. PHP maintainers led the fix. OpenAI coordinated with Wiz, Cloudflare, and others, helped test fixes, and released a tool to find potentially vulnerable PHP versions.

## Putting more capable AI in defenders' hands

- OpenAI recently expanded Daybreak access (linked to the GPT-6 Cyber announcement) for trusted security researchers, security companies, open source maintainers, and organizations that protect essential services.
- Through Patch the Planet (Trail of Bits), it helps open source maintainers investigate vulnerabilities and develop and test patches.
- OpenAI states a goal: shorten the time between finding a vulnerability and putting a fix on systems.

The post states no timelines, counts, CVE details (beyond the update note), or evaluation data.
