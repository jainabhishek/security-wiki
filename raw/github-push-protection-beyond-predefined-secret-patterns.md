# Push protection beyond predefined secret patterns — GitHub Changelog (raw capture)

> Source: https://github.blog/changelog/2026-10-28-push-protection-beyond-predefined-secret-patterns/
> Publisher: GitHub Changelog · Date: 2026-10-28
> Captured: 2026-12-16 via `python3 -I tools/fetch_text.py` (HTTP 200, full text read; condensed paraphrase).

Release post, public preview.

## What is new

- Push protection used to rely on predefined patterns for known secret types. GitHub now adds a classifier that judges how a possible secret is used in the code around it. GitHub built it with Microsoft Applied Sciences. It can block secrets that have no known format.
- Turn it on for repositories that already have both push protection and AI-detected secret scans enabled.
- It runs next to the pattern-based detectors for new pushes, commits in the GitHub UI, and file uploads. A detected secret causes GitHub to reject the change and show the location.
- GitHub reports early results: the classifier more than doubled the number of pushes where push protection caught a secret, with user-reported precision "rivaling" that of issuer-defined detectors from secret scanning partners. No numbers beyond "more than doubled" are given.
- To clear a block: remove the secret from every commit in the push, then push again. Existing bypass and delegated bypass workflows still apply. Agents must get authorization before they bypass or work around a block.

## Availability and enablement

- Off by default. Public preview. Available on github.com to organizations with GitHub Secret Protection (GHSP) or GitHub Advanced Security (GHAS).
- Repository path: Settings > Advanced Security > Secret Protection > AI-detected secrets > Block AI-detected secrets.
- Organization or enterprise path: Settings > Advanced Security > Security Configurations > Secret Protection > Secret scanning > AI-detected secrets > Block AI-detected secrets. Create or edit a custom security configuration with GHSP or GHAS and secret scanning enabled. Apply it to the repositories.
- Security configuration REST API fields (set each to `enabled`):
  - AI-detected secrets: `secret_scanning_generic_secrets`
  - Push protection: `secret_scanning_push_protection`
  - Block AI-detected secrets: `secret_scanning_generic_secrets_push_protection`
- Cost: AI detection in push protection consumes AI credits. Billing starts when you opt in and enable it. AI-detected secret alerts from post-push scanning stay included with GHSP and GHAS at no extra charge.
