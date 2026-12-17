---
title: "Token Exfiltration Campaign via GitHub Actions Workflows"
type: source
created: 2026-12-16
updated: 2026-12-16
author: PyPI security responder (unnamed on page)
date: 2025-09-16
source_url: https://blog.pypi.org/posts/2025-09-16-github-actions-token-exfiltration/
source_path: raw/pypi-token-exfiltration-campaign-github-actions-workflows.md
source_id: S081
publisher: PyPI Blog
evidence: advisory
tags: [incident, pypi, github-actions, trusted-publishers, token-theft]
---

# Token Exfiltration Campaign via GitHub Actions Workflows

> A PyPI incident post: attackers edited GitHub Actions workflows in many repositories to steal PyPI publishing tokens.

## Summary

PyPI's responder reports that attackers injected code into workflows of repositories that stored PyPI tokens as GitHub secrets, and sent the tokens to external servers. PyPI was not compromised, and the attackers did not publish packages. PyPI invalidated all affected tokens and told the maintainers. It recommends that maintainers replace long-lived tokens with Trusted Publishers. GitGuardian found the campaign and reported it.

## Key points

- Timeline: Sept 5 first report (`fastuuid`) through the "Report as malware" button; a second, wider report the same day went to the spam folder; the responder noticed on Sept 10; maintainers were notified Sept 15.
- Maintainers reverted workflow changes, force-pushed to remove the workflows from history, and rotated tokens.
- The post says some tokens were stolen but shows no sign of use on PyPI.
- Trusted Publishers use short-lived tokens scoped to one repository. PyPI says tokens can still be stolen, but the risk drops a lot.
- GitGuardian's own post is titled with a count of 3,325 stolen secrets. The PyPI post gives no count.

## Practical takeaways

- Publish to PyPI through a Trusted Publisher from GitHub Actions. Delete stored PyPI tokens afterward.
- Review workflow changes in every PR as code that can read secrets.
- Check "Security History" on your PyPI account for events you do not recognize.
- Make sure the inbox that receives security reports is not filtered to spam. The delay here came from a spam filter.
- Rotate any token that was stored in a repository where a workflow was altered.

## Entities

[[github]].

## Concepts

[[package-registry-security]], [[ci-cd-security]], [[secrets-management]], [[incident-response]], [[software-supply-chain-security]], [[signing-and-provenance]].

## Notable claims & data

- Evidence label `advisory`: a registry incident post. The incident date range is September 2025, which is older than most other 2026 sources.

## Connections

Motivates the controls in [[github-workflow-execution-protections-github-actions-generally-availab]] and [[openssf-principles-package-repository-security]].
