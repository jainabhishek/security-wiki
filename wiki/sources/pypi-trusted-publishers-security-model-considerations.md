---
title: "Trusted Publishers: security model and considerations"
type: source
created: 2026-12-16
updated: 2026-12-22
author: PyPI maintainers (Python Software Foundation)
date: living (read 2026-12-16)
source_url: https://docs.pypi.org/trusted-publishers/security-model/
source_path: raw/pypi-trusted-publishers-security-model-considerations.md
source_id: S073
publisher: PyPI Docs
evidence: docs
edition: living page as read on 2026-12-16 (GitHub, Google Cloud, ActiveState, GitLab)
models: []
as_of:
status:
superseded_by: []
tags: [pypi, trusted-publishing, oidc, github-actions, gitlab, account-resurrection]
---

# Trusted Publishers: security model and considerations

> PyPI's own description of what Trusted Publishing protects against, what it leaves open, and how to narrow each provider's setup.

## Summary

Trusted Publishing swaps long-lived PyPI API tokens for API tokens that expire within 15 minutes of the OIDC flow. PyPI says it does not prove that code is safe, does not cover changes before or after the build (attestations do), and makes the CI workflow equal to a credential: a weak workflow is a stolen token. The page then covers four providers (GitHub Actions, Google Cloud, ActiveState, GitLab CI/CD) with their own risks. Shared risks: trusting the wrong repository, trusting too many workflows, contributors who can change triggers, and publishers that stay after a maintainer leaves. Provider notes include the GitHub rename caveat, the GitLab top-level-pipeline claim, and namespace account resurrection. The page is product documentation, so the label is `docs`.

## Key points

- API tokens from Trusted Publishing expire at most 15 minutes after the OIDC flow.
- OIDC tokens are sensitive too. An intercepted one mints API tokens until it expires.
- GitHub: claims bind to the workflow file; renaming a file can make a new file match an old publisher. Fork PRs cannot get OIDC tokens.
- Name a minimal `release.yml`, set `permissions` per job, use a dedicated environment with required reviewers, add tag protection for `v*`.
- Use a two-step publish job: fetch artifacts from a separate build job, then run `pypa/gh-action-pypi-publish@release/v1`. That ref can move, so pin the action to a commit SHA in your own workflow (this wiki's advice, from [[github-secure-use-reference]]).
- Trusted Publishers belong to projects, not to users. Review them when a maintainer leaves.
- GitLab: only the top-level pipeline is in the claims, so any job in it can request a valid token. PyPI records the namespace ID at first use to block account resurrection.
- Google Cloud: do not use default service accounts.
- ActiveState: the project must be private; the triggering user must match the publisher.

## Practical takeaways

1. Replace PyPI API tokens with Trusted Publishers for every package you publish.
2. Create one workflow, `release.yml`, that only publishes. Set `permissions` at job level.
3. Add a `publish` environment with required reviewers from the maintainer team.
4. Add tag protection for `v*` (GitHub) or protected tags (GitLab).
5. Split build and publish into separate jobs. The publish job gets only the artifacts.
6. Add "review Trusted Publishers" to your maintainer offboarding checklist.
7. Do not rename the publishing workflow without updating the publisher on PyPI.
8. Add build attestations, because Trusted Publishing alone does not show that the package matches its source.

## Entities

[[github]] · [[google]] · [[openssf]] · [[sigstore]]

## Concepts

[[package-registry-security]] · [[signing-and-provenance]] · [[ci-cd-security]] · [[secrets-management]] · [[repository-access-control]] · [[software-supply-chain-security]]

## Notable claims & data

- 15 minutes maximum token life after the OIDC flow (as stated by PyPI).
- PyPI blocks "the main exceptions" to the rule that third-party events cannot get OIDC tokens; details are on a separate troubleshooting page that this capture does not cover.

## Connections

- Gives the design behind the advice in [[pypi-incident-report-litellm-telnyx-supply-chain-attacks]].
- npm's equivalent: [[npm-trusted-publishing-npm-packages]].
- Roadmap for npm after the Shai-Hulud campaigns: [[github-strengthening-supply-chain-security-preparing-next-malware]].
- Workflow hardening: [[github-secure-use-reference]].
