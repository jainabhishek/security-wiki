# Secure use reference (GitHub Actions) — GitHub Docs (raw capture)

> Source: https://docs.github.com/en/actions/reference/security/secure-use
> Publisher: GitHub Docs · Date: living document (no date on page; read 2026-12-16)
> Captured: 2026-12-16 via `tools/fetch_text.py` (full page read; condensed paraphrase).

## Writing workflows: use secrets for sensitive information

GitHub says automatic redaction is not guaranteed, because a secret can be transformed. Practices:
- Least privilege: any user with write access to a repository can read all its secrets. Give workflow credentials only the rights they need. Set the default `GITHUB_TOKEN` permission to read-only for repository contents, then raise it per job.
- Mask sensitive values that are not GitHub secrets with `::add-mask::VALUE`.
- Delete and rotate exposed secrets. Redaction happens on the runner and only for values it knows. If a secret reaches a log unredacted, delete the log and rotate the secret.
- Never use structured data (JSON, XML, YAML blobs) as one secret. Redaction needs an exact match, so create one secret per sensitive value.
- Register every derived secret (a JWT made from a private key, a Base64 or URL-encoded form).
- Audit how secrets are used: read the repository and the actions; check that secrets do not go to unintended hosts or logs; read logs after testing valid and invalid inputs (errors can leak through `STDOUT` and `STDERR`).
- Audit and rotate registered secrets; remove unneeded ones.
- Use required reviewers on environments to protect environment secrets. A job cannot read them until a reviewer approves.

## Script injection

- Prefer an action over an inline script. A JavaScript action that takes the context value as an argument is not injectable, for example `uses: fakeaction/checktitle@v3` with `title: ${{ github.event.pull_request.title }}`.
- For inline scripts, use an intermediate environment variable: `env: TITLE: ${{ github.event.pull_request.title }}` and read `"$TITLE"` in `run:`. The example log shows the attempt `a"; ls $GITHUB_WORKSPACE"` fails. Quote shell variables.
- Use the code scanning workflow templates (CodeQL analysis workflow).
- Restrict `GITHUB_TOKEN` permissions.

## Untrusted code checkout

- `pull_request_target` and `workflow_run`, combined with checkout of an untrusted PR, can lead to repository takeover. These workflows are privileged: they share the main branch cache with other privileged triggers and may have write access and secrets.
- References: GitHub Security Lab "Preventing pwn requests", OpenSSF Scorecard Dangerous-Workflow check, and the docs page "Securely using pull_request_target".
- Good practices: avoid `pull_request_target` unless needed; `workflow_run` is better for privilege separation; do not check out untrusted code in these workflows (including forks); treat artifacts from other workflows with caution; enable CodeQL scanning of workflows (default setup); use OpenSSF Scorecards.

## Third-party actions

- Jobs can affect each other (environment variables, shared directories, the Docker socket). A compromised action sees all repository secrets and may write with `GITHUB_TOKEN`.
- Best measure: a workflow dependency lockfile. It records the exact commit of every action, including transitive ones, and verifies the source repository identity at run time. GitHub calls this the strongest protection and says it supersedes SHA pinning for repositories that adopt it.
- Otherwise, pin to a full-length commit SHA, and check that the SHA comes from the action's repository and not a fork.
- Pin to a tag only if you trust the creator (the "Verified creator" badge helps). A tag can be moved or deleted if the repository is compromised.
- Always audit action source. The same rules apply to reusable workflows.

## GitHub security features

- `CODEOWNERS` on `.github/workflows` to require review of workflow changes.
- OIDC to cloud providers instead of long-lived secrets. Note: custom claims for OIDC are not available in AWS.
- Dependabot version updates keep actions current. Dependabot security updates patch vulnerable actions.
- Settings can stop Actions from creating or approving pull requests.
- Code scanning finds vulnerable workflow patterns.
- OpenSSF Scorecards action checks script injection, token permissions, and pinned actions, and reports through code scanning.

## Hardening runners

- GitHub-hosted runners: SBOMs are published for GitHub-maintained images (Ubuntu, Windows, macOS, ARM) in the `actions/runner-images` releases, as `sbom.IMAGE-NAME.json.zip`. The runners' `/etc/hosts` blocks some crypto mining pool and malicious hosts (examples: MiningMadness.com, cpu-pool.com). Runners are ephemeral clean virtual machines.
- Self-hosted runners have no such guarantee and can be compromised persistently. Almost never use them for public repositories. Be careful on private or internal repositories: anyone who can fork and open a PR (usually anyone with read access) can reach the runner, its secrets, and `GITHUB_TOKEN`. Environment reviews do not isolate the runner.
- Org owners choose which repositories can create repository-level self-hosted runners. Organize runners into groups and restrict group access, since organization-level runners serve many repositories.
- Consider what secrets live on the runner machine and what network it reaches (cloud metadata services).
- Destroying a runner after each job is not a full fix: a runner may run more than one job, and secrets passed as command-line arguments are visible to other jobs (`ps x -w`).
- Just-in-time (JIT) runners: created through the REST API, run at most one job, then are removed. Start with `./run.sh --jitconfig ${encoded_jit_config}`. Reusing hardware can expose data; automate a clean environment.
- Management: place runners at the highest level that matches who manages them (enterprise or organization for a central team; team-owned level otherwise).
- For cloud deployment or HashiCorp Vault, use OIDC for short-lived, scoped tokens.

## Auditing and monitoring

- Use the security log (user) and audit log (organization). Example event: `org.update_actions_secret`.
- Dependency graph treats `.github/workflows/` files as manifests (`jobs[*].steps[*].uses`, `jobs.<job_id>.uses`) and shows owner, workflow file, and pinned version or SHA. It sorts by advisory severity. Enabled for public repositories; optional for private.
- GitHub reviews advisories for Marketplace actions into the GitHub Advisory Database (ecosystem `actions`).
- Dependabot alerts: only for actions that use semantic versioning, not for actions pinned to SHAs.
- Dependency review and `dependency-review-action` show added, removed, or updated dependencies, their release dates, how many projects use them, and vulnerability data in a PR.
- Dependabot support notes: it updates actions in `owner/repo@ref` form; ignores local references (`./.github/actions/foo.yml`); updates the version comment on the same line; if a commit has no tag, it moves to the latest commit; `docker://` references are not supported; public and private repositories supported.
- For action maintainers: use the dependants view and repository security advisories with private vulnerability reporting.
