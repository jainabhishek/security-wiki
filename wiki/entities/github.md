---
title: GitHub
type: entity
subtype: org
created: 2026-12-16
updated: 2026-12-22
tags: [vendor, github-actions, secret-scanning, supply-chain, rulesets]
---

# GitHub

> The code hosting service owned by Microsoft. In this wiki it is the main source of controls for repositories, Actions workflows, secrets, and release signing.

## Overview

Most GitHub sources are product docs (`docs`). Its blog posts are `vendor-claim` or `vendor-measured`. Its settings are the concrete steps behind many checklist items in concept pages. The Secure use reference is the base document for workflow hardening ([[github-secure-use-reference]]).

## Key facts

- Set the default `GITHUB_TOKEN` to read-only and raise it per job. Anyone with write access to a repository can read all its secrets ([[github-secure-use-reference]]).
- Fix script injection by passing context values through an `env:` variable or an action input ([[github-secure-use-reference]]).
- Rulesets: 75 per repository and 75 organization-wide. "Restrict deletions" and "Block force pushes" are on by default. Dismiss stale approvals ([[github-rulesets]]).
- Push protection: the repository setting is off by default. The user setting is on by default for public repositories ([[github-push-protection]]).
- Workflow dependency lockfile: `.github/workflows/actions.lock`, made with `gh actions-lock`. It covers transitive action dependencies, which SHA pinning in a workflow file does not ([[github-workflow-dependency-lockfiles]]).
- Workflow execution protections (generally available 2026-09-17): actor rules and event rules, with an evaluate mode ([[github-workflow-execution-protections-github-actions-generally-availab]]).
- June 2026 changes: `actions/checkout` no longer checks out untrusted fork code on common triggers such as `pull_request_target` unless you opt out. Untrusted triggers get a read-only cache. npm high-impact accounts go read-only for 72 hours after an email change ([[github-disrupting-supply-chain-attacks-npm-github-actions]]).
- Artifact attestations alone give SLSA v1.0 Build Level 2. Build Level 3 needs a shared reusable workflow ([[github-artifact-attestations]]).
- Immutable releases lock the tag and assets and stop repository resurrection ([[github-immutable-releases]]).
- Trivy incident (2026-03-19): mutable tags in `trivy-action` let one force-push change what every workflow ran. SHA pins, image digests, and immutable releases were not affected ([[github-trivy-ecosystem-supply-chain-temporarily-compromised]]).
- Agentic autofix reruns CodeQL on the original alert, opens a draft pull request, and uses Copilot ([[github-agentic-autofix-code-scanning-alerts-public-preview]]).

## Relationships

- Tools: [[codeql]], [[dependabot]], [[openssf-scorecard]], [[sigstore]], [[slsa]].
- Concepts: [[ci-cd-security]], [[repository-access-control]], [[secrets-management]], [[software-supply-chain-security]], [[signing-and-provenance]], [[package-registry-security]], [[coding-agent-security]], [[dependency-management]].
- Owned by [[microsoft]]. Peers: [[google]], [[aws]].

## Appears in

86 source pages link to this entity. The main groups:

- Settings docs: [[github-secure-use-reference]], [[github-rulesets]], [[github-push-protection]], [[github-dependabot-version-updates]].
- Supply chain: [[github-workflow-dependency-lockfiles]], [[github-artifact-attestations]], [[github-immutable-releases]], [[github-strengthening-supply-chain-security-preparing-next-malware]], [[github-what-s-coming-github-actions-2026-security]].
- Agents: [[github-s-agentic-security-principles-make-ai]], [[github-security-validation-third-party-coding-agents]].
- Disclosure: [[github-guide-coordinated-vulnerability-disclosure-open-source-projects]].

## Contradictions / open questions

- Actions lockfile: the March 2026 roadmap lists it as planned ([[github-what-s-coming-github-actions-2026-security]]). The October 2026 docs describe it as shipped ([[github-workflow-dependency-lockfiles]]). Cite the docs for current behavior.
- The docs page shows no general-availability date for the lockfile. The date 2026-10-28 is unconfirmed ([[github-workflow-dependency-lockfiles]]).
- `pull_request_target` enforcement: GitHub enforces the default block from 2026-12-02 for affected repositories. An editor's note of 2026-10-21 moved the date ([[github-workflow-execution-protections-github-actions-generally-availab]]).
- Push protection: one post reports it more than doubled catches. That figure is vendor-reported ([[github-push-protection-beyond-predefined-secret-patterns]]).
