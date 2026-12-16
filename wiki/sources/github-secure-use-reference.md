---
title: "Secure use reference (GitHub Actions)"
type: source
created: 2026-12-16
updated: 2026-12-16
author: GitHub Docs
date: living (read 2026-12-16)
source_url: https://docs.github.com/en/actions/reference/security/secure-use
source_path: raw/github-secure-use-reference.md
source_id: S070
publisher: GitHub Docs
evidence: docs
edition: living page as read on 2026-12-16 (mentions workflow dependency lockfiles)
models: []
as_of:
status:
superseded_by: []
tags: [github-actions, ci-cd, secrets, script-injection, runners, pinning]
---

# Secure use reference (GitHub Actions)

> GitHub's own checklist for writing safe workflows and using Actions features: secrets, script injection, third-party actions, runners, and monitoring.

## Summary

The page states how GitHub Actions behaves and what GitHub recommends. Main areas: handling secrets (least privilege, masking, register derived secrets, rotate), script injection (action input or intermediate environment variable), untrusted checkout with `pull_request_target` and `workflow_run`, third-party actions (lockfile first, then full-SHA pin), self-hosted runner risks, and monitoring (dependency graph, Dependabot, audit log). On 2026-12-16 the page says a workflow dependency lockfile is the strongest protection and "supersedes SHA pinning" for repositories that adopt it. That feature was a roadmap item in March 2026 (see [[github-what-s-coming-github-actions-2026-security]]). The page is product documentation, so the label is `docs`.

## Key points

- Anyone with write access to a repository can read all its secrets.
- Set the default `GITHUB_TOKEN` to read-only for contents and raise it per job.
- Redaction in logs is not guaranteed. Never store a JSON or YAML blob as one secret. Register derived values (JWTs, Base64 forms).
- Fix for script injection: pass context values as an action input, or through an intermediate `env:` variable.
- Do not check out untrusted code in `pull_request_target` or `workflow_run` workflows.
- Pin to a full-length commit SHA from the real repository, not a fork; tags can move.
- Self-hosted runners can be persistently compromised. Avoid them on public repositories. Use JIT runners (`./run.sh --jitconfig`) for one job each.
- Dependabot alerts cover only actions that use semantic versions, not SHA-pinned actions.
- Use `CODEOWNERS` on `.github/workflows` and required reviewers on environments.

## Practical takeaways

1. Set the organization default for `GITHUB_TOKEN` to read-only. Add `permissions:` per job.
2. Add `.github/workflows/` to `CODEOWNERS` with the security team as owner.
3. Pin third-party actions to full commit SHAs, or adopt a workflow dependency lockfile once available to you. Keep a `# vX.Y.Z` comment so Dependabot can update the pin.
4. Turn on Dependabot version updates for the `github-actions` ecosystem, and dependency review on pull requests.
5. Turn on CodeQL default setup including GitHub Actions scanning, and add the OpenSSF Scorecard action.
6. Use OIDC to your cloud provider instead of stored cloud keys.
7. Do not use self-hosted runners for public repositories. For private ones, use JIT runners and separate runner groups.
8. Use environment required reviewers for production secrets.
9. Block Actions from creating or approving pull requests unless a human reviews the result.

## Entities

[[github]] · [[dependabot]] · [[codeql]] · [[openssf-scorecard]] · [[aws]]

## Concepts

[[ci-cd-security]] · [[secrets-management]] · [[repository-access-control]] · [[dependency-management]] · [[sbom]] · [[static-analysis]] · [[software-supply-chain-security]]

## Notable claims & data

- GitHub-hosted runner images ship SBOMs in `actions/runner-images` release assets (`sbom.IMAGE-NAME.json.zip`).
- OIDC custom claims are not available in AWS (as the page states).
- The lockfile statement is new compared with the March 2026 roadmap. A lockfile moved from "coming" to recommended-best.

## Connections

- Confirms and extends [[github-keeping-github-actions-workflows-secure-part-1]] and [[github-keeping-github-actions-workflows-secure-part-2]] with current product settings.
- The lockfile is the delivery of a feature promised in [[github-what-s-coming-github-actions-2026-security]].
- Aligns with [[owasp-ci-cd-security-cheat-sheet]].
- The tag-mutability risk is shown by [[github-trivy-ecosystem-supply-chain-temporarily-compromised]].
