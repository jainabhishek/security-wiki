# Automated security reviews in Claude Code — Anthropic support article (raw capture)

> Source: https://support.claude.com/en/articles/11932705-automated-security-reviews-in-claude-code
> Publisher: Anthropic (support.claude.com) · Date: 2026-10-30
> Captured: 2026-12-16 via `tools/fetch_text.py` (condensed paraphrase). Read in full.

- Claude Code has two automated security review features: the `/security-review` command and a GitHub Actions workflow for pull requests. Anthropic says they should complement, not replace, existing security practices and manual review.
- Availability: Pro, Max, Ultra plans, and pay-as-you-go Console accounts.

## Use the /security-review command
1. Open a Claude Code session in the project (terminal `claude` or Claude Desktop "Code" tab).
2. Run `/security-review`.
3. Claude analyzes the code and explains each issue. You can ask Claude to implement fixes.
- Customize the command: see https://github.com/anthropics/claude-code-security-review (slash-command section).

## GitHub Actions for PR review
- Install from https://github.com/anthropics/claude-code-security-review.
- The action triggers when a pull request opens, reviews the change, applies customizable filtering rules to cut false positives, and posts inline comments with fixes.
- Rules and sensitivity per vulnerability type are configurable.

## What it checks
SQL injection, cross-site scripting (XSS), authentication and authorization flaws, insecure data handling, dependency vulnerabilities.

## Best practices
Run `/security-review` before committing significant changes. Configure the action for every repository with production code. Tune filtering rules to your codebase. `claude update` updates Claude Code manually.
