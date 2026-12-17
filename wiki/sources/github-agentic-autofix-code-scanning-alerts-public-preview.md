---
title: "Agentic autofix for code scanning alerts in public preview"
type: source
created: 2026-12-16
updated: 2026-12-16
author: GitHub
date: 2026-07-10
source_url: https://github.blog/changelog/2026-07-10-agentic-autofix-for-code-scanning-alerts-in-public-preview/
source_path: raw/github-agentic-autofix-code-scanning-alerts-public-preview.md
source_id: S247
publisher: GitHub Changelog
evidence: docs
edition: Public preview, 2026-07-10 (clarified 2026-07-16)
tags: [github, code-scanning, codeql, autofix, ai-patching, copilot, public-preview]
---

# Agentic autofix for code scanning alerts in public preview

> GitHub's changelog entry for an agent that fixes code scanning alerts, checks the fix by rerunning CodeQL, and opens a draft pull request.

## Summary

Agentic autofix lets a user assign a code scanning alert to the Copilot cloud agent. The agent reads related files, proposes a fix, reruns the original analysis (CodeQL) to confirm that the alert closes, and opens a draft pull request. GitHub states that fix generation typically takes 2 to 4 minutes. It works for alerts from CodeQL and from third-party scanners. It needs a GitHub Code Security or GitHub Advanced Security license and a Copilot license with the cloud agent enabled. It uses AI Credits and GitHub Actions minutes.

## Key points

- Steps: explore files, propose a fix, rerun CodeQL, iterate, open a draft PR.
- The PR carries a summary, the reason the fix closes the alert, and the validation steps.
- Triggers: the alert page, the alert list (several alerts in one PR), a security campaign, or the REST API with `assignees` set to `["copilot-swe-agent[bot]"]` (API version 2026-03-10).
- Replaces the free "Generate Fix" button with an "Assign to Copilot" button.
- Admins can turn it off in Settings. An enterprise policy disables both classic and agentic autofix.
- Billing in the preview: AI Credits plus GitHub Actions minutes, not itemized apart from other Copilot use.

## Practical takeaways

- If you already pay for GitHub Code Security or Advanced Security and Copilot, enable agentic autofix on one repository first and review each draft PR as you review a human PR.
- Keep branch protection and required reviews on. The agent opens a draft PR; a human still approves and merges.
- Decide who may assign alerts to Copilot. The REST API lets automation assign alerts, so restrict tokens that can update code scanning alerts.
- Watch AI Credit and Actions minute use during the preview, because usage is not itemized.
- If policy forbids AI changes, an enterprise admin can disable it. This turns off the classic Autofix too.
- Check each fix for more than the original alert: the validation is a CodeQL rerun, which covers the alert and not other behavior (see [[arxiv-patchbench-evaluating-ai-agents-vulnerability-patching]]).

## Entities

[[github]], [[codeql]]

## Concepts

[[ai-patching]], [[static-analysis]], [[ci-cd-security]], [[repository-access-control]], [[vulnerability-management]], [[secure-code-review]]

## Notable claims & data

- "2 to 4 minutes" for fix generation is GitHub's statement of typical time, with no sample size or method.
- GitHub gives no fix success rate in this entry.
- Validation is limited to rerunning the original analysis. GitHub does not say the agent runs the project tests.
- The entry covers a public preview, so behavior and billing can change. Date of check: 2026-12-16 (page lists later related changes through December 16).

## Connections

- Compare [[openai-scaling-cyber-defenders-daybreak]], which describes OpenAI's fix workflow with a regression test that fails before and passes after.
- Compare [[arxiv-patchbench-evaluating-ai-agents-vulnerability-patching]] on why a rerun of the original check is a weak signal.
- Related Google agent for fixes: CodeMender, named in [[google-agentic-hacks-real-proofs-inside-google-s]].
