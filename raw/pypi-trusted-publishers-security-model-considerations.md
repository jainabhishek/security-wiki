# Trusted Publishers: security model and considerations — PyPI Docs (raw capture)

> Source: https://docs.pypi.org/trusted-publishers/security-model/
> Publisher: PyPI Docs · Date: living document (no date on page; read 2026-12-16)
> Captured: 2026-12-16 via `tools/fetch_text.py` (full page read, all four provider tabs; condensed paraphrase).

## Purpose

Trusted Publishing is a more secure alternative to long-lived PyPI API tokens. Credential theft is a major cause of attacks. Short-lived tokens are less likely to be lost, logged, or stolen by malware, and a leaked one gives only a narrow window. Treat it as one tool among several.

## General considerations

- API tokens from Trusted Publishing expire no more than 15 minutes after the OIDC flow that authorized them.
- Like normal API authentication, it does not assert the code is safe or the authors are trustworthy.
- It does not address whether the package was modified before or after it was built. Attestations address that.
- Short-lived API tokens and the OIDC tokens are sensitive. An attacker who intercepts an OIDC token can mint API tokens until it expires.
- Configuring a Trusted Publisher means trusting an identity provider (IdP) such as GitHub Actions. Weak workflows are equivalent to credential compromise.
- Rule of thumb: treat Trusted Publishers like API tokens. Whoever you would not give the token to must not be able to invoke the publisher.

## GitHub Actions: security model

- Any workflow in a repository can request an OIDC token with any audience if it has `id-token: write`.
- Claims bind to the workflow file. `foo.yml` cannot impersonate `bar.yml` in the same repository. But if `foo.yml` is renamed to `bar.yml`, the new file looks the same as the old one except for claims about repository state (git ref, branch).
- Third-party events (PRs from forks) cannot get OIDC tokens in the upstream repository. PyPI blocks the main exceptions (see "Forbidden triggers on GitHub" in its troubleshooting page).

### GitHub considerations

- Trust the correct username and repository. A wrong one can upload to your PyPI project.
- Trust only the smallest, least-privileged workflow. PyPI recommends naming it `release.yml`.
- Review third-party changes to that workflow or to code that runs inside it.
- Adding contributors and admins carries risk. Anyone who can commit without review can change the publishing workflow's triggers (for example add `workflow_dispatch`). Mitigate with a dedicated environment with manual approvers.
- Trusted Publishers belong to projects, not users. Removing a maintainer does not remove publishers they registered. Review all publishers when you offboard a maintainer.
- PyPI blocks some OIDC attacks (account resurrection), but the user must apply the feature correctly.

### Ratchet down (GitHub)

- Set `permissions` per job, not per workflow.
- Use a dedicated `publish` or `deploy` environment with required reviewers (example: `pypa/pip-audit` restricts reviewers to maintenance and admin teams).
- Use tag protection rules (for example `v*`) so only maintainers create release tags.
- Keep the publishing job to two steps: fetch the distribution files from a separate build job, then publish with `pypa/gh-action-pypi-publish@release/v1`. This limits which steps can reach the OIDC token.

## Google Cloud

- Any service that uses the configured service account can request an OIDC token from Google's identity provider and exchange it for a PyPI API token. You can narrow it with the `subject`.
- Trust the service account and every service that uses it. Do not configure default service accounts, because Google gives them to every service by default.

## ActiveState

- Publishing happens inside an isolated ActiveState Platform build container. The OIDC token is passed in as an environment variable with the release artifact, and the container exchanges it for a PyPI API token.
- The user in the Trusted Publisher must be the user who triggers the build, with editing rights in the ActiveState organization. The ActiveState project must be private.

## GitLab CI/CD

- Workflows request tokens with `id_tokens` and an audience. Claims bind to group and project, and to the top-level pipeline. Any pipeline included by the top-level pipeline (usually `.gitlab-ci.yml`) can publish if that file is trusted. Anyone who can run that pipeline can generate a token.
- In merge request pipelines from forks, the `project_path` claim names the fork while `ci_config_ref_uri` names the parent. Neither matches a trusted publisher, so such tokens cannot publish.
- Considerations: trust the right namespace and repository. Account resurrection: PyPI records the namespace ID from the first verified token and rejects other IDs later. Until first use, a deleted and recreated namespace with the same name could publish. If you delete and recreate a namespace, remove and re-add the Trusted Publisher in every project; for projects you do not manage, contact PyPI support.
- GitLab claims name only the top-level pipeline, not the job, so any job in it can request a valid token. Review changes to `.gitlab-ci.yml`. Contributors who can commit freely can add a `when: manual` rule or change triggers.
- Same offboarding rule as GitHub (publishers belong to projects).
- Ratchet down: dedicated environment with protected environments (manual approval); protected tags for `v*`; two-step publish job that fetches artifacts from a build job and publishes with `twine`.
