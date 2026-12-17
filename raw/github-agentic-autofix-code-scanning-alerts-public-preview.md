# Agentic autofix for code scanning alerts in public preview — GitHub Changelog (raw capture)

> Source: https://github.blog/changelog/2026-07-10-agentic-autofix-for-code-scanning-alerts-in-public-preview/
> Publisher: GitHub Changelog · Date: 2026-07-10 (editor's note 2026-07-16 clarifies scope)
> Captured: 2026-12-16 via `python3 -I tools/fetch_text.py` (final URL: blog.github.com/changelog/..., a redirect of the same page). Condensed.

## What it is

- Agentic autofix is in public preview for all code scanning alerts, from CodeQL and from third-party scanners (editor's note of 2026-07-16). It works across the codebase "the way a developer would".
- Requirements: an active GitHub Code Security or GitHub Advanced Security license, plus a Copilot license with Copilot cloud agent enabled.

## How it works

- When a user assigns a code scanning alert to Copilot, Copilot: explores relevant files; generates a proposed fix; validates the fix by rerunning CodeQL; iterates if needed; opens a draft pull request for review.
- Fix generation typically takes 2 to 4 minutes. The PR holds a summary of the fix, why it closes the alert, and the validation steps. The user can ask for changes by commenting on the PR or in the Agents tab.

## How to start it

- It replaces the free "Generate Fix" option on single alerts with an "Assign to Copilot" button. It uses the Copilot cloud agent, so it draws down AI Credits.
- Triggers: from any alert; from the repository's alert list, selecting one or more alerts for a single PR; inside a security campaign; or by the REST API "Update a Code Scanning Alert" (API version 2026-03-10) by setting `assignees` to `["copilot-swe-agent[bot]"]`.

## Access and policy

- An organization or repository admin can turn Copilot Autofix off in Settings. An enterprise admin can disable it by policy. A policy disable turns off both classic and agentic autofix.

## Billing

- During the preview it draws down the organization's AI Credits, only when a fix runs on an alert assigned to Copilot. Usage is not itemized apart from other Copilot activity. It also uses GitHub Actions minutes.
- The related-post list on the page (December 2026) shows later changes, such as assigning alerts to agentic autofix by REST API (Dec 16) and weekly scheduled AI scans for repositories (Dec 16). These were not read.
