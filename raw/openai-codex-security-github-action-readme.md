# Codex Security GitHub Action README — OpenAI (GitHub) (raw capture)

> Source: https://github.com/openai/codex-security/blob/main/github-action/README.md
> Publisher: OpenAI (GitHub repository `openai/codex-security`) · Date: undated live repo file (read 2026-12-16; page says 765 lines)
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200, whole README read, condensed paraphrase).

## Purpose

- The Action scans a repository or a pull request with Codex Security in GitHub Actions. You can set a severity threshold. It exports findings as JSON and, when available, SARIF.

## Quick start

- Needs a GitHub-hosted Ubuntu 24.04 x64 runner on GitHub.com or GitHub Enterprise Cloud (`*.ghe.com`). GitHub Enterprise Server is unsupported.
- Default provider is OpenAI. Store the API key as repository secret `CODEX_SECURITY_API_KEY`. Pass it to the scan step as `OPENAI_API_KEY`.
- Pin the Action to a full commit SHA (the "distribution commit" in an `action-vX.Y.Z` release note), written `openai/codex-security@REPLACE_WITH_REVIEWED_COMMIT`. When you update the pin, review the release and run the workflow by hand before you rely on scheduled scans.
- The example workflow: `on: workflow_dispatch` plus a weekly `schedule` cron `23 7 * * 1`; `permissions: contents: read`; `runs-on: ubuntu-24.04`; `timeout-minutes: 120`; `actions/checkout` pinned by SHA with `persist-credentials: false`; scan inputs `scope: repository`, `model: gpt-5.6-sol`, `effort: high`, `max-cost: "5"`, `fail-on-severity: none`.
- Findings are report-only by default. `fail-on-severity` fails the job at or above a chosen severity. Scanner errors and required-reporting errors always fail the job.
- Ubuntu sandbox setup: the Action checks that Codex can start its sandbox before it uses the scan credential. On a GitHub-hosted Ubuntu 24.04 VM it installs `bubblewrap` and `apparmor-profiles` and loads the `bwrap-userns-restrict` AppArmor profile if startup fails. On self-hosted runners and job containers, the user must provide a working sandbox. Installing Bubblewrap alone does not load the AppArmor profile.

## Supported GitHub hosts

- GitHub.com and GitHub Enterprise Cloud (`SUBDOMAIN.ghe.com`). The Action reads `GITHUB_SERVER_URL` and requires the checkout origin to match it and `GITHUB_REPOSITORY`. HTTPS, SCP-style SSH, and `ssh://` origins work. For Bedrock OIDC on `ghe.com`, trust the issuer `https://token.actions.SUBDOMAIN.ghe.com`.

## Inference providers

- `provider` and `model` map to `codex-security scan --provider` and `--model`. Four providers: `openai` (default; `OPENAI_API_KEY`, or `CODEX_API_KEY` as fallback), `amazon-bedrock` (AWS credentials and region), `openrouter` (`OPENROUTER_API_KEY`), `fireworks` (`FIREWORKS_API_KEY`).
- The Action supplies `gpt-5.6-sol` when you omit the OpenAI model. Other providers need an explicit model ID.
- Installation and dry runs get no provider credentials.

## Scan with Amazon Bedrock

- Set `provider: amazon-bedrock` and the exact Bedrock model ID. Example uses GitHub OIDC with `aws-actions/configure-aws-credentials` (pinned by SHA, v6.2.4 in the example), `permissions: id-token: write`, repository variables `AWS_REGION`, `AWS_ROLE_ARN`, `BEDROCK_MODEL_ID`, `role-duration-seconds: 3600`, `output-env-credentials: false`, `output-credentials: true`. Temporary credentials go only to the scan step.
- The role's OIDC trust policy must restrict access to your repository and approved branches or environments. The Action does not renew exported temporary credentials, so size the role session and job timeout to the scan.
- `AWS_BEARER_TOKEN_BEDROCK` also works. Bedrock scans get no OpenAI API key.

## Daybreak access and refusals

- Daybreak is optional. With a general model, some security tasks may trigger model refusals or API cybersecurity safety blocks. If one aborts the scan, the Action fails even with `fail-on-severity: none`. A failed scan does not mean the repository has no vulnerabilities.
- For authorized security work with fewer refusals, the user requests Daybreak access with an OpenAI form, and enables the program for the API project. Input `cyber-access-program` takes `standard`, `daybreak_blue`, or `daybreak_red`. Daybreak lowers some refusals but does not remove every safeguard.

## Scan pull requests

