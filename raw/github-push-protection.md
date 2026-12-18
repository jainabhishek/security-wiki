# Push protection — GitHub Docs (raw capture)

> Source: https://docs.github.com/en/code-security/secret-scanning/introduction/about-push-protection (redirects to https://docs.github.com/en/code-security/concepts/secret-security/push-protection)
> Publisher: GitHub Docs · Date: living document (no date on page; read 2026-12-16)
> Captured: 2026-12-16 via `tools/fetch_text.py` (full page read; condensed paraphrase).

## What push protection is

A secret scanning feature that blocks a push that contains a hard-coded credential before it reaches the repository. The user sees why the push was blocked, removes the secret, and pushes again.

## Secret types it can block

- Partner patterns: provider-specific credentials, where the provider is in secret scanning's partner program.
- Generic patterns: structured secrets not tied to a provider, such as private keys and database connection strings. Needs generic-pattern scanning and push protection on in the repository security settings or security configuration, and the pattern enabled in the organization or enterprise push protection pattern configuration.
- Custom patterns: regular expressions you define for a repository, organization, or enterprise. You choose whether each one has push protection.
- Generic secrets found with AI: unstructured secrets such as passwords, found from the surrounding code. Public preview, subject to change. Billed under GitHub Advanced Security license billing.
- Push surfaces covered (a table on the page; cell marks are not in the text capture): command line pushes, commits in the GitHub UI, file uploads on GitHub, REST API requests, and interactions with the GitHub MCP server (public repositories only).

## Two types

- Push protection for repositories: set at repository, organization, or enterprise level. Needs GitHub Secret Protection. Off by default. A repository admin, organization owner, security manager, or enterprise owner can turn it on. Blocks pushes that hold secrets and creates alerts for bypasses in the "Security and quality" tab. Organizations on GitHub Team and GitHub Enterprise can run a free report that scans code for leaked secrets and shows how many leaks push protection could have stopped.
- Push protection for users: only on GitHub.com, tied to your account, on by default. Stops you from pushing secrets to public repositories. No alert on bypass unless repository push protection is also on.

## Bypass and alerts

- By default anyone with write access can bypass a block by giving a reason. GitHub then creates an alert in the repository, organization, and enterprise "Security and quality" tabs, adds the event to the audit log, and emails owners, security managers, and repository admins who watch the repository.
- Bypass reasons and alert behavior: "It's used in tests" gives a closed alert resolved as "used in tests"; "It's a false positive" gives a closed alert resolved as "false positive"; "I'll fix it later" gives an open alert.
- Delegated bypass: you can grant actors bypass privileges (bypass themselves and approve other people's requests) or exemption (push without triggering push protection).

## Benefits (GitHub's list)

Preventative (secrets do not enter history), immediate feedback, fewer leaks and less secret sprawl, simpler secret management, flexible bypass, custom patterns for organization repositories, and AI coverage of unstructured secrets that no regular expression reliably matches.

## Customization

Define custom patterns; designate who can bypass, approve bypass requests, or is exempt; choose which patterns apply at enterprise or organization level.
