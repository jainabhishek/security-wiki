---
title: "Incident Report: LiteLLM/Telnyx supply-chain attacks, with guidance"
type: source
created: 2026-12-16
updated: 2026-12-21
author: Mike Fiedler, Seth Larson
date: 2026-04-02
source_url: https://blog.pypi.org/posts/2026-04-02-incident-report-litellm-telnyx-supply-chain-attack/
source_path: raw/pypi-incident-report-litellm-telnyx-supply-chain-attacks.md
source_id: S056
publisher: PyPI Blog (Python Software Foundation)
evidence: advisory
edition: pip 26.0 / 26.1 and uv behavior as described on 2026-04-02
models: []
as_of:
status:
superseded_by: []
tags: [supply-chain, pypi, incident, dependency-cooldown, trusted-publishing]
---

# Incident Report: LiteLLM/Telnyx supply-chain attacks, with guidance

> The PyPI team explains how stolen CI tokens led to malware in `litellm` and `telnyx`, gives exposure times, and lists settings that reduce the risk.

## Summary

PyPI staff report that a token leaked from an exploited Trivy dependency was used to publish malicious releases of `litellm` and `telnyx`. The malware ran at install time and sent credentials to a remote API. PyPI quarantined both packages within hours. The post then gives guidance for developers (dependency cooldowns, lock files) and for maintainers (safe release workflows, Trusted Publishers, 2FA). The timing numbers come from PyPI itself and nobody outside PyPI can check them, but the post is a registry's incident report, so its label is `advisory`.

## Key points

- The attack injects malware into popular existing packages, not new typosquats. Stolen PyPI and GitHub tokens feed the next compromise.
- `litellm` exposure: 2h 32m from upload to quarantine; over 119k downloads; 13 user reports. `telnyx` exposure: 3h 42m, quarantined automatically after reports from trusted reporters.
- PyPI infers that about 40-50% of `litellm` installs are unpinned, from about 15-20 million installs a week.
- Cooldown settings: `exclude-newer = "P3D"` in `uv`; `uploaded-prior-to = P3D` in `pip` 26.1 (the post lists 26.1 as expected April 2026, so check that it has shipped); `--uploaded-prior-to=<date>` in `pip` 26.0.
- Maintainers should avoid `pull_request_target`, pass inputs through environment variables, pin to commit SHAs, and use GitHub Environments for review.

## Practical takeaways

1. Set a global cooldown of 3 days for package installs: `exclude-newer = "P3D"` in `~/.config/uv/uv.toml`, and `uploaded-prior-to = P3D` in `pip.conf` once on `pip` 26.1 (the post lists it as expected April 2026; check that it has shipped).
2. Keep a lock file with hashes for every application: `uv lock` or `pip-compile --generate-hashes`. Do not treat `pip freeze` as a lock.
3. Keep security updates fast. Dependabot and Renovate bypass cooldowns for security fixes by default; check that yours do.
4. If you publish packages, switch from long-lived API tokens to Trusted Publishers, and require a GitHub Environment reviewer on the publish job.
5. Run Zizmor on your GitHub Actions workflows. Remove `pull_request_target` where you can.
6. Turn on phishing-resistant 2FA (hardware key) for the forge, PyPI, and email accounts.

## Entities

[[github]] · [[dependabot]] · [[osv]]

## Concepts

[[software-supply-chain-security]] · [[dependency-management]] · [[package-registry-security]] · [[ci-cd-security]] · [[secrets-management]] · [[incident-response]] · [[signing-and-provenance]]

## Notable claims & data

- PyPI reports 700-800 new projects a day (its own count).
- PyPI reports 2h 32m (`litellm`) and 3h 42m (`telnyx`) from upload to quarantine, and over 119k downloads of bad `litellm` versions.
- Both packages were hit after a token leaked through the Trivy compromise. See [[github-trivy-ecosystem-supply-chain-temporarily-compromised]].

## Connections

- Extends [[github-trivy-ecosystem-supply-chain-temporarily-compromised]]: this is the downstream effect on PyPI.
- Confirms [[github-what-s-coming-github-actions-2026-security]] on the pattern: attackers target CI automation and its credentials.
- Its trusted-publishing advice matches [[pypi-trusted-publishers-security-model-considerations]] and [[npm-trusted-publishing-npm-packages]].
- Its workflow rules match [[github-keeping-github-actions-workflows-secure-part-1]] and [[github-secure-use-reference]].
