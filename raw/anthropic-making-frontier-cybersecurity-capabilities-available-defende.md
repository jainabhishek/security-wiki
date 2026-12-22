# Making frontier cybersecurity capabilities available to defenders — Anthropic (raw capture)

> Source: https://www.anthropic.com/news/claude-code-security
> Publisher: Anthropic · Date: 2026-02-20
> Captured: 2026-12-16 via `tools/fetch_text.py` (condensed paraphrase). Read in full.

- Anthropic announces Claude Code Security, built into Claude Code on the web, as a limited research preview. It scans codebases for vulnerabilities and suggests targeted patches for human review. Open to Enterprise and Team customers, with expedited free access for open-source maintainers.
- Argument: rule-based static analysis finds known patterns (exposed passwords, outdated encryption) but often misses business-logic flaws and broken access control. Claude Code Security instead reads and reasons about code like a human researcher: how components interact and how data moves.
- Verification: each finding goes through a multi-stage process. Claude re-examines the result to prove or disprove it and filter false positives. Each finding gets a severity rating and a confidence rating.
- Findings appear in a dashboard. Nothing is applied without human approval.
- Background: Anthropic's Frontier Red Team entered CTF events and worked with Pacific Northwest National Laboratory. Using Claude Opus 4.6, it found over 500 vulnerabilities in production open-source code, some undetected for decades. Triage and disclosure with maintainers were in progress.
- Anthropic says it uses Claude to review its own code.
- Anthropic expects a large share of the world's code to be scanned by AI soon, and warns attackers will use AI too.
- Related article listed: "Discovering and exploiting vulnerabilities in critical, real-world software with Claude" (Frontier Red Team, 2026-10-27).
