# About rulesets — GitHub Docs (raw capture)

> Source: https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets
> Publisher: GitHub Docs · Date: living docs, read 2026-12-16
> Pages read: the page above, and https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets
> Captured: 2026-12-16 via `tools/fetch_text.py` (condensed paraphrase).

## What a ruleset is

- A ruleset is a named list of rules that controls how people interact with branches and tags, and can block pushes. It applies to one repository, or to several repositories in an organization (GitHub Team and Enterprise plans). Limits: 75 rulesets per repository and 75 organization-wide rulesets.
- Who can use: anyone with read access can view a repository's rulesets. Admins, or a custom role with "edit repository rules", create, edit, and delete them. Rulesets are available in public repositories on GitHub Free, and in public and private repositories on Pro, Team, and Enterprise Cloud. Push rulesets need GitHub Team (internal and private repositories) and cover forks of repositories that have push rulesets.
- Bypass: a ruleset can let chosen roles (such as repository administrator), teams, or GitHub Apps bypass it.
- Branch and tag rulesets target refs by `fnmatch` pattern, for example `releases/**/*`. Example: a `feature` branch ruleset requires signed commits and blocks force pushes for everyone except administrators.
- Push rulesets block pushes by file extension, file path length, file and folder paths, and file size. They need no branch targeting and apply to the whole fork network. For a fork, only people with bypass in the root repository can bypass a push rule.

## Rulesets and branch protection rules

- They work side by side and all applicable rules apply. Rulesets add: many rulesets per branch at once (only one branch protection rule applies); change enforcement status without deleting; anyone with read access can view active rulesets, so auditors do not need admin access; control over commit metadata such as messages and author emails.
- Enforcement statuses: Active (enforced on creation) and Disabled.
- Layering: a ruleset has no priority. Rules from all targeting rulesets and from branch protection aggregate, and the most restrictive version of a rule wins. Example: ruleset needs signed commits and three reviews, branch protection needs linear history and two reviews. Result: signed commits, linear history, three reviews.

## Available rules

- Restrict creations; restrict updates (only bypass actors can push); restrict deletions (selected by default).
- Require linear history (forces squash or rebase merges).
- Require deployments to succeed before merging (for example, to a staging environment).
- Require signed commits: only signed and verified commits can be pushed. Uses `verified_signature?`. "Vigilant mode" partial verification is allowed. Unsigned commits on a head branch can block a squash merge. Fix by rewriting and signing them or by using a bypass actor.
- Require a pull request before merging. Options: number of approvals; dismiss stale approvals on new commits; require approval of the most recent reviewable push (a person other than the last pusher; the page notes that dismissing stale reviews is safer against "hijacked" pull requests); require code owner review; restrict who can dismiss reviews; require conversation resolution; allowed merge types. A merge base change also dismisses stale approvals.
  - Additional approval for unattributed Copilot pull requests (public preview, on by default): when Copilot opens a pull request under its own app identity, the ruleset needs one more approval than configured. It has no effect when zero approvals are required.
  - Required reviewers: up to 15 teams, 0 to 10 approvals each, matched by `.gitignore`-style file patterns (`!` negates). The team needs write permission.
- Require status checks to pass. Can pin the expected source to a specific GitHub App (needs `statuses:write`). Strict mode requires a branch up to date with the base (default). Loose mode does not.
- Block force pushes (enabled by default). Force pushes can delete branches or point a branch at unapproved commits.
- Require secret scanning alerts resolved (public preview): blocks merge when the scan is not complete for the head commit, or when a commit introduced an open alert of a selected secret type. Works for provider, custom, and generic patterns. AI-detected secrets are not supported.
- Require code scanning results: blocks merge on an alert of a set severity, an unfinished analysis, or a required tool that is not set up.
- Require code quality results (GitHub Code Quality), require license compliance results, restrict code coverage (public preview: minimum line coverage and maximum drop).
- Push rules: restrict file paths (limit 200 entries, 200 characters each; allowed exceptions), restrict file path length, restrict file extensions (limit 200 entries), restrict file size. Only "restrict file paths" and "restrict file size" accept allowed exceptions. Example exception: `**/gradle/wrapper/*.jar`.
