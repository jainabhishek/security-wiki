---
title: "Project Glasswing: An initial update"
type: source
created: 2026-12-16
updated: 2026-12-22
author: Anthropic
date: 2026-05-22
source_url: https://www.anthropic.com/news/glasswing-initial-update
source_path: raw/anthropic-project-glasswing-initial-update.md
source_id: S252
publisher: Anthropic
evidence: vendor-measured
models: ["Claude Mythos Preview", "Claude Opus 4.7", "Claude Opus 4.6"]
as_of: 2026-12-16
tags: [project-glasswing, anthropic, true-positive-rate, open-source-scan, disclosure, claude-security]
---

# Project Glasswing: An initial update

> Anthropic reports the first month of Project Glasswing: over 10,000 high- or critical-severity bugs found, a measured open-source true-positive rate, and a slow patch rate.

## Summary

Anthropic and about 50 partners used Claude Mythos Preview for one month. They report more than 10,000 high- or critical-severity vulnerabilities. In an open-source scan of over 1,000 projects, the model estimated 6,202 high or critical findings. Six independent firms, or Anthropic in a few cases, checked 1,752 of them: 90.6% were true positives and 62.4% were confirmed high or critical. Anthropic had disclosed an estimated 530 to maintainers and 75 were patched. Anthropic concludes that verifying, disclosing, and patching limit progress, and gives patch-speed advice and new tools.

## Key points

- More than 10,000 high- or critical-severity bugs across partners.
- Cloudflare: 2,000 bugs, 400 high or critical.
- Mozilla: 271 Firefox 150 bugs found and fixed, over ten times the Firefox 148 count found with Claude Opus 4.6.
- UK AI Security Institute: first model to solve both of its cyber ranges end to end.
- Open source: 6,202 of 23,019 estimated high or critical. Of 1,752 checked: 90.6% valid (1,587) and 62.4% high or critical (1,094). Projection: nearly 3,900.
- Disclosure funnel: about 530 disclosed (estimated high or critical), 827 more confirmed and waiting, 75 patched, 65 with public advisories.
- 1,129 unvetted bugs disclosed on maintainer request, 175 estimated high or critical.
- A high- or critical-severity bug takes on average two weeks to patch. The update says this in its passage on maintainer triage, not about partners.
- Claude Security (public beta): Claude Opus 4.7 patched over 2,100 vulnerabilities in three weeks.
- Anthropic cites a 90-day disclosure window and about 45 days after a patch.

## Practical takeaways

- Shorten patch testing and deployment. Anthropic names this as the main defender action.
- Make security fixes easy to install and release them fast if you ship software.
- Use the controls named by NIST and the UK NCSC that do not depend on one patch landing: hardened default configuration, multi-factor authentication, and full logs for detection and response.
- Budget for triage of AI-found bugs: reproduce, re-rate severity, check for existing fixes, then report.
- Trial a scanner on your own code with generally available models. Request the Glasswing harness, skills, and threat model builder if you qualify.
- Do not read the 90.6% rate as a general error rate. It covers high- or critical-rated findings that outside firms, or Anthropic in a few cases, checked, in open-source projects.

## Entities

[[anthropic]], [[openssf]], [[nist]], [[ncsc-uk]], [[claude-code]]

## Concepts

[[ai-vulnerability-discovery]], [[coordinated-vulnerability-disclosure]], [[vulnerability-management]], [[ai-patching]], [[ai-cyber-capability-and-misuse]], [[ai-security-benchmarks]], [[memory-safety]]

## Notable claims & data

- Most figures are Anthropic's. The 90.6% and 62.4% rates come from checks by six independent security firms (and Anthropic in a few cases) on a subset of 1,752 findings. Anthropic chose the subset process, and the 3,900 projection assumes the same rates hold for the rest.
- About 530 high or critical bugs disclosed and 75 patched. Anthropic says these counts may undercount patches that land without advisories.
- Partner results (Cloudflare, Mozilla, XBOW, UK AISI) are reported by those parties and cited by Anthropic. Their primary pages were not read.
- The page names the model "Claude Mythos Preview". It is not generally available, so outsiders cannot repeat the results.
- The manifest URL points to anthropic.com/research/glasswing-initial-update. The page read lives at anthropic.com/news/glasswing-initial-update, and other Anthropic posts link the research path.

## Connections

- Followed by [[anthropic-expanding-project-glasswing]] and [[anthropic-introducing-anthropic-cyber-mission]], which says that Glasswing has not yet reduced cyber risk enough.
- The open-source funnel feeds [[anthropic-oss-scanner]].
- Compare OpenAI's review-first model in [[openai-patch-planet-daybreak-initiative-support-open-source]].
- Agrees with the patch-lag theme in [[anthropic-finding-fixing-18-year-old-vulnerability-server]] and [[enisa-s-view-cybersecurity-frontier-ai-era]].
