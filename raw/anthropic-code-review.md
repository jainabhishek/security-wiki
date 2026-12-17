# Code Review — Claude Code docs, Anthropic (raw capture)

> Source: https://code.claude.com/docs/en/code-review
> Publisher: Anthropic (code.claude.com) · Date: living docs, read 2026-12-16
> Pages read: https://code.claude.com/docs/en/code-review ; https://code.claude.com/docs/en/code-review-setup ; https://code.claude.com/docs/en/code-review-customize ; https://code.claude.com/docs/en/code-review-costs ; https://code.claude.com/docs/en/claude-ship
> Captured: 2026-12-16 via `tools/fetch_text.py` (condensed paraphrase).

## What Code Review is

- Code Review is a Claude service that reviews pull requests in GitHub repositories. Several agents read each change with the code around it. They look for logic errors, security vulnerabilities, and broken edge cases.
- A verification step checks each candidate finding against the code before the review reports it.
- Findings arrive as inline comments, ranked by severity, with a summary and a check run on the pull request. A review does not approve or block a pull request by itself. Its result counts toward approvals only in a repository whose Claude Approvals policy file uses it.
- The docs warn that Code Review uses AI and may miss bugs and security vulnerabilities. A review with no findings does not mean the code is error-free or secure.

## Availability

- Plans: Team and Enterprise.
- Code hosts: GitHub, including GitHub Enterprise Server and GitHub Enterprise Cloud with data residency.
- Not available with Zero Data Retention, with the HIPAA configuration, or with customer-managed encryption keys (CMEK). Not covered by Anthropic's BAA.
- A Claude organization on a qualifying plan is needed even when developers reach Claude through Amazon Bedrock, Google Cloud's Agent Platform, or Microsoft Foundry.

## How a review runs (four stages)

1. Find: several agents examine the diff and the surrounding code in parallel.
2. Verify: a verification step checks candidates against the code and filters out false positives.
3. Rank: remaining findings are deduplicated and ranked by severity.
4. Post: the review posts results on the pull request.

Each review leaves: inline findings plus a summary; a check run named `Claude Code Review`; or a note when the check run title reads "Code review found no issues".

- Code Review picks the Claude models. The admin settings have no model choice. To change thoroughness, change the review level.
- Review levels: Quick (lighter, fastest, lowest cost), Standard (default, balanced), Deep (most thorough, slowest, most costly). An Owner sets one level for the organization and can override it per repository.

## What a review can access

- It runs on Anthropic infrastructure in a managed environment, never in self-hosted environments.
- Repository access inside a review is read-only. A review does not push commits. On the pull request it posts comments and the check run, resolves its own earlier threads, and reacts to a comment command with an eyes emoji.
- The Claude GitHub App holds a broader permission set that other Claude features share.
- A review reads the diff and surrounding code. It does not build or run the code.

## Who controls a review

- Where reviews run automatically, opening or pushing to a pull request can start one. Drafts and forks are skipped.
- A person with write access can start one by commenting `@claude review`. `@claude review always` also subscribes that pull request to reviews on later pushes.
- Review instructions come from `REVIEW.md` on the base or default branch, never from the pull request's own changes.

## Setup (Owner steps)

- An Owner of the Claude organization turns it on under Organization settings > Claude Ship on claude.ai. No workflow files go into the repositories.
- Access needed: Owner role in the Claude organization; Owner of the GitHub organization (to install the Claude GitHub App); write access to each repository added.
- Steps: turn on the switch under Review; connect the GitHub account; install the Claude GitHub App on chosen repositories; choose repositories; clear the Steward checkbox unless PR Steward is wanted; open a test pull request and look for the `Claude Code Review` check run.
- Each added repository starts at "After every push", the setting that runs the most reviews.
- The "Review runs" setting has three options: Once after PR creation (opened, reopened, ready for review); After every push; Manual (`@claude review`).
- Covering a whole GitHub organization needs: the connected account owns that organization, it is on github.com (not a personal account), and a monthly spend limit is set. Docs warn this can raise spend significantly.
- "Show tips on pull requests" is on by default. It posts a short comment when no review starts, saying why.
- Developers cannot change the level, the run setting, or the repository list. They can request reviews and commit `REVIEW.md` and `CLAUDE.md` files.

