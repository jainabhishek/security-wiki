# Trusted publishing for npm packages — npm Docs (raw capture)

> Source: https://docs.npmjs.com/trusted-publishers/
> Publisher: npm Docs · Date: living document (page footer: last edited 2026-10-06)
> Captured: 2026-12-16 via `tools/fetch_text.py` (full page read; condensed paraphrase).

## What it is

Publish npm packages from CI/CD using OpenID Connect (OIDC), with no long-lived npm tokens. It implements the OpenSSF "trusted publishers" standard, like PyPI and RubyGems. Requirements: npm CLI 11.5.1 or later and Node 22.14.0 or higher.

## How it works

npm trusts the specific workflow you authorize. The npm CLI detects an OIDC environment and uses it before it falls back to tokens. Each publish uses a short-lived, signed token tied to the workflow. Trusted publishing is accepted in addition to tokens and manual publishes, unless you restrict those (see below).

## Supported CI providers

GitHub Actions (GitHub-hosted runners), GitLab CI/CD (GitLab.com shared runners), CircleCI (cloud). Self-hosted runners are not supported yet.

## Configure (npmjs.com, package settings, Trusted Publisher)

- GitHub Actions fields: organization or user; repository; workflow filename (filename only, with `.yml` or `.yaml`, file must be in `.github/workflows/`); optional environment name; optional allowed actions.
- GitLab fields: namespace; project name; top-level CI file path (with `.yml`); optional environment; optional allowed actions.
- CircleCI fields: organization ID, project ID, pipeline definition ID (all UUIDs); VCS origin (for example `github.com/myorg/myrepo`); optional context IDs; optional allowed actions.
- Allowed actions: `npm stage publish` is always allowed. You choose whether the publisher may also run `npm publish` or `npm dist-tag`. These are independent.
- Limit: up to 10 trusted publishers per package.
- Defaults by date: configurations created before 2026-05-20 allow `npm publish` only. Configurations created before 2026-09-03 must explicitly select at least one allowed action (no behavior change for current workflows). Configurations created after 2026-09-03 allow `npm stage publish` automatically, and you choose whether to add direct `npm publish`.
- Existing connections cannot be edited. Delete and recreate.
- A new configuration must finish a first successful publish within 2 days, or it expires. The first publish binds it to the repository's immutable identity.
- npm does not check the configuration when you save it. Errors show only when you publish.

## Workflow setup

- GitHub Actions: set `permissions: id-token: write` and `contents: read`. The example uses `actions/checkout@v6`, `actions/setup-node@v6` with Node 24, `registry-url`, `package-manager-cache: false` ("never use caching in release builds"), `npm ci`, build, test, then `npm publish` (or `npm stage publish`).
- GitLab: define `id_tokens` with `NPM_ID_TOKEN` (`aud: "npm:registry.npmjs.org"`) and `SIGSTORE_ID_TOKEN` (`aud: sigstore`).
- CircleCI: `export NPM_ID_TOKEN=$(circleci run oidc get --claims '{"aud": "npm:registry.npmjs.org"}')`, then publish. The npm CLI exchanges it for a short-lived publish token.

## Hardening after setup

- In package Settings, Publishing access, choose "Require two-factor authentication and disallow tokens". Trusted publishers still work, because they use OIDC.
- Strongest setting: allow only `npm stage publish` on the trusted publisher, so a maintainer must review and approve each release with 2FA (CLI or npmjs.com) before it goes public.
- Migration: set up and test trusted publishers first, restrict tokens, then revoke unneeded automation tokens.

## Provenance

- Publishing through trusted publishing from GitHub Actions or GitLab CI/CD generates provenance attestations automatically, with no `--provenance` flag. Conditions: OIDC publish, public repository, public package. Not supported for CircleCI, and not for private repositories.
- To disable: `NPM_CONFIG_PROVENANCE=false`, `provenance=false` in `.npmrc`, or `publishConfig.provenance: false` in `package.json`. npm strongly recommends leaving it on.

## Security practices

- Prefer trusted publishing to tokens (tokens leak in logs, need rotation, persist if stolen, and often over-permission).
- Private dependencies: use a read-only granular access token only for `npm ci` (`NODE_AUTH_TOKEN`), and let the publish step use OIDC.
- Extras: deployment environments with approvals; tag protection rules; audit configurations; remove unused tokens.

## Troubleshooting notes

- `ENEEDAUTH` ("Unable to authenticate"): the workflow filename must match exactly (case-sensitive, with extension); use supported runners; set `id-token: write`.
- `repository.url` in `package.json` must exactly match the GitHub repository (affects forks).
- When a workflow uses `workflow_call` or `workflow_dispatch`, validation checks the calling workflow's name, and both parent and child workflows need `id-token: write`.

## Dist-tags

- Needs npm CLI 11.21.0 or later and 12.2.0 or later. Enable "Allow npm dist-tag" on the configuration (off by default). Then `npm dist-tag ls|add|rm` works in the workflow. Reading tags of a private package also needs it.
- OIDC supports `npm publish`, `npm stage publish`, and dist-tag operations. `npm stage list|view|approve|reject` need interactive authentication (proof of presence). Other commands (`install`, `view`, `access`) still use normal authentication.
