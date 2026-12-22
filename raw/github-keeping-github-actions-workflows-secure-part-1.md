# Keeping your GitHub Actions and workflows secure Part 1: Preventing pwn requests — GitHub Security Lab (raw capture)

> Source: https://securitylab.github.com/resources/github-actions-preventing-pwn-requests/
> Publisher: GitHub Security Lab · Date: 2021-08-03 (the page notes its example was updated 2026-06-17)
> Captured: 2026-12-16 via `tools/fetch_text.py` (full page read; condensed paraphrase).

Author: Jaroslav Lobacevski. Part 1 of 4. The page notes that CodeQL for GitHub Actions (public preview, changelog 2024-12-17) can find the patterns in this post.

## Preventing pwn requests

- The danger: using the `pull_request_target` trigger with an explicit checkout of the untrusted PR code. TL;DR: this combination can lead to repository compromise.
- Any automatic processing of PRs from external forks is risky, because a PR supplies code to build and test logic. Attackers can change build scripts (`make`, `powershell`, `package.json`), add a test, or add a new npm package whose `preinstall` or `postinstall` script runs at `npm install`.
- Do not check out and build untrusted PRs on a local machine without reading the code.

### Trigger differences

- `pull_request`: by default no write permission and no secrets for fork PRs.
- `pull_request_target`: runs in the context of the target repository, with write permission and access to its secrets. A same-repository `pull_request` also gets these, but not an external fork. The standard checkout gets the target repository, not the PR code. GitHub introduced it so workflows can label or comment on PRs. The intent is PRs that need no building or running of PR content. The post compares it to relaxing the Same Origin Policy with CORS.
- `workflow_run`: made for cases that must build untrusted code and also need write access. Build the PR in an unprivileged `pull_request` workflow, save results (coverage, test results) as artifacts, and exit. A second workflow, triggered by `workflow_run`, has write access and secrets, downloads the artifacts, and updates the PR.

### Safe example (updated 2026-06-17)

- `ReceivePR.yml`: `on: pull_request`, `permissions: contents: read`, checks out with a pinned `actions/checkout` SHA (v6.0.3), runs the build, saves the PR number into `./pr/NR`, uploads artifact `pr` with `actions/upload-artifact` pinned to a SHA (v7.0.1).
- `CommentPR.yml`: `on: workflow_run` for "Receive PR" with `types: completed`, `permissions: actions: read, pull-requests: write`, condition `github.event.workflow_run.event == 'pull_request' && github.event.workflow_run.conclusion == 'success'`. It downloads the artifact with `actions/download-artifact` (pinned, v8.0.1) to `${{ runner.temp }}/pr` (not the workspace, which may hold executable scripts), then uses `actions/github-script` (pinned, v9.0.0) to read the number, check it is an integer, and comment.
- Notes: the `workflow_run` context has no PR number, so it comes from the artifact. The number is attacker-controlled, which is acceptable when the privileged workflow only comments. An alternative is `github.rest.pulls.list` filtered by `github.event.workflow_run.head_sha`. Artifacts from untrusted PRs stay untrusted. Running binaries built from them in the privileged workflow is a vulnerability.

### The insecure pattern

- `on: pull_request_target` plus `actions/checkout` with `ref: ${{ github.event.pull_request.head.sha }}` plus `npm install`/`npm build` plus a step that uses `${{ secrets.supersecret }}`. PR-controlled scripts and packages run in a privileged context.
- Not always vulnerable: if PR content is only passive data (reformat and commit code; checkout base and head and diff; run grep). Danger starts when something executes PR-controlled content.

### Remediation options

1. Avoid `pull_request_target` if the workflow needs no write permission and no secrets. Use `pull_request`.
2. Assign privileges only where needed, with `pull_request` plus `workflow_run`.
3. Temporary only: run `pull_request_target` on `types: [labeled]` with `if: contains(github.event.pull_request.labels.*.name, 'safe to test')`. A race remains: an attacker can push new commits after the label is added and before the run starts.

### Gotchas

- PRs opened before a fix use the workflow version from when they were opened. Close or rebase pending PRs that could take untrusted commits.
- A `pull_request_target` workflow that builds a PR but references no secrets is still vulnerable: the read/write repository token is in memory. `actions/checkout` has `persist-credentials` default `true`, which leaves the token on disk for later steps.
- Broken but safe pattern: `on: [push, pull_request_target]` with a default checkout builds the target repository's latest code, not the PR.

## Conclusion

Know the privilege levels of `pull_request`, `pull_request_target`, and `workflow_run`. Use `pull_request_target` only when you need the target repository's privileged context, and never together with explicit handling of untrusted PR contents.
