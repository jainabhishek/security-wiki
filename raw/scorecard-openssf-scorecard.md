# OpenSSF Scorecard (raw capture)

> Source: https://scorecard.dev/
> Publisher: OpenSSF · Date: living page (no date shown; Scorecard launched November 2020 per the page)
> Captured: 2026-12-16 via `python3 -I tools/fetch_text.py` (HTTP 200, full text read; condensed paraphrase). Only the landing page was read; the linked `docs/checks.md` was not fetched.

## What it is

- Scorecard runs automated checks on open source projects for supply chain risk. It was created by OSS developers to improve the health of critical projects. Use it to assess your own repos, check new dependencies, and work with maintainers.
- It aims to guard against malicious maintainers, build system compromises, source code compromises, and malicious packages.
- Each check returns a score out of 10 and a risk level. The risk level weights the score. Weighted scores form one aggregate score. The tool also prints remediation prompts.
- Risk level depends on how easy exploitation is. Something exploitable through a pull request counts as high risk.
- The page cites a 2021 Synopsys report: by some estimates 84 percent of codebases have at least one vulnerability, averaging 158 per codebase, mostly older than two years. This is a third-party statistic.
- Name note: the project was "Security Scorecards"; it now uses the singular "Scorecard".
- The page quotes users such as Envoy, Distroless, and Kaniko. It says public data covers over 1 million of the most used OSS projects.

## How to run

- GitHub Action: install time under 10 minutes. It scans each change and alerts maintainers. You need ownership or admin rights, a personal access token for authentication, and you add it to code scanning.
- CLI: also under 10 minutes. Lets you check another repository, choose checks, and control detail. Needs a GitHub personal access token with `public_repo` scope. Standalone binaries exist.

## The 18 checks (three themes), with the risk level the page gives

Holistic security practices:
- Vulnerabilities (uses OSV): High.
- Dependency Update Tool (Dependabot, RenovateBot): High.
- Maintained: High.
- Security Policy: Medium.
- License: Low.
- CII Best Practices badge: Low.
- CI Tests: Low.
- Fuzzing (for example OSS-Fuzz): Medium.
- SAST (for example CodeQL, SonarCloud): Medium.

Source risk assessment:
- Binary Artifacts (no checked-in binaries): High.
- Branch Protection: High.
- Dangerous Workflow (dangerous patterns in GitHub Actions): Critical.
- Code Review (required before merge): High.
- Contributors (from multiple organizations): Low.

Build risk assessment:
- Pinned Dependencies: Medium.
- Token Permissions (workflow tokens read only): High.
- Packaging (official packages built and published from CI/CD): Medium.
- Signed Releases: High.

## Use cases

- Maintainers: pre-launch check, improvement planning, vetting a new dependency.
- Organizations: run the GitHub Action in CI, by default on pull requests.
- Consumers: decide on risk using public data.
