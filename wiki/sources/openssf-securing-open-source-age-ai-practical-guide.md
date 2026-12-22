---
title: "Securing Open Source in the Age of AI: A Practical Guide"
type: source
created: 2026-12-22
updated: 2026-12-22
author: Chris Aniszczyk, David A. Wheeler, Christopher Robinson
date: 2026-05-15
source_url: https://openssf.org/resources/securing-open-source-in-the-age-of-ai-a-practical-guide/
source_path: raw/openssf-securing-open-source-age-ai-practical-guide.md
source_id: S199
publisher: OpenSSF and CNCF
evidence: community-guide
edition: Version 1.0, May 2026
models: []
as_of:
status:
superseded_by: []
tags: [open-source, ai-reports, disclosure, slopsquatting, threat-modeling, maintainers]
---

# Securing Open Source in the Age of AI: A Practical Guide

> OpenSSF and CNCF advice for maintainers who receive AI-made reports and code, and for researchers who send them.

## Summary

The guide has 20 pages and names three audiences: maintainers, security engineers and researchers, and the wider community. It has a section for each of the first two. Maintainers learn how to set up a project so that AI-made contributions and reports arrive in a usable form. Researchers learn what to send with an AI-assisted report. The authors claim that AI does not change the fundamentals of open source security, and that it changes the speed of attacks, reports, and fixes. The guide is advice from experience. It gives almost no measurements, so the label is `community-guide`. The PDF gives only "May 2026". The day in `date:` matches the `datePublished` field of the publisher's page, read 2026-12-22.

## Key points

- Publish a security policy, reporting guidelines, and a threat model. Consider an AI policy (p. 8-9).
- A threat model that names forbidden or unsupported configurations lets you decline reports that depend on them (p. 8-9).
- Outside severity ratings, from people or AI, often run too high, because the rater does not know your controls (p. 6).
- A persona prompt alone is not enough. The guide cites studies in which it gave less secure results, and says this may not hold for the newest models (p. 9).
- Large public models are shared, and some train on your data. An attacker may infer or extract data from shared infrastructure. A model on your own hardware keeps data inside your trust boundary, with fewer advanced features (p. 10).
- Models suggest old, vulnerable dependencies and packages that do not exist. Attackers register the invented names (p. 12).
- A signature helps only when someone verifies it (p. 12).
- A good AI-assisted report has a private proof of concept, a test case, a statement of AI use, and a proposed patch where possible (p. 14-16).
- Some projects refuse AI-made code or AI-made analysis. The guide tells reporters to respect that choice (p. 16).

## Practical takeaways

1. Add reporting guidelines to `SECURITY.md`: the affected code, a private proof of concept, how to exploit it, and a proposed patch where possible.
2. Write a short AI policy for contributions. Say what you accept and what you refuse.
3. List the configurations you do not support in your threat model.
4. Score each reported vulnerability again in your own context before you set a fix date.
5. When your team reports a bug in someone else's project, read its rules first. If the project refuses AI-made code or analysis, leave that material out. You can still report the bug: this wiki advises that a person reproduces it and writes the report. Send the proof of concept in private, with a test and, where possible, a patch. Say how you used AI.
6. Help the upstream project before you fork it. A fork makes you the owner of every later fix.
7. Set a spending limit before you run AI scans. The limit is this wiki's advice: the guide warns only that one task can use a whole budget (p. 7).

## Entities

[[openssf]]

## Concepts

[[coordinated-vulnerability-disclosure]] · [[threat-modeling]] · [[package-hallucination]] · [[vulnerability-management]] · [[ai-vulnerability-discovery]] · [[ai-patching]] · [[ai-generated-code-risks]] · [[software-supply-chain-security]] · [[signing-and-provenance]]

## Notable claims & data

- One vulnerability report can take a developer 1 to 8 hours to review (p. 14). The guide names no source for the range.
- The authors saw report quality improve a few months into 2026 (p. 3). They give no figures.
- The guide says that models from different providers suggest the same invented packages (p. 12). It gives no rate. Measurements differ: [[usenix-have-package-you-comprehensive-analysis-package-hallucinations]] found that most invented names came from one model only. [[arxiv-range-shrinks-threat-remains-re-evaluating-llm]] found 104 names that all five of its models invent.

## Connections

- Related: [[github-guide-coordinated-vulnerability-disclosure-open-source-projects]] and [[openssf-security-focused-guide-ai-code-assistant-instructions]].
- The guide tells researchers to start with the OpenSSF guidance for finders (p. 14). This wiki has read only the maintainer guide from that repository.
- [[openssf-finding-fixing-software-vulnerabilities-ai-guide-developers]] covers how to run the scans.
- [[arxiv-oss-crs-liberating-aixcc-cyber-reasoning-systems]] describes the OSS-CRS project that the guide names.
