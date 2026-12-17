# Dependabot version updates — GitHub Docs (raw capture)

> Source: https://docs.github.com/en/code-security/dependabot/dependabot-version-updates/about-dependabot-version-updates
> Publisher: GitHub Docs · Date: living page (read 2026-12-16; the page redirected to the concepts path `code-security/concepts/supply-chain-security/dependabot-version-updates`)
> Captured: 2026-12-16 via `python3 -I tools/fetch_text.py` (HTTP 200, full text read; condensed paraphrase).

## Availability

Dependabot version updates work for all repositories on GitHub.

## What it does

- Dependabot opens pull requests. Two kinds: security updates (for dependencies with known vulnerabilities) and version updates (keep dependencies current even when no vulnerability exists). Check version update status under the repository Insights tab, Dependency Graph, Dependabot.
- You enable version updates by committing a `dependabot.yml` configuration file. The file says where the manifests and package definition files are. Dependabot uses semantic versioning to decide whether a version is newer.
- Vendoring: for some package managers, Dependabot checks vendored (checked-in, cached) dependencies and opens a PR to replace them.
- The PR contains the changelog and release notes. You check that tests pass, review, and merge.
- Default cooldown: Dependabot waits 3 days after a release before it considers a new version for a version update, so releases can stabilize. The default does not apply to security updates. You can change cooldown periods, and the dependencies they cover, with the `cooldown` option.
- Enable security updates separately to get PRs for vulnerable dependencies.

## Updates for GitHub Actions

- With version updates enabled for Actions, Dependabot keeps action references in workflow files, and the Git reference of reusable workflows, current. For each action it compares the reference (version or commit identifier) with the latest and opens a PR.
- If a workflow uses a workflow dependency lockfile, Dependabot regenerates the matching lockfile entry in the same PR so the pinned commit matches the updated reference. No extra configuration.

## Other behavior

- If maintainers stop interacting with Dependabot PRs, Dependabot pauses updates and notifies them (automatic deactivation).
- You can filter notifications for Dependabot-created pull requests.
