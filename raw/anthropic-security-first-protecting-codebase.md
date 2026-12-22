# Security first: protecting your codebase — Anthropic (Scaling agentic coding guide, chapter 6) (raw capture)

> Source: https://claude.com/resources/guides/scaling-agentic-coding-across-your-organization/security-first-protecting-your-codebase
> Publisher: Anthropic (claude.com) · Date: 2026-11-20 (manifest date; the page itself shows no date)
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200; whole page read; condensed paraphrase). The page links to an "enterprise guide to securing coding agents" (chapters 2 and 5); those were not read.

## Framing

- Chapter 06 of a guide on scaling agentic coding. It says security is foundational. In agentic coding, security review must be designed in from day one, not left to the end.
- Anthropic recommends using Claude Code alongside the team's existing security tools, not in place of them.

## Practices

- Policy-as-code in `CLAUDE.md`: write explicit rules Claude Code can read, such as "All database queries must use parameterized statements", "API endpoints require authentication middleware", "No hardcoded secrets in configuration files".
- Security review automation: a `/security-review` command runs ad-hoc analysis in the terminal before commit. It uses a security-focused prompt that checks SQL injection, XSS, authentication and authorization flaws, insecure data handling, and dependency vulnerabilities. A custom slash command can also audit GitHub Actions workflows against policies in `CLAUDE.md`.
- Security pattern libraries: keep approved, tested patterns (for example for authentication) for Claude Code to follow instead of improvising.
- Automated remediation: have Claude Code propose specific fixes with each finding.
- Enterprise permissions: admins push configuration and permitted MCP tools to all users through enterprise managed policy settings. They take precedence over user and project settings.

## MCP server management

- Not all MCP integrations meet enterprise security standards. Practices: a security-first evaluation before approval (data handling, API security, access controls, vendor posture) with a standard rubric covering code access, data transmission, third-party dependencies; an internal curated "app store" of pre-approved MCP servers with assessments and approved uses (to prevent shadow IT); sandboxed testing of new servers while watching data flow and API calls; quarterly audits with deprecation plans.

## Code review evolution

- Use agentic tools as security reviewers: multi-layered analysis (static analysis, architecture review, policy compliance); stack-aware detection; require a specific tested alternative with each finding (example: use `httpOnly` and `secure` flags with `SameSite=Strict`); track security debt (outdated dependencies, deprecated practices, missing controls); explain issues in developer-friendly terms.
