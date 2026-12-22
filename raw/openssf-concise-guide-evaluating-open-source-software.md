# Concise Guide for Evaluating Open Source Software — OpenSSF Best Practices WG (raw capture)

> Source: https://best.openssf.org/Concise-Guide-for-Evaluating-Open-Source-Software
> Publisher: OpenSSF Best Practices Working Group · Date: 2025-03-28 (version history: initial 2023-11-21; structure refactor 2025-04-23)
> Captured: 2026-12-16 via `tools/fetch_text.py` (full page read; condensed paraphrase).

Purpose: before you adopt an open source dependency or tool, find candidates and test the leading ones. The tools named in the guide are examples only. Each rule has a "Done" checkbox column.

## Initial assessment

- Consider necessity: avoid a dependency if an existing component works. Each one adds attack surface, including its transitive dependencies.
- Verify authenticity: confirm the authorized source, not a personal or attacker fork. Check the name and project site link, the fork relation on GitHub or GitLab, foundation affiliation, creation time, and popularity. This counters typosquatting.

## Maintenance and sustainability

- Activity level: significant commits in the last 12 months.
- Communication: recent releases or announcements.
- Maintainer diversity: more than one maintainer, ideally from different organizations. The guide notes that many widely used projects have one maintainer.
- Release recency: last release within 12 months.
- Version stability: a version string such as "0..." or one with "alpha" or "beta" signals instability.

## Security practices

- Assessment framework: SAFECode, Principles for Software Assurance Assessment (2019).
- Best practices certification: an OpenSSF Best Practices badge (bestpractices.dev), or progress toward it.
- Dependency management: the project's own dependencies are fairly current.
- Repository security: branch protection and similar features.
- Security audits: look for audits and check that findings are fixed. OpenSSF keeps a "security-reviews" list.
- Security development: the Concise Guide for Developing More Secure Software, or the OpenSSF Open Source Security Baseline.
- Security documentation: an assurance case.
- Security response: timely fixes, fixes for older releases, an LTS version.
- Security scores: deps.dev, including the OpenSSF Scorecard score and known vulnerabilities.
- Testing practices: automated tests in CI, and coverage.
- Vulnerability status: no known important vulnerabilities, especially long-known ones. The guide suggests OpenChain Security Assurance Specification 1.1 to check on ingest and as new ones appear.

## Usability and security

- Interface design (for example parameterized queries), interface stability, secure defaults (if defaults and simple examples are insecure, avoid it), security guidance, vulnerability reporting instructions.

## Adoption and licensing

- License clarity: every component has a license, a widely used OSI license if open source, consistent with your use. The guide says projects with no clear license often lack other good practices.
- Name verification: a similar, more popular name suggests typosquatting.
- Adoption and suitability: prefer software with real use, and avoid "Hype Driven Development".

## Practical testing

- Behavior testing: add the dependency as a test in an isolated environment and watch for data exfiltration.
- Dependency impact: check for unexpected or unnecessary indirect production dependencies (for example dev-only packages shipped to production).

## Code evaluation

- Code completeness (many TODOs), malicious code check (per the paper "Backstabber's Knife Collection": inspect install scripts, data exfiltration from `~/.ssh` and environment variables, encoded or obfuscated values that get executed, and recent commits), sandbox testing, security implementations (input validation, parameterized statements), security reviews, static analysis results, test validation (run the project's tests).

## Additional resources

Tidelift guide to choosing packages well (February 2021); David A. Wheeler, "How to Evaluate Open Source Software / Free Software (OSS/FS) Programs".
