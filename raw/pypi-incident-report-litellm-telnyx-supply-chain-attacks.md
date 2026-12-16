# Incident Report: LiteLLM/Telnyx supply-chain attacks, with guidance — PyPI Blog (raw capture)

> Source: https://blog.pypi.org/posts/2026-04-02-incident-report-litellm-telnyx-supply-chain-attack/
> Publisher: PyPI Blog (Python Software Foundation) · Date: 2026-04-02
> Captured: 2026-12-16 via `tools/fetch_text.py` (full page read; condensed paraphrase).

Authors named in the post: Mike Fiedler (PyPI Safety & Security Engineer) and Seth Larson (Security Developer-in-Residence). Both roles are funded by Alpha Omega.

## What happened with LiteLLM and telnyx?

- An API token leaked from an exploited Trivy dependency. Releases of the PyPI packages `litellm` and `telnyx` were then published with credential-harvesting malware.
- The malware ran at install time. It collected credentials and files and sent them to a remote API.
- Advisories: PYSEC-2026-2 (LiteLLM) and PYSEC-2026-3 (telnyx). The LiteLLM and telnyx teams each published their own notice.
- PyPI staff worked with both maintainer teams on token rotation, release removal, and Trusted Publishers. Both projects have since adopted Trusted Publishers.

## Why is this malware different?

- Most PyPI malware is a new package (a typosquat). This malware is injected into packages that many people already use.
- Injection happens two ways: attackers target projects with insecure repositories, release workflows, or authentication; or attackers target developers who install the latest version and steal their API tokens and keys.
- Stolen PyPI or GitHub tokens let the attackers compromise more packages. The cycle repeats while it yields credentials.

## What PyPI does about malware

- About 700-800 new projects appear on PyPI each day. This makes scanning a scaling problem.
- PyPI works with outside security researchers who report malware through elevated channels.
- Timeline for `litellm`: the bad versions were downloaded over 119k times. PyPI got 13 reports through the "Report project as malware" feature (added 2024).
  - Upload to first report: 1h 19m.
  - First report to quarantine: 1h 12m.
  - Upload to quarantine (total exposure): 2h 32m.
- PyPI says `litellm` is installed about 15-20 million times a week (about 1,700 installs a minute). From this PyPI infers that roughly 40-50% of installs are unpinned and fetch the latest version on every install.
- Timeline for `telnyx`: PyPI quarantined it automatically, because trusted reporters carry extra weight and trigger an automated quarantine.
  - Upload to first report: 1h 45m.
  - First report to quarantine: 1h 57m.
  - Upload to quarantine: 3h 42m.

## Protecting yourself as a developer

### Dependency cooldowns

- A cooldown makes the installer skip packages published very recently. This gives researchers and PyPI admins time to act.
- Set it globally on the developer machine. A relative value such as `P3D` (3 days, RFC 3339 duration) blocks packages newer than 3 days.
- `uv`: `exclude-newer = "P3D"` under `[tool.uv]` in `pyproject.toml`, or globally in `~/.config/uv/uv.toml`.
- `pip` 26.1 (expected April 2026): `uploaded-prior-to = P3D` under `[install]` in `~/.config/pip/pip.conf`.
- `pip` 26.0: absolute dates only, with `--uploaded-prior-to=$(date -d '-3days' -Idate)`.
- Bypass for urgent fixes: `--uploaded-prior-to=P0D` with a pinned version.
- A cooldown is not a complete answer. Pair it with vulnerability scanning so security patches do not wait. Dependabot and Renovate bypass cooldowns for security updates by default.

### Lock dependencies

- Without a lock, each `pip install` can fetch new code.
- Lock tools: `uv lock`, `pip-compile --generate-hashes`, `pipenv`.
- `pip freeze` is not a lock file. A lock file must hold hashes of the package archives. `pip lock` (experimental, `pylock.toml`) is in progress.

## Protecting your project as a maintainer

Three recommendations: secure release workflows, use Trusted Publishers, enable 2FA on every account tied to open source work.

### Secure release workflows

- Avoid insecure triggers. `pull_request_target` is hard to use safely and should be avoided.
- Sanitize inputs. Pass values to commands as environment variables to avoid template injection.
- Avoid mutable references. Pin to Git commit SHAs, not tags. Keep a lock file for PyPI dependencies used in workflows.
- Use reviewable deployments. Trusted Publishers for GitHub supports GitHub Environments, which can require a human review before publishing.
- The post recommends the tool Zizmor to find insecure GitHub Actions workflows.

### Trusted Publishers over API tokens

- Supported platforms named: GitHub, GitLab, Google Cloud Build, ActiveState.
- API tokens are long-lived: a stolen token works later. Trusted Publishers use short-lived tokens, so no manual rotation is needed.
- Trusted Publishers also produce Digital Attestations, which let users see when a release did not come from the normal workflow.

### 2FA

- PyPI has required 2FA to publish since the start of 2024. The post urges phishing-resistant 2FA (hardware key) on PyPI, the code forge (GitHub, GitLab, Codeberg, Forgejo), and email.
