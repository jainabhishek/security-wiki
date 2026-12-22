# Codex Security (docs overview: setup, findings and fixes, security review, threat model) — OpenAI Developers (raw capture)

> Source: https://developers.openai.com/codex/security
> Publisher: OpenAI Developers · Date: undated (live docs, captured 2026-12-16)
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200). I read the overview page and the four linked pages named in the manifest title: `/codex/security/setup`, `/codex/security/findings-and-fixes`, `/codex/security/security-review`, `/codex/security/threat-model`. I did not read the plugin, CLI, SDK, or administration pages. Condensed paraphrase.

## Overview page

- Codex Security scans code for vulnerabilities and reports findings with supporting evidence. It runs in Daybreak Defense Factory, in Codex, from a terminal, or through an SDK.
- The Daybreak Overview shows proposed fixes and tracks open and fixed findings by repository, with severity counts (critical, high, medium) and statuses (new, triaged, in progress, fixed).
- Four entry points: Daybreak Defense Factory (scan a GitHub repository, review findings from other tools, propose fixes); the Codex Security plugin (scan a local repository in Codex); the Codex Security CLI (repeatable terminal scans and CI checks); the Codex Security SDK (scans inside an application or tool).
- Task guides: run a security scan (focus on a service, add security context); run a deep scan (repeated reviews); review code changes (pull request, commit, or local diff); triage a backlog (findings from another scanner or issue tracker); fix and verify findings; export and track findings. The CLI has guides for bulk scans and for CI, plus a reference.
- Scope note: Codex Security scans application code. Permissions and sandbox controls for Codex itself are in the "Agent approvals and security" page.

## Set up Daybreak Defense Factory

- Install and enable "Daybreak Defense Factory (Preview)" from Plugins in a ChatGPT workspace that has access to Daybreak. Open Daybreak, choose "Run an agentic scan", and connect GitHub.
- Cloud scans run in Codex cloud. Each person who starts a scan needs a personal GitHub connection. Workspace connections are not supported. If a repository does not show, check the GitHub app's repository access.
- First scan: pick a repository; scope is Full repository (default branch) or Specific folder or files (one path per line, relative to the repository root, for example `src/`); select Start Scan.
- Scan methods: Repository scan (one check of current code, including bugs that span commits); Continuous monitoring (new commits on the default branch, with a choice of how far back to start); Scheduled scan (repeat a repository scan). Settings are under Repositories, Continuous scanning settings; the owner, editors, and Daybreak administrators can change them for the team.
- Local scans: in the desktop app choose New scan, then Local, then Codebase or Changes. Deep scan runs multiple passes and uses more time and tokens. A local scan can send relevant code and prompts to the configured model provider. Local scans with "Daybreak Blue" need trusted access.
- Import findings from Snyk, Endor Labs, or Wiz. Workspace notifications can send scan events to a service you control.

## Review findings and fixes

- The Findings page groups by severity and status and lists owner, source scanner, and detection date. A finding page shows summary, root cause, impact and attack path, reported severity, and status.
- Statuses: New, Triaged, In Progress, Fixed, Won't fix, Duplicate, False positive.
- Imports: from Settings, Integrations, or by uploading a report. Confirming a shared destination authorizes assessment and publication of eligible "Reportable" results; private results stay in "My recent imports". On a shared finding, Observations lists evidence from each scanner (for example Daybreak and Wiz).
- Fixes: select Fix on a finding or generate fixes for several findings. Review the summary, the diff under Proposed changes, and the Patch checker result (look for a test that rejects a request from another project and one that still allows an authorized export in the sample). "Fix with Codex" asks for changes. Create PR opens a draft pull request on GitHub.
- After merge, verify that the original attack path fails on the merged revision before marking the finding Fixed.

## Security Review (pull requests)

- Available to ChatGPT Enterprise, Business, Edu, and Pro; not Plus. Reviews use Codex allowance or ChatGPT credits. It checks the diff and supporting code, uses threat-model context when configured, and posts findings that meet a threshold. Codex Code Review can also report security issues, so findings may repeat.
- Requirements: Security Review access, Codex cloud with a connected GitHub repository, GitHub push or admin permission.
- Enable in Daybreak with "Set up PR reviews", or in Codex settings (Review security vulnerabilities, Auto security review). Review policy: Follow personal preferences, All PRs, Team PRs (members of the ChatGPT workspace). Trigger: On PR open, On every push, or Whenever code review runs.
- Threat model source: the existing scan configuration's model, or a file path checked into the repository. If neither is set, Codex regenerates the threat model for every review.
- Reporting thresholds: automatic reviews report High and Critical by default; manual reviews report Medium, High, and Critical. Thresholds can change separately and have path-based overrides. Findings posted to a pull request inherit its GitHub visibility (public on public repositories); the full report stays in Codex.
- Manual request: comment `@codex security review` on the pull request. The full report (severity, attack path, evidence, validation, remediation) is on the Security Report tab of the Codex task.

## Threat model page

- A threat model is a short security summary: entry points and who supplies input, trust boundaries and authentication or authorization assumptions, sensitive data and privileged actions, areas needing attention. The example is a multi-tenant account API where each handler must check tenant access.
- Daybreak drafts it from the code. Edit it under Repositories, then Threat model. Changes apply to future scans. Revisit after changes to authentication, tenant boundaries, or exposed services. Keep deployment facts separate from scan priorities. Do not call an endpoint internal-only unless it is.
- Validation context: Manage under Validation context on the repository overview. A `SECURITY.md` in the repository is readable there. Additional context (for example, which gateway enforces tenant membership) guides validation of later findings.
