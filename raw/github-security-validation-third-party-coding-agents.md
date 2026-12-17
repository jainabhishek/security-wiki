# Security validation for third-party coding agents — GitHub Changelog (raw capture)

> Source: https://github.blog/changelog/2026-06-09-security-validation-for-third-party-coding-agents/
> Publisher: GitHub Changelog · Date: 2026-06-09 (label: Improvement, 1 minute read)
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200; whole post read; condensed paraphrase).

- Security validation for third-party coding agents is generally available. GitHub supports third-party coding agents, including Claude and OpenAI Codex, that work inside repositories to implement features, fix bugs, and add tests. Code from these agents now gets the same automatic security validation that GitHub Copilot cloud agent already had.
- What runs when a third-party agent writes code in a repository: CodeQL analysis for vulnerabilities; a check of newly introduced dependencies against the GitHub Advisory Database; GitHub secret scanning for API keys and tokens. If problems are found, the agent tries to fix them before it finalizes the pull request.
- GitHub states that since it released automatic validation for Copilot cloud agent (2025-10-28), it has "proactively prevented hundreds of potential security leaks and vulnerabilities".
- On by default. It follows the repository's Copilot settings for which validation tools to use. If security validation is already enabled for Copilot cloud agent, third-party agents get the same. It does not need a GitHub Advanced Security license.
- Links named: "Risks and mitigations for GitHub Copilot cloud agent"; "Configuring agent settings" (enabling or disabling the built-in code quality and security validation tools).