- The PR workflow checks out the PR head with full history (`fetch-depth: 0`). It needs a completed scan of the event snapshot, or a verified empty diff.
- Require the check named `Codex Security / <target-branch>` (for example `Codex Security / main`) from the GitHub Actions app in the branch's merge policy.
- The README says you also need an independent merge-time gate that forces a fresh scan when the live base changes. GitHub can reuse a successful head check after a base-only update. The example does not implement that gate. `merge_group` events are not supported.
- Before scanning, the workflow uses read-only PR and Git-ref access to verify the event's head SHA, target branch, and live base SHA. It fails if the snapshot changes mid-run.
- To prove which workflow ran, use an organization ruleset that requires a workflow from a protected ref. Selecting the GitHub Actions app identifies the app, not a workflow or ref. Code owner approval for `.github/workflows/` and `CODEOWNERS` does not stop another writable branch from creating a same-named check.
- Example PR workflow: `on: pull_request` (types opened, synchronize, reopened, ready_for_review, edited); `permissions: contents: read, pull-requests: read`; concurrency group per run id; job `if` skips fork PRs (`head.repo.full_name == github.repository`); scan inputs `scope: diff`, `effort: high`, `max-cost: "5"`, `fail-on-severity: high`; a second job `required-review` named `Codex Security / <base ref>` passes only if the scan job succeeded and the status is `completed`, or `skipped` with reason `empty-diff`.
- The check fails for fork PRs. Repositories that accept forks need an approved review process first. `pull_request_target` and `workflow_run` are not supported.
- For Dependabot PRs, also add `CODEX_SECURITY_API_KEY` as a Dependabot secret.
- The scanner reads applicable `SECURITY.md` guidance from the checked-out revision, including changes in the PR. Review those changes with the code.

## Scan settings

- Default `mode: standard`. `paths` (newline-separated literal paths, no globs; repository scope only). `diff-base` for non-PR diffs. `dry-run: 'true'` checks config and sandbox start with no API key; it does not assess code or verify model access.
- `mode: deep` supports repository and selected-path scans, not diff scans. `max-time-hours` is the Deep discovery budget (greater than 0, at most 96; CLI default 96 hours). Finalization can take extra time.
- Keep unrelated credentials and deployment steps in separate jobs.

## Reports

- Job summary lists highest-severity findings first: up to 10 diagnostics and 30 findings, within a 58,000-byte budget. Annotations: up to 50. Set `upload-artifacts: 'true'` for full reports. Anyone with read access to the repository can download the reports, which can hold source code and vulnerability details. `retention-days` default 7 (range 1-90).
- Summary shows provider, token usage, and an estimated USD cost. Cost estimates are not billing totals. `max-cost` can be exceeded by requests already in flight.
- CLI exit `0` gives `scan-status: completed`, `policy-status: passed`. Exit `1` gives completed and `policy-status: failed`. Exit `2` or an interrupted process gives `scan-status: failed`, `policy-status: not-evaluated`. A verified empty diff gives `scan-status: skipped`, `skip-reason: empty-diff`. A completed scan does not certify that every vulnerability was found.
- The Action checks that JSON reports match the CLI result (same scan, manifest target and status, finding count). It does not recover unvalidated files from disk.
- SARIF is optional. The Action validates it (UTF-8 JSON, SARIF 2.1.0, at least one run) before it sets `sarif-upload-ready`. Upload with `github/codeql-action/upload-sarif` (pinned, v4.38.0 in the example), job permissions `security-events: write` (plus `actions: read` for private repos), and a distinct `category` per scan scope.
- Split-job SARIF publishing: the scan job (contents read, holds the inference key) stages one SARIF file with one-day retention. A separate publisher job with `security-events: write`, no checkout, and no inference key downloads the artifact by ID, checks its digest, and uploads. The README notes that a compromised scanner can falsify findings and use its inference key and artifact-service credentials. It warns: never run untrusted PR code with scan or publishing credentials under `pull_request_target`.

## Runtime and telemetry

- Installs a pinned CLI release from npm using a committed lock file. Needs Linux x64, Node 24, Python 3.11 or later. Install runner tools and virtual environments outside the checkout.
- Request attribution adds `codex_security_integration=github_action` and `codex_security_provider` through the CLI's `responses_api_metadata` setting. It holds no repository, actor, credential, or finding data. The Action sets `analytics.enabled=false`.

## Troubleshooting and updates

- Even dry runs need HTTPS access to `registry.npmjs.org`. `use-runner-npm-config: 'true'` lets trusted runners supply an npmrc and CA file outside the checkout.
- To update a pinned Action: pick a new distribution SHA, run a dry run in a separate setup job, run a manual scan with production settings, and confirm the summary and artifacts before you use the new pin in a required check.

## Inputs (defaults)

`repository` (workspace), `scope` (repository), `paths`, `diff-base`, `mode` (standard), `provider` (openai), `model`, `cyber-access-program`, `effort` (xhigh), `max-cost`, `max-time-hours`, `fail-on-severity` (none), `verbose` (true), `dry-run` (false), `use-runner-npm-config` (false), `summary` (true), `annotations` (true), `upload-artifacts` (false), `artifact-name` (codex-security), `retention-days` (7).

## Outputs

`sarif-path`, `json-path`, `manifest-path`, `coverage-path`, `results-directory`, `scan-status` (completed, failed, skipped), `skip-reason`, `policy-status` (passed, failed, not-evaluated), `report-status` (ready, partial, failed), `exit-code`, `cli-version`, `scanned-sha`, `analysis-ref`, `sarif-upload-ready`, `critical-count`, `high-count`, `medium-count`, `low-count`, `informational-count`, `deferred-count`, `estimated-cost`. Empty means unavailable, not zero.
