---
title: Scaling a coordinated response to critical vulnerabilities
type: source
created: 2026-12-16
updated: 2026-12-16
author: OpenAI
date: 2026-12-08
source_url: https://openai.com/index/vulnerability-response-with-ai/
source_path: raw/openai-scaling-coordinated-response-critical-vulnerabilities.md
source_id: S387
publisher: OpenAI
evidence: vendor-claim
edition: December 2026 post; case study NemesIIS (.NET on Windows; Exchange and SharePoint)
status:
superseded_by: []
tags: [coordinated-disclosure, codex, daybreak, nemesiis, microsoft, php, patch-the-planet]
---

# Scaling a coordinated response to critical vulnerabilities

> OpenAI describes how it uses Codex and its models to trace one bug across products, test temporary protections, and coordinate disclosure with vendors.

## Summary

OpenAI says it coordinates responses to serious vulnerabilities in widely used software, and that it uses Codex and its frontier models to trace each flaw across products, find who is exposed, and test protections before a patch exists. The main case is NemesIIS. Adam Kues of Searchlight Cyber found a chain of logic flaws in .NET on Windows with Codex and OpenAI's Daybreak models. The flaws sit in software that Exchange Server and SharePoint Server share. OpenAI reports that, in its lab, Exchange allowed unauthenticated remote code execution and SharePoint needed an account that can add or edit site content. OpenAI and Searchlight Cyber reported to Microsoft and told CISA. Microsoft later shipped an update that covers more than those two products. OpenAI also describes an October PHP case and expanded access to Daybreak.

## Key points

- **Case: NemesIIS.** Chain of logic flaws in .NET software shared by Exchange and SharePoint. The two products use the software differently, so one result did not predict the other.
- **Codex tasks.** Analyze the binaries of both products; verify affected versions and configurations; design and test temporary protections while the patch is built. OpenAI says it confirmed findings in controlled environments on systems it owns.
- **Result.** Exchange (tested server): unauthenticated RCE. SharePoint (tested server): needs an account with add or edit rights on site content. OpenAI says this difference changes which servers a team patches first.
- **Reporting.** Joint report to Microsoft with Searchlight Cyber; CISA notified.
- **Microsoft update.** The update shows the flaw reaches beyond Exchange and SharePoint. OpenAI tells readers to find installed .NET Framework versions across Windows and apply the updates.
- **October PHP case.** Researchers at Calif used an OpenAI model to find a critical PHP bug. PHP maintainers led fixes. OpenAI coordinated with Wiz, Cloudflare, and others and released a detection tool for vulnerable PHP versions.
- **Access.** Daybreak access expanded for trusted researchers, security companies, open source maintainers, and operators of essential services. Patch the Planet (Trail of Bits) supports maintainers.
- **Outlook.** OpenAI expects attackers to get the same AI capabilities, so defenders have "a narrowing window".

## Practical takeaways

- When a library vulnerability lands, inventory every product that embeds the library, not only the one in the advisory. OpenAI's case shows two products with different exposure to one flaw.
- Test each affected configuration. Record per product whether an attacker needs authentication and what privilege.
- Plan temporary protections (disable a feature, block a path, add a filter) for the days between disclosure and patch rollout. OpenAI built and tested these in a lab.
- After a vendor update, check for broader scope than the advisory first named. Here the fix covered more than Exchange and SharePoint.
- Keep a contact path to maintainers and to CISA for reports that touch critical software.

## Entities

[[openai]], [[codex]], [[microsoft]], [[cisa]].

## Concepts

[[coordinated-vulnerability-disclosure]], [[vulnerability-management]], [[ai-vulnerability-discovery]], [[incident-response]], [[ai-cyber-capability-and-misuse]].

## Notable claims & data

- Vendor claim: OpenAI's analysis and lab results are its own. The post gives no technical detail of the flaws and no count of affected hosts.
- The post names a Microsoft update (link text `CVE-2026-142748`). I did not check the CVE identifier against Microsoft's guide.
- The post gives no disclosure timeline for NemesIIS and no timeline target.
- Daybreak and GPT-6 Cyber are named without model IDs; no model-scoped numbers appear.

## Connections

- Disclosure policy changes in the same quarter: [[anthropic-updating-coordinated-vulnerability-disclosure-policy-timelin]] (30/45 days from 2027-01-01) and [[project-zero-policy-disclosure-2026-edition]] ("Full 90", then 60, then 30).
- Both of those sources say that AI raises rediscovery risk. This post says defenders have a "narrowing window". The three agree on direction.
- Patch Tuesday context: [[microsoft-note-this-month-s-patch-tuesday]].
