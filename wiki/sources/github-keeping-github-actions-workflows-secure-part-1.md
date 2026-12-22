---
title: "Keeping your GitHub Actions and workflows secure Part 1: Preventing pwn requests"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Jaroslav Lobacevski
date: 2021-08-03
source_url: https://securitylab.github.com/resources/github-actions-preventing-pwn-requests/
source_path: raw/github-keeping-github-actions-workflows-secure-part-1.md
source_id: S067
publisher: GitHub Security Lab
evidence: vendor-measured
edition: GitHub Actions behavior per 2021 post; example updated 2026-06-17
models: []
as_of:
status:
superseded_by: []
tags: [github-actions, pull_request_target, pwn-request, workflow_run, ci-cd]
---

# Keeping your GitHub Actions and workflows secure Part 1: Preventing pwn requests

> GitHub Security Lab explains why `pull_request_target` plus a checkout of the PR code lets an outside contributor take a repository's secrets and write access, and how to build the same workflow safely.

## Summary

The post compares three triggers. `pull_request` gives fork PRs no secrets and no write access. `pull_request_target` runs in the target repository's context with secrets and write access. `workflow_run` lets a second, privileged workflow act on results from an unprivileged one. The "pwn request" is `pull_request_target` combined with an explicit checkout and build of the PR head, which runs attacker code with privileges. The post gives a two-workflow design (build in `pull_request`, act in `workflow_run`), a label gate as a weak temporary fix, and several gotchas. The author's own examples show the method, so the label is `vendor-measured`. The page shows a 2026-06-17 update to the example that pins actions to commit SHAs.

## Key points

- Never combine `pull_request_target` with `actions/checkout` of `github.event.pull_request.head.sha` and a build step.
- The safe split: unprivileged `pull_request` workflow stores results as artifacts; privileged `workflow_run` workflow reads them.
- Artifacts from an untrusted PR stay untrusted. Never run binaries from them in the privileged workflow.
- A "safe to test" label gate has a race: the attacker can push after labeling.
- A fix does not protect PRs already open, since they use the workflow version from when they were opened.
- Even with no secrets in the workflow, a `pull_request_target` job keeps a read/write token in memory. `actions/checkout` has `persist-credentials: true` by default, so the token is also on disk.

## Practical takeaways

1. List every workflow that uses `pull_request_target` or `workflow_run`. For each, answer: does it run PR code?
2. Replace `pull_request_target` with `pull_request` wherever the job needs neither secrets nor write access.
3. Use the two-workflow pattern when you need to comment on PRs after a build.
4. In the privileged workflow, validate artifact content (for example, check that a PR number is an integer) before use.
5. After you fix a workflow, close or rebase open PRs from outside contributors.
6. Pin every action to a full commit SHA, as the updated example does.
7. Set `persist-credentials: false` on `actions/checkout`.

## Entities

[[github]] · [[codeql]]

## Concepts

[[ci-cd-security]] · [[secrets-management]] · [[repository-access-control]] · [[software-supply-chain-security]] · [[secure-coding]]

## Notable claims & data

- The page states the example was updated 2026-06-17 to use SHA-pinned actions: `actions/checkout` v6.0.3, `actions/upload-artifact` v7.0.1, `actions/download-artifact` v8.0.1, `actions/github-script` v9.0.0.
- The roadmap in [[github-what-s-coming-github-actions-2026-security]] proposes a policy to ban `pull_request_target`.

## Connections

- Part 2: [[github-keeping-github-actions-workflows-secure-part-2]].
- PyPI advises avoiding `pull_request_target`: [[pypi-incident-report-litellm-telnyx-supply-chain-attacks]].
- Current reference: [[github-secure-use-reference]].
