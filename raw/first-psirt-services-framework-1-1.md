# PSIRT Services Framework 1.1 — FIRST (raw capture)

> Source: https://www.first.org/standards/frameworks/psirts/ (landing; the full text is at https://www.first.org/standards/frameworks/psirts/psirt_services_framework_v1.1)
> Pages read: the framework text at the v1.1 URL (the landing URL returns the same document). Purpose, structure, organizational models, operational foundations, Service Areas 1 to 6 outlines read; Service Areas 2.1, 3.1, 4.1, and 5.1 to 5.2 read in detail; Annexes skimmed by headings.
> Publisher: FIRST.Org, Inc. (Education Advisory Board) · Date: not shown on the page
> Captured: 2026-12-16 via `tools/fetch_text.py` (condensed paraphrase).

## Purpose

- The Services Frameworks describe services that computer and product incident response teams (CSIRTs, PSIRTs) may offer. Experts from the FIRST community write them. Uses: base for training material, and an initial service catalogue for new teams. They are guides, not rules; teams pick their own model.

## What a PSIRT is

- A Product Security Incident Response Team finds, assesses, and decides what to do about security vulnerabilities in the products, components, and services its organization makes or sells.
- A PSIRT is not independent of development. It is part of the secure engineering effort and the Secure Development Lifecycle. Most product vulnerabilities arrive after release, so PSIRT work is often linked to the maintenance phase, but it can help in requirements, design, and risk modeling too, and it can advise on internally found issues.
- Difference from an enterprise CSIRT: a PSIRT focuses on products. A CSIRT focuses on the organization's own systems and networks. The two should work together.
- Structure of the framework: service areas, services, functions, sub-functions. Tasks and actions live in a separate, more often updated document.

## Organizational models

- Distributed: a small core PSIRT plus representatives in product teams. Scales and spreads cost. Weak point: the people who triage and fix do not report to the PSIRT.
- Centralized: a larger PSIRT staff reporting to senior executives. Works for smaller organizations or uniform product lines. Weak point: cost and scale as the portfolio grows.
- Hybrid: a mix.
- The PSIRT needs autonomy and should report to an executive who confirms its authority. "Influencers" (standards, laws, regulations, trends) can shape the PSIRT more than stakeholders do.
- What a PSIRT does: policy and process development, educating stakeholders (product security should not be seen as a separate duty), and metrics.

## Operational foundations

- Strategic: executive sponsorship, stakeholder list (customers, outside researchers, CSIRTs, other PSIRTs, developers, support, legal, media relations), a PSIRT charter, an organizational model, management support.
- Tactical: budget, staff and training, resources and tools.
- Operational: policies and procedures; evaluation and improvement metrics.

## Service Areas

1. Stakeholder Ecosystem Management: 1.1 Internal Stakeholder Management (including internal SDL and incident postmortem); 1.2 Finder Community Engagement (finders, other PSIRTs, coordinators, researchers, bug bounty vendors); 1.3 Community and Organizational Engagement (upstream and downstream); 1.4 Downstream Stakeholder Management; 1.5 Incident Communications Coordination within the Organization; 1.6 Reward Finders with Recognition and Acknowledgement; 1.7 Stakeholder Metrics.
2. Vulnerability Discovery: 2.1 Intake of Vulnerability Reporting (ensure reachability; handle reports); 2.2 Identify Unreported Vulnerabilities (watch exploit databases, conferences, finders' publications, mass media); 2.3 Monitoring for Product Component Vulnerabilities (component inventory, third-party advisories, intelligence, supply chain intake); 2.4 Identifying New Vulnerabilities; 2.5 Discovery Metrics.
3. Vulnerability Triage and Analysis: 3.1 Vulnerability Qualification (quality gate and bug bars); 3.2 Established Finders; 3.3 Vulnerability Reproduction.
4. Remediation: 4.1 Remedy Release Management Plan; 4.2 Remediation; 4.3 Incident Handling; 4.4 Release Metrics.
5. Vulnerability Disclosure: 5.1 Notification; 5.2 Coordination; 5.3 Disclosure; 5.4 Vulnerability Metrics.
6. Training and Education: PSIRT, development team, validation team, continuing education, feedback.

## Selected function detail

- 2.1.1 Reachability: define the preferred way to submit a report (web form, ticket system, email, hotline). Publish contact details in product docs and the company site, register with major CSIRT and PSIRT lists, and tell CVE Numbering Authorities. Reserve addresses such as `psirt@`, `incidents@`, `security@` in your domain.
- 2.3.1 Component inventory: keep a list of vendors, products, and versions of included components, to find affected products fast.
- 2.3.5: set up automatic channels to tell development teams about third-party vulnerabilities; define when an issue escalates to the PSIRT.
- 3.1.1 Quality gate and bug bars: the bug bar sets minimum security quality levels. CVSS gives a score that can be turned into low, medium, high, and critical. Document the bug bar centrally and teach it to developers; align definitions across product teams.
- 4.1 Remedy plan: set a cadence for releasing remedies for supported versions so customers can plan; define a policy for products out of support.
- 5.1 Notification: tell downstream and intermediate vendors (OEMs); negotiate remediation and disclosure timelines early, often in contracts; use coordinators such as CERT/CC when many vendors are involved; set clear expectations with finders.
