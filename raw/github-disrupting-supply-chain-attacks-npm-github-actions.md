# Disrupting supply chain attacks on npm and GitHub Actions — GitHub Blog (raw capture)

> Source: https://github.blog/security/supply-chain-security/disrupting-supply-chain-attacks-on-npm-and-github-actions/
> Publisher: GitHub Blog · Date: 2026-07-28 (7-minute read; authors Greg Ose and Zachary Steindler)
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200, condensed). Read in full.

## Introduction

- GitHub reports a pattern over the past year of supply chain attacks that target package repositories and CI/CD systems to spread malware to hundreds of open source projects fast. The malware looks for credentials, to spread further and for later use.
- Earlier posts in the series: "Our plan for a more secure npm supply chain" (September 2025), "Strengthening supply chain security: Preparing for the next malware campaign" (December 2025), "What's coming to our GitHub Actions 2026 security roadmap" (March 2026).
- Stance: no single capability stops these attacks. GitHub prioritizes the mitigations that break the most impactful links in the attack chain.

## Changes by attack stage (each with its date)

**Initial compromise**
- npm account protection for high-impact accounts (June 2026): these accounts go into read-only mode for 72 hours after an email change or a use of a 2FA recovery code. This gives maintainers time to react to phishing-driven takeover.
- Safer `pull_request_target` defaults for `actions/checkout` (June 2026): checkout no longer fetches untrusted fork code in commonly exploited triggers unless you opt out after reviewing risk. The change was also backported to older versions. It targets "pwn requests".
- Workflow execution policies (June 2026): enterprise, organization, or repository policies for who can trigger workflows and which trigger types are allowed.
- Read-only Actions cache for untrusted triggers (June 2026): less trusted workflows can no longer modify cache entries shared with other workflows. This closes cache poisoning as a path to release and publishing credentials.

**Exfiltrating credentials**
- npm trusted publishing now supports CircleCI (April 2026). GitHub calls removing long-lived credentials from CI/CD "the number one thing you can do".
- Actions network firewall (technical preview): logs all outbound network traffic from workflow runs. Egress restrictions and block policies are planned.

**Propagating the attack**
- Staged publishing for npm (May 2026): opt-in. A publish with credentials only stages the package. Approval plus 2FA in the npm CLI or on npmjs.com is needed to release it. This separates CI credentials from the right to publish.
- npm v12 breaking changes (announced June 2026): install scripts disabled by default (re-enable by approving specific scripts); dependencies via git or remote URLs disabled by default.
- Dependabot version updates default cooldown (July 2026): a pull request opens only after a release has been available at least three days. Security updates still open immediately.

**Identify and respond**
- Self-service credential revocation (June 2026): revoke all credentials for a user in an enterprise instantly. Builds on enterprise credential management tools from February.
- Credential revocation API (March 2026): extended to GitHub OAuth and App tokens (first introduced for personal access tokens in April 2025). Lets anyone revoke leaked credentials found in public content.

## What's next

GitHub says more secure-by-default changes are coming and points to its changelog.
