---
title: "OpenSSF Scorecard"
type: source
created: 2026-12-16
updated: 2026-12-16
author: OpenSSF
date: unknown
source_url: https://scorecard.dev/
source_path: raw/scorecard-openssf-scorecard.md
source_id: S087
publisher: OpenSSF
evidence: docs
tags: [scorecard, openssf, supply-chain, repository-checks]
---

# OpenSSF Scorecard

> The home page of OpenSSF Scorecard, a tool that scores open source repositories on 18 automated security checks.

## Summary

Scorecard checks a repository for risky practices in source, build, dependencies, testing, and maintenance. Each check gives a 0 to 10 score and a risk level, and Scorecard combines them into one score. You run it as a GitHub Action on your own repositories or from the CLI on any public repository. The home page lists 18 checks in three themes and the risk level of each. Dangerous Workflow is the only check rated Critical. The page is a product page. Its numbers (such as the 84 percent figure) come from a 2021 Synopsys report, not from OpenSSF.

## Key points

- Install time claimed: under 10 minutes for the Action and the CLI.
- Critical risk: Dangerous Workflow (unsafe patterns in GitHub Actions).
- High risk: Vulnerabilities, Dependency Update Tool, Maintained, Binary Artifacts, Branch Protection, Code Review, Token Permissions, Signed Releases.
- Medium: Security Policy, Fuzzing, SAST, Pinned Dependencies, Packaging.
- Low: License, CII Best Practices, CI Tests, Contributors.
- The Token Permissions check asks that workflow tokens are read only.
- The CLI needs a GitHub personal access token with `public_repo` scope.
- Scorecard started in November 2020.

## Practical takeaways

- Add the Scorecard GitHub Action to your repositories and read the results on each pull request.
- Fix the Critical and High checks first: remove dangerous workflow patterns, set workflow token permissions to read, turn on branch protection and required code review, add a dependency update tool, and sign releases.
- Run the CLI on a new dependency before you adopt it.
- Remember the score measures practices, not whether the code is free of bugs.

## Entities

[[openssf]], [[openssf-scorecard]], [[osv]], [[dependabot]], [[codeql]], [[oss-fuzz]].

## Concepts

[[software-supply-chain-security]], [[dependency-management]], [[ci-cd-security]], [[repository-access-control]], [[static-analysis]], [[fuzzing]], [[signing-and-provenance]].

## Notable claims & data

- The Synopsys 2021 statistic (84 percent of codebases with at least one vulnerability, an average of 158) is a third-party figure shown on the page.
- The page says 18 checks. The Scorecard project may have added checks since; check the project repository for the current list.

## Connections

Data feeds [[docs-open-source-insights-documentation]] (deps.dev shows Scorecard results). [[nist-sp-800-204d-strategies-integration-software-supply]] names Scorecard as an SCM assessment tool (PULL-PUSH-REQ-4).
