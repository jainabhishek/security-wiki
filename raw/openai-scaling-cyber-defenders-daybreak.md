# Scaling cyber defenders with Daybreak — OpenAI Developers (raw capture)

> Source: https://developers.openai.com/blog/scaling-cyber-defenders-with-daybreak
> Publisher: OpenAI Developers (developer blog) · Date: 2026-08-21
> Captured: 2026-12-16 via `python3 -I tools/fetch_text.py` (condensed; the page's site navigation text is dropped).

Author: Mike Aiello (OpenAI). Subtitle: use ChatGPT, Codex Security, and open-source tools to investigate threats, validate vulnerabilities, and move from findings to reviewed, verified fixes.

## Context

- Daybreak is OpenAI's program that brings models, security tools, responsible access, and the security ecosystem to approved defenders.
- OpenAI reports (earlier post) that Codex Security Cloud had analyzed more than 30 million commits across more than 30,000 codebases.
- The author says to adapt the workflows to the organization's risk and data-handling rules.

## Workflows

1. Start in ChatGPT: investigate a log excerpt, summarize an advisory and map impact, rebuild an incident timeline or draft a detection rule, prepare a threat model, turn a finding into guidance. Check evidence and follow data-handling policy.
2. Review a pull request: comment `@codex security review` on a GitHub pull request (workspace access and a connected repository required). Automatic review can run when a PR opens, after each push, or when a Codex code review runs. A repository threat model gives context. The Security Report lists severity, evidence, attack paths, validation details, and remediation. Findings posted to GitHub inherit the PR's visibility, so check the reporting threshold. Available to ChatGPT Enterprise, Business, Edu, and Pro.
3. Investigate a repository: the Codex Security plugin can assess a repository, component, branch, commit, or local changes. Start with a standard scan. Use a deep scan for critical systems or a scoped directory. The Security workbench (Codex desktop) shows scans, findings, repositories, live phases, reviewed files, workers, elapsed time, and token use. Deep scans can resume. Before accepting a finding, check source evidence, severity, confidence, attack paths, and coverage.
4. Continuous review: install Daybreak Defense Factory (Preview, research preview) from the plugin marketplace, connect a GitHub repository, and choose Repository (one scan) or Commit changes (ongoing monitoring), with a Codex cloud environment. Likely issues are validated in an isolated environment where practical. A scan of a large repository may take several hours. Monitoring settings hold the history window and threat model.
5. Triage an existing backlog: Codex Security accepts SARIF reports, GitHub code-scanning and Dependabot findings, security advisories, Jira or Linear tickets, and other reports. For each claim it traces inputs and code paths, checks existing controls, and says whether evidence supports action, shows the issue does not apply, or needs more review. The author keeps established scanners in place: Codex Security complements deterministic scanning.
6. From finding to verified fix: ask Codex Security to reproduce the issue, make a focused patch, and give evidence. Where feasible it adds a regression test that fails before the fix and passes after. If a reliable test cannot be made safely, it records what stays unverified. An engineer decides whether to apply the change. Export of findings to issue systems needs explicit approval.
7. CLI, SDK, CI: the open-source `@openai/codex-security` package (CLI and TypeScript SDK) is public; running scans needs Codex Security access. First run: `npx @openai/codex-security login` then `npx @openai/codex-security scan .`. Local scans use the user's OS permissions and do not pause for approval, so remove unrelated credentials from the environment and keep results private (reports can hold source excerpts and vulnerability details). GitHub Actions and GitLab CI/CD checks can review PRs or merge requests, export SARIF, keep evidence, and fail a check at a chosen severity. The SDK offers scanning, progress, cancellation, and cost controls.
8. Bulk scanning: `npx @openai/codex-security bulk-scan repositories.csv --output-dir /path/outside/repositories/security-portfolio --workers 4 --max-attempts 3`. Inputs: repositories discovered from an authorized GitHub account or organization, or a CSV with repository URLs or local paths, pinned revisions, optional scopes, and a scan mode (standard or deep) per target. Progress is saved per repository and can resume. Estimated cost limits are estimates, not hard caps. For a large monorepo, scope the first scan to an owned service or package, then use deep scans on sensitive parts.

## Access

- Most defensive work can start with general-purpose models and Codex Security. Daybreak Blue (approved defenders): vulnerability triage, malware analysis, detection engineering, investigations, patch validation. Daybreak Red: advanced vulnerability research, controlled exploit validation, red teaming; separate approval and safeguards.
- Access approval does not configure the environment. Define systems and actions in scope, use least privilege and isolated execution, and keep human review for consequential decisions.