## Customize with `CLAUDE.md` and `REVIEW.md`

- `CLAUDE.md`: project instructions that reviews read as context. A review reads the root file and the files in parent directories of each changed file.
- `REVIEW.md`: instructions for reviews only, at the repository root. On a protected branch, subdirectory `REVIEW.md` files add checks for that path.
- Subdirectory `REVIEW.md` files are skipped under directories named like tests (`test`, `tests`, `__tests__`, `testdata`, `fixtures`, `__fixtures__`, `golden`, `corpus`, `snapshots`, `__snapshots__`), examples (`example`, `examples`, `sample`, `samples`, `demo`, `demos`), `generated`, and third-party code (`vendor`, `third_party`, `third-party`, `thirdparty`, `node_modules`, `bower_components`, `external`, `extern`, `deps`, `godeps`, `pods`, `carthage`, `site-packages`, `contrib`).
- Limit: subdirectory `REVIEW.md` files total 150,000 bytes for the changed paths.
- Example `REVIEW.md` headings: "What Important means here", "Cap the nits" (report at most five), "Do not report" (CI-enforced lint, generated files such as `src/gen/`, `*.lock`, test-only code), "Always check" (new API routes have an integration test; logs hold no email addresses, user IDs, or request bodies; database queries are scoped to the caller's tenant).
- Severity markers: Important and Nit.
- Include files: a line holding only `@review-security.md` pulls in a root-level file. At most 8 included files. `REVIEW.md` plus includes stay under 150,000 bytes. More than 64 Markdown links (not counting http, https, mailto, `#` anchors) makes the review skip the whole root `REVIEW.md`.
- Include a skill: a line `@.claude/skills/<folder>/SKILL.md`. At most 8 skill lines. `SKILL.md` stays at 30,000 bytes or less. Only the body is used. Exclusions and Nit caps must live in `REVIEW.md`, not in the skill.
- Included files and skill files apply only when `REVIEW.md` is read from a protected branch.

### Which branch `REVIEW.md` is read from

- A review reads `REVIEW.md` from the pull request base branch or the default branch, never from the pull request changes.
- Branch protection counts as: a classic rule or a ruleset on the default branch; a ruleset only on any other branch. The ruleset must restrict updates, or require pull requests with at least one approval that a new push dismisses (or that must come after the last push).
- Protected default branch: the review honors lowering severity, excluding paths or issue classes, and capping nits from the root file, plus includes and most subdirectory files.
- Unprotected default branch with an unprotected base: only the root file is read. If the review cannot confirm protection (for example, an unprotected default branch with a base that has only a classic rule): nothing is read.

## Cost

- No flat price. Cost depends on review level, change size, code complexity, and how many candidates need verification, times the number of reviews.
- Billed on token usage through usage credits, separate from plan usage, to the organization (not to the developer).
- Code Review has no monthly spend limit until an Owner sets one at claude.ai/admin-settings/usage for the Claude Code Review service.
- Reviews are skipped when the Code Review limit, the organization limit, or the credits balance runs out. Developers then see a comment naming the cause.
- Estimate by pilot: set a limit, enable a few repositories with "Once after PR creation" or Manual, read "Avg $/run" at claude.ai/analytics/code-review, then multiply by pull requests per month (and pushes per pull request for the every-push setting).

## Other ways to get a review (comparison table)

- Code Review service: PR activity or `@claude review`; Anthropic infrastructure; Team and Enterprise.
- `/code-review`: run in a Claude Code session; any plan. The local command follows the root `REVIEW.md` in Claude Code v2.1.333 or later.
- Ultrareview: started from Claude Code; cloud sandbox; needs a claude.ai sign-in.
- Claude in your own CI (GitHub Actions or GitLab CI/CD): your runners; needs an API key or cloud credentials.
- Your own reviewer as a subagent or skill.

## Claude Ship (context page)

- Claude Ship is a set of three agents for GitHub pull requests: Code Review (finds problems), PR Steward (pushes fixes for failing checks, merge conflicts, review feedback; designed not to approve or merge), and Claude Approvals (a check that reports who must still approve, from a policy file you write).
- Docs advise turning on one agent at a time, starting Approvals in observe mode (which is billed). Branch protection decides what merges. With GitHub auto-merge or a merge queue and a policy that needs no person, a change can merge without a human.
