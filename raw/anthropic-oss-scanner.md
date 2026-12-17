# oss-scanner — Anthropic (GitHub repository README) (raw capture)

> Source: https://github.com/anthropics/oss-scanner
> Publisher: Anthropic (github.com/anthropics) · Date: 2026-12-16 (last push; the repo shows 1,596 commits, Apache-2.0 license)
> Captured: 2026-12-16 via `python3 -I tools/fetch_text.py` (condensed). Page read: the repository front page, which shows the README. The linked site red.anthropic.com/oss-scanner and the terms page were not read.

## What it is

- OSS Scanner is a service by Anthropic that scans critical open-source repositories for security vulnerabilities. The repository holds the enrollment files, templates, and check tools, not the scanner itself.
- Use of the service is subject to separate "OSS Scanner terms" at red.anthropic.com/oss-scanner/terms.

## How to sign up

- A project enrolls by opening a pull request that adds one directory: `projects/<name>`.
- The scanner builds the project in an isolated VM. It then analyzes the project with no Internet access.
- The scanner emails findings to `primary_contact` (and any CCs). Each finding carries a reproducer and, where available, a proposed patch.
- Reports are model-generated and no human reviews them. Because of this, Anthropic sets no 90-day disclosure period on these findings and says it will not make them public.
- Files the project owner provides:
  - `project.yaml` (configures the scanner)
  - `Dockerfile` (states how to build the project)
  - `threat_model.md` (optional, strongly recommended)
  - `report_guidelines.md` and `patch_guidelines.md` (optional, strongly recommended)

### project.yaml fields (start from `templates/project.yaml`)

- `repo` (required): git repository to scan; add `#branch` to pin a branch.
- `primary_contact` (required): one address that receives reports and build problems.
- `auto_ccs` (optional): more addresses on every mail.
- `homepage` (optional).
- `disabled` (optional): `true` pauses reports without removing the enrollment.
- `dockerfile`: required unless a Dockerfile sits next to `project.yaml`. Suggested location: `.oss-scanner/Dockerfile`.
- `threat_model`, `report_guidelines`, `patch_guidelines`: optional paths inside the project repository.
- Email addresses in `project.yaml` are public. Use addresses that you accept to see published, such as a security alias.
- `pgp`: an armored OpenPGP public key. Reports then go encrypted to `primary_contact` only. `pgp` cannot be combined with `auto_ccs`. `pgp` applies to email only, so GitHub reports are not encrypted to the key.
- `output_format`: sets the lowest severity per channel: `low`, `medium`, `high`, `critical`, or `none`. Defaults: `email.min_severity: low`, `github_security_advisory.min_severity: none`. A report at or above both minimums goes to both channels.
- To turn on GitHub reports, enable private vulnerability reporting on the repository and add the `oss-scanner` account (operated by Anthropic) as a trusted reporter. Without it, GitHub limits how many reports the account can send. Anthropic asks the owner to confirm this on the pull request before merge.

### Dockerfile rules

- Put the Dockerfile in exactly one place: in the project repository (preferred, because the owner can update the build without a pull request here), or at `projects/<name>/Dockerfile` with no `dockerfile:` key.
- The Dockerfile sets up the environment, installs every dependency, and builds the project.
- Initial setup runs with network access. The security audit after it runs without Internet access. Anything the build or tests need must be fetched during setup.
- Anthropic recommends checking that the tests pass inside the built image.

### Threat model and guideline files

- `threat_model.md` states the project's security goals. Anthropic found it most useful for severity rules, for example: is post-auth SQL injection high or critical; are buffer overflows without a demonstrated exploit capped at high; when is stored XSS medium, high, or critical. It can also say what the project does, where untrusted input enters, and which components are out of scope.
- `report_guidelines.md` sets the report layout, sections, length, tone, and facts to state.
- `patch_guidelines.md` sets patch style: comment count, narrow or general fix, tests to add, formatter.
- Both guideline files are plain text of at most 16 KiB. They change only how reports and patches look. Each file is checked automatically. A file that tries to change more (for example, to leave findings out or to run unrelated commands) is ignored as a whole.

### Tools to run before the pull request

- `tools/validate.py` checks `projects/<name>/` against the rules.
- `tools/check <name>` builds the project the way the scanner does, then opens a shell in the finished image with no network. If tests pass there, the scanner will likely work.
- `tools/check --qemu <name>` does the same inside virtual machines laid out like the scanner's. It needs Linux on x86-64 with QEMU.
- Host needs: git, Docker, Python 3 with PyYAML.

## After the merge

1. The scanner imports the project and builds it online in an isolated VM, then moves the VM to a network with no Internet access.
2. It scans the project. If the build fails, Anthropic emails `primary_contact` with the error.
3. Findings go to `primary_contact` and CCs with reproduction steps and a proposed patch where available.
- A project edits its entry with a PR. To unenroll, set `disabled: true` (pause) or remove `projects/<name>/` (withdraw).

## Security considerations (from the README)

- `tools/check` runs the project's Dockerfile with network access, as `docker build` does. With `--qemu` the build runs in a VM that stays off the host files, but it can still reach services on the computer and local network. Check only projects you trust.
- `tools/check` installs Claude Code into the image it builds, as the scanner does. Claude Code has its own terms.
- Maintenance: Anthropic reviews and merges only enrollment pull requests (changes under `projects/<name>/`). It accepts no other contributions, including changes to `tools/` or `templates/`.
