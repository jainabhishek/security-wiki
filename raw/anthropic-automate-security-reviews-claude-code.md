# Automate security reviews with Claude Code — Anthropic (raw capture)

> Source: https://claude.com/resources/articles/automate-security-reviews-with-claude-code
> Publisher: Anthropic (claude.com) · Date: 2025-08-06
> Captured: 2026-12-16 via `tools/fetch_text.py` (condensed paraphrase). Read in full.

- Anthropic introduces the `/security-review` command and a GitHub Actions integration for Claude Code.
- `/security-review` runs from the terminal before a commit. It uses a security-focused prompt for: SQL injection, XSS, authentication and authorization flaws, insecure data handling, and dependency vulnerabilities. Claude can then fix each finding.
- The GitHub action runs on every new pull request, reviews the change, filters false positives and known issues with customizable rules, and posts inline comments with fix advice. It fits into existing CI/CD.
- Anthropic reports using both on its own code, including Claude Code. Two examples it gives: (1) an internal tool starting a local HTTP server had a remote code execution flaw reachable by DNS rebinding, fixed before merge; (2) a credential-management proxy was flagged as vulnerable to SSRF and fixed.
- Both features are available to all Claude Code users. Update Claude Code, then run `/security-review`. Install docs: github.com/anthropics/claude-code-security-review.
