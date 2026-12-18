---
title: "OWASP Top 10 CI/CD Security Risks"
type: source
created: 2026-12-16
updated: 2026-12-16
author: OWASP project leaders (Daniel Krivelevich, Omer Gil, Ory Segal)
date: unknown
source_url: https://owasp.org/www-project-top-10-ci-cd-security-risks/
source_path: raw/owasp-top-10-ci-cd-security-risks.md
source_id: S085
publisher: OWASP
evidence: community-guide
edition: Original list (2022 per the manifest); the page shows no date
tags: [ci-cd, owasp, risk-list, pipeline]
---

# OWASP Top 10 CI/CD Security Risks

> An OWASP Lab project that names ten risks in CI/CD systems and gives prevention steps for each.

## Summary

The list targets defenders of CI/CD systems. The risks are CICD-SEC-1 to CICD-SEC-10: insufficient flow control, inadequate identity and access management, dependency chain abuse, poisoned pipeline execution, insufficient pipeline-based access controls, insufficient credential hygiene, insecure system configuration, ungoverned third-party services, improper artifact integrity validation, and insufficient logging. Each risk page has a definition, an impact description, recommendations, and references to real incidents. OWASP classifies it as a Lab project, not a flagship project, and the page shows no date. It is a community guide, not a formal standard. This capture reads the landing page and all ten risk pages.

## Key points

- CICD-SEC-1: no single account should be able to ship code or artifacts alone. Use branch protection with few exclusions, limit auto-merge, accept artifacts only from a pre-approved CI service account.
- CICD-SEC-3: pull packages through an internal proxy, verify checksums and signatures, pin versions, and run install scripts in a context without secrets.
- CICD-SEC-4: run unreviewed code on isolated nodes without secrets. Avoid or gate pipelines from forks. Review CI config files before they run.
- CICD-SEC-5 and 6: scope secrets per pipeline and step, use temporary credentials, scan for secrets on push and in history, keep secrets out of logs and artifacts.
- CICD-SEC-7: debug access on an execution node can expose every secret in memory and the node identity.
- CICD-SEC-8: manage third parties by approval, integration, visibility, and deprovisioning.
- CICD-SEC-9: verify commit signatures, use in-toto, SLSA, and Sigstore, and verify hashes of third-party resources.
- CICD-SEC-10: turn on logs (they are off by default), send them to a SIEM, and alert on anomalies.
- Incidents named: PHP git repository backdoor, Homebrew auto-merge bypass, Stack Overflow TeamCity, Codecov, dependency confusion against several companies.

## Practical takeaways

- Run a self-audit: for each of the ten risks, write who owns the control in your CI and what evidence shows it works.
- Set fork pull request workflows to require approval, and give them no secrets.
- Put CI configuration files under code review with branch protection on the branches that trigger sensitive pipelines.
- Replace long-lived CI secrets with short-lived ones, and scope them per job.
- Inventory every OAuth app, marketplace app, and plugin connected to your SCM and CI. Remove unused ones.
- Turn on audit logs for SCM, CI, and the registry, and send them to one place.

## Entities

[[owasp]], [[slsa]], [[sigstore]].

## Concepts

[[ci-cd-security]], [[software-supply-chain-security]], [[dependency-management]], [[secrets-management]], [[repository-access-control]], [[signing-and-provenance]], [[incident-response]].

## Notable claims & data

- OWASP states the list comes from research into attack vectors and analysis of high-profile breaches. It gives no counts or rankings data.
- Time-scoped: the list predates the 2024 to 2026 attacks on GitHub Actions workflows and AI coding agents in CI.

## Connections

Matches the requirements in [[nist-sp-800-204d-strategies-integration-software-supply]] (PULL-PUSH-REQ-3 aligns with CICD-SEC-4). Real cases: [[pypi-token-exfiltration-campaign-github-actions-workflows]]. Defaults that answer CICD-SEC-4: [[github-workflow-execution-protections-github-actions-generally-availab]].
