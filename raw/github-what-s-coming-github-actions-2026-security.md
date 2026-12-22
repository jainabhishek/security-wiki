# What's coming to our GitHub Actions 2026 security roadmap — GitHub Blog (raw capture)

> Source: https://github.blog/news-insights/product-news/whats-coming-to-our-github-actions-2026-security-roadmap/
> Publisher: GitHub Blog · Date: 2026-03-26 (updated 2026-03-30)
> Captured: 2026-12-16 via `tools/fetch_text.py` (full page read; condensed paraphrase).

Authors: Greg Ose, Stephen Glass. About 10 minutes read.

## Why this matters right now

- GitHub cites incidents at `tj-actions/changed-files`, Nx, and `trivy-action`. Its summary of the attacker playbook: untrusted code runs through a flaw; malicious workflows run without observability; compromised dependencies spread to thousands of repositories; over-permissioned credentials leave through open network access.
- The 2026 roadmap has three layers: ecosystem (deterministic dependencies, safer publishing), attack surface (policies, secure defaults, scoped credentials), infrastructure (observability and network limits on runners).

## 1. A more secure Actions ecosystem

- Problem: action dependencies resolve at run time through mutable references (tags, branches). Commit SHAs help but are hard to manage at scale, and transitive dependencies stay opaque.
- Change: a `dependencies:` section in workflow YAML locks all direct and transitive dependencies to commit SHAs. GitHub compares it to Go's `go.mod` plus `go.sum`.
- Effects: deterministic runs; dependency changes show as pull request diffs; hash mismatch stops a run before jobs start; composite actions no longer hide nested dependencies.
- Flow: resolve through GitHub CLI, commit the lock data into the workflow, update by re-running resolution and reviewing the diff.
- Milestones: public preview in 3-6 months; general availability in 6 months.
- Later: publishing moves toward immutable releases with stricter release rules.

## 2. Secure defaults and policy

- Policy-driven execution built on GitHub rulesets. Central policy controls who can trigger workflows and which events run.
- Policy dimensions: actor rules (users, roles such as repository admin, trusted automation such as GitHub Apps, GitHub Copilot, Dependabot) and event rules (`push`, `pull_request`, `workflow_dispatch`, and others).
- Examples: limit `workflow_dispatch` to maintainers; prohibit `pull_request_target` entirely and allow only `pull_request`, so external contributions run without secrets or write permission.
- Policies apply org-wide through rulesets and repository custom properties.
- Evaluate mode: rules do not enforce, but each run that would have been blocked shows in policy insights.
- Milestones: public preview in 3-6 months; GA in 6 months.

### Scoped secrets

- Today secrets scope to a repository or organization only. Reusable workflows inherit them broadly.
- Scoped secrets bind to: repositories or organizations; branches or environments; workflow identities or paths; trusted reusable workflows (callers do not pass secrets).
- Effects: no implicit inheritance; modified or unexpected workflows get no credentials.
- Permission change: write access to a repository will no longer grant secret management. A dedicated custom role will; repository, organization, and enterprise admin roles keep it.
- Milestones: scoped secrets and reusable workflow inheritance: preview in 3-6 months, GA in 6 months. Secrets permission change: GA in 3-6 months.
- Long-term goal: a single policy-first governance surface with approval and attestation gates.

## 3. Endpoint monitoring and control for CI/CD

- Problem: hosted runners allow unrestricted outbound network access. Visibility is limited and investigation is reactive.
- Actions Data Stream: near real-time execution telemetry, delivered in batches (at-least-once) to Amazon S3 or Azure Event Hub / Data Explorer, with a common schema. Covers workflow and job details, dependency resolution, action use; network activity and policy outcomes come later. Milestones: preview 3-6 months; GA 6-9 months.
- Native egress firewall for GitHub-hosted runners: runs outside the runner VM at Layer 7, so it stays immutable even if an attacker gets root in the runner. Policy covers allowed domains and IP ranges, permitted HTTP methods, and TLS and protocol requirements.
  - Monitor mode: every outbound request is audited and tied to the run, job, step, and command.
  - Enforce mode: blocks traffic not explicitly allowed.
  - Milestone: public preview in 6-9 months.
- Future goal: treat runners as protected endpoints (process visibility, file system monitoring, near real-time enforcement).

## Outcome the post states

Workflows become deterministic and reviewable; secrets are scoped; policy governs execution; runners become observable and controllable. A community discussion link is given (discussion 190621).
