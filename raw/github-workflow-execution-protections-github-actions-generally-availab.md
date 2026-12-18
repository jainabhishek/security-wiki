# Workflow execution protections in GitHub Actions generally available — GitHub Changelog (raw capture)

> Source: https://github.blog/changelog/2026-09-17-workflow-execution-protections-in-github-actions-generally-available/
> Publisher: GitHub Changelog · Date: 2026-09-17 (editor's note dated 2026-10-21)
> Captured: 2026-12-16 via `python3 -I tools/fetch_text.py` (HTTP 200, full text read; condensed paraphrase).

Release post. Workflow execution protections, earlier in public preview, are generally available for GitHub Enterprise, organizations, and repositories.

## What the feature does

- You define an allowlist that controls who can trigger an Actions workflow and which events can start it. Actor rules cover who; event rules cover what. Actions evaluates both before a run.
- Evaluate mode (from the preview) runs rules in shadow mode so you see which runs would be blocked before you enforce.

## New in general availability

- Workflow file targeting: scope rules to specific workflow files. Example: restrict `deploy.yml` to a designated team and leave CI workflows open to all contributors.
- Insights: see how Actions evaluates and enforces rules across enterprise, organization, and repositories, to audit impact before and after enforcement.
- REST API: create, read, update, and delete rules (including workflow path conditions) at enterprise, organization, and repository level, for policy as code.

## New secure default for `pull_request_target`

- GitHub says `pull_request_target` flaws such as "Pwn Requests" are among the most commonly exploited Actions problems. The trigger runs in the base repository context with access to secrets, so untrusted fork code could poison the pipeline and exfiltrate secrets.
- For public repositories with no applicable event policy, GitHub adds a default rule that disables `pull_request_target`. It does not apply to private or internal repositories.
- The default started in evaluate mode. On 2026-12-02 GitHub enforces it for affected repositories that used the default policy before general availability. The original post set an earlier date; an editor's note of 2026-10-21 moved it to December 2, 2026. Related changelog posts list "pull_request_target enforcement begins December 2" as retired (done) by 2026-12-02.
- To prepare: read Insights results to find runs that will fail. Then either keep the block or explicitly allow `pull_request_target` in an Actions event policy; you can allowlist specific workflows with file targeting.
- Docs named: About Actions policies, Control workflow execution, Actions policies REST API.
