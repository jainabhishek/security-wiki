# Getting an OpenSSF Baseline Badge with the Best Practices Badge System — OpenSSF (raw capture)

> Source: https://openssf.org/blog/2026/02/25/getting-an-openssf-baseline-badge-with-the-best-practices-badge-system/
> Publisher: OpenSSF (blog; author David A. Wheeler) · Date: 2026-02-25
> Captured: 2026-12-16 via `tools/fetch_text.py` (condensed paraphrase). Page title: "Secure Your OSS Project: A Guide to the OpenSSF Baseline Badge".

## Overview

- The OpenSSF Open Source Project Security Baseline (OSPS Baseline, baseline.openssf.org) is a "minimum definition of requirements for a project relative to its maturity level". It is a three-level checklist: baseline-1, baseline-2, baseline-3.
- The OpenSSF Best Practices Badge Program (bestpractices.dev) now supports the baseline criteria. Projects show a badge on their web pages.

## Steps to earn a badge

1. Go to https://www.bestpractices.dev (nine locales). Log in with a GitHub account (most users do) or a site-specific account. Grant permission on first visit.
2. Open "Projects", then "+ Add" or "Add New Project". Enter the repository URL and/or home page URL. Pick the "baseline" series or the "metal" series.
   - Baseline series: a focused checklist of only MUST security requirements, drawn partly from global cyber regulations and frameworks.
   - Metal series: a larger set with suggestions and quality issues that affect security, drawn from experience of secure FLOSS projects.
   - Both focus on security. The author encourages projects to finish both.
3. "Submit Project". The system assigns a numeric ID and examines the repository to auto-fill answers. Automated entries show in yellow with a robot symbol. Check them for accuracy.
4. Fill in each criterion: "?" (unknown, the default), "N/A", Unmet, or Met. A completion bar rises as items are Met or N/A. At 100% of baseline-1, the project earns a baseline-1 badge. Add justification text even when not required.
5. Badge claims are mostly self-assertions. In some cases automation can override false claims. Answers are public, which pushes projects to answer correctly.
6. "Save and Continue" also reruns automations. "Save and Exit" only saves.

## Example criterion

- Baseline-1 criterion OSPS-AC-01.01: when a user tries to read or modify a sensitive resource in the project's authoritative repository, the system MUST require multi-factor authentication. Projects hosted on GitHub meet it automatically (GitHub has required MFA since March 2023). Other hosts must meet it themselves.

## Versions

- The badge site supports baseline version v2025.10.10. It will soon add v2026.02.19. New requirements first appear as "future" criteria, so maintainers can adapt without losing the current badge.

## Display and automation

- Markdown for the badge: an image link `https://www.bestpractices.dev/projects/ID/baseline` pointing to `https://www.bestpractices.dev/projects/ID` (replace ID with the project's number).
- Endpoints: project data as JSON at `/projects/ID.json`; badge as SVG at `/projects/ID/baseline`; proposed edit values at `/projects/ID/SECTION/edit?PROPOSALS` with `&`-separated key=value pairs (example: `osps_ac_01_01_status=met` in section `baseline-1`). Proposals show a robot icon for review before acceptance.
- A `.bestpractices.json` file in the repository can hold proposed values. The site treats them as automation results to accept or reject.

## Author note

- David A. Wheeler directs Open Source Supply Chain Security at the Linux Foundation. The post says it is for OSS maintainers, and users should support the projects they depend on.
