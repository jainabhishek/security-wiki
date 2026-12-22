# Daybreak Defense Factory — OpenAI (raw capture)

> Source: https://openai.com/daybreak/defense-factory/
> Pages read: https://openai.com/daybreak/defense-factory/ (product page); https://learn.chatgpt.com/docs/security/setup (setup docs); https://learn.chatgpt.com/docs/security/findings-and-fixes (review docs)
> Publisher: OpenAI · Date: undated (live product page and docs)
> Captured: 2026-12-16 via `python3 -I tools/fetch_text.py` (three pages, condensed).

## Product page

- Tagline: turn your security backlog into fixes. AI agents investigate vulnerabilities and prepare patches for review.
- Four claims: (1) agents trace vulnerabilities through your code and develop patches; engineers review and test patches before merge; (2) findings from existing security tools and from Daybreak Red Team flow into the Defense Factory, where agents investigate each and draft a fix; (3) engineers work with Codex on a fix: add context, inspect evidence, tune the patch, test while agents keep working; (4) finding and fixing run continuously: scan new commits or run scheduled checks.
- Contact sales; docs at learn.chatgpt.com/docs/security/setup.

## Setup docs: "Set up Daybreak Defense Factory"

- Sidebar areas: Overview, Fixes, Findings, Repositories, Scans, Red Team, Settings. Welcome screen offers: set up PR reviews (catch risky changes before merge), run an agentic scan (find vulnerabilities with OpenAI's Cyber models), connect your tools (import findings from Snyk, Endor Labs, or Wiz).
- Connect: install and enable "Daybreak Defense Factory (Preview)" from Plugins in a ChatGPT workspace with access; open Daybreak; select Run an agentic scan; connect GitHub with an account that can reach the repository.
- Cloud scans run in Codex cloud. Each person who starts a scan needs a personal GitHub connection. Workspace connections are not supported. If a repository is missing, check the GitHub app's "Configure access".
- First scan: pick a repository; scope is Full repository (default branch) or Specific folder or files (one path per line, relative to the repository root, for example `src/`); Start Scan.
- Scan methods: Repository scan (once, includes bugs spanning several commits); Continuous monitoring (new commits on the default branch; choose how far back to start); Scheduled scan (repeat on a schedule).
- Change or pause monitoring under Repositories, Continuous scanning settings. The owner, people with edit access, and administrators can change it for the team. You can edit the repository's threat model to update context for later scans. You can turn on pull request reviews. Workspace notifications can send scan events to a service you control.
- Local scans (desktop app): Codebase (scan the checkout, optionally one folder) or Changes (uncommitted work). Deep scan runs multiple passes and spends more time and tokens. A local scan can send relevant code and prompts to the configured model provider. Local scans with Daybreak Blue need trusted access ("Apply for Daybreak").
- If a scan failed or stopped early, check what it covered before you read the results.

## Review docs: "Review findings and fixes in Daybreak"

- The findings page groups findings by severity and status, and shows owner, scanner, and detection date. Example statuses: New, Triaged, In Progress, Fixed, Won't fix, Duplicate, False positive.
- A finding detail page has Summary, Root cause, Impact and attack path, reported severity, and status. Example: SEC-1034, "Missing authorization - Asset export", severity Critical.
- Import: from Settings, Integrations or by uploading a report. Check the destination first: confirming a shared destination authorizes assessment and publication of eligible Reportable results. Private results stay in "My recent imports". On a shared finding, Observations lists the evidence from each scanner (for example Daybreak and Wiz, with file and line).
- Fix flow: select Fix on a finding (or several); Daybreak prepares patches in the background; open Fixes; read the summary, the diff, and the Patch checker result (what Daybreak verified). Look for a test that rejects a request from another project and one that still allows an authorized export. Use "Fix with Codex" to ask for changes. Create PR opens a draft pull request on GitHub.
- After merge, verify that the original attack path fails on the merged revision before you mark the finding Fixed.
