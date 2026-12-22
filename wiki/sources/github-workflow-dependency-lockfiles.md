---
title: Workflow dependency lockfiles
type: source
created: 2026-12-16
updated: 2026-12-16
author: GitHub Docs
date: 2026-10-28
source_url: https://docs.github.com/en/actions/concepts/security/workflow-dependency-lockfiles
source_path: raw/github-workflow-dependency-lockfiles.md
source_id: S052
publisher: GitHub Docs
evidence: docs
edition: Lockfile format version v0.0.3 as shown in the page example; general availability date 2026-10-28 is from the manifest, not from the page
status:
tags: [github-actions, lockfile, pinning, supply-chain, dependabot]
---

# Workflow dependency lockfiles

> GitHub's documentation for `.github/workflows/actions.lock`, a file that pins every GitHub Action in your workflows, including transitive ones, to an exact commit.

## Summary

A workflow that uses `uses: owner/action@v3` runs whatever commit the tag points to at that moment. If a maintainer account is compromised and the tag moves, your workflow runs the attacker's code. A lockfile records the exact commit for each action and for each action that those actions use. GitHub Actions runs only the locked commit. It also checks the numeric owner and repository IDs, to detect a repository that was deleted and recreated under the same name. GitHub says repositories that adopt a lockfile no longer need SHA pinning in workflow files. The lockfile does not cover reusable workflow calls, inputs, secrets, or the runner image.

## Key points

- File: `.github/workflows/actions.lock`. Generate it with `gh actions-lock`. Do not edit it by hand.
- Each dependency stores `ref`, `commit`, `owner_id`, and `repo_id`.
- Covers transitive action dependencies. SHA pinning in a workflow file does not.
- The locked commit must be reachable from the recorded branch or tag in the action's own repository. A commit only in a fork is rejected at run time.
- Does not pin reusable workflow calls (`jobs.<job_id>.uses`). Pin those by full commit SHA.
- Does not control inputs, secrets, or the runner image.
- You can onboard workflows one at a time or all at once. After onboarding, every action dependency must be in the lockfile.
- An onboarded workflow satisfies the policy "Require actions to be pinned to a full-length commit SHA".
- Dependabot can read the file for version updates.
- General availability on 2026-10-28 comes from the manifest (a changelog search). The docs page shows no date.

## Practical takeaways

- Install the `gh actions-lock` extension and run it in each repository. Commit `actions.lock` and review changes to it in pull requests.
- Pin reusable workflows to a full commit SHA, because the lockfile does not cover them.
- Keep Dependabot version updates on for GitHub Actions, so the lockfile updates arrive as pull requests.
- Set the organization policy "Require actions to be pinned to a full-length commit SHA" so unpinned workflows fail.
- Do not rely on the lockfile alone. Also restrict `GITHUB_TOKEN` permissions and review secrets use in workflows.

## Entities

[[github]], [[dependabot]]

## Concepts

[[ci-cd-security]], [[software-supply-chain-security]], [[dependency-management]], [[signing-and-provenance]]

## Notable claims & data

- The page example shows lockfile `version: 'v0.0.3'`. The format may change, so check the page before you script around it.
- The page does not say how a lockfile handles a repository whose owner renames it, except that IDs are checked.

## Connections

- [[github-disrupting-supply-chain-attacks-npm-github-actions]] describes attacks that moved tags and abused workflows, which this feature mitigates.
- [[openssf-concise-guide-developing-more-secure-software]] advises pinning and cooldowns for dependencies in general.
