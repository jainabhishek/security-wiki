# AI patches (beta) — OSS-Fuzz documentation (raw capture)

> Source: https://google.github.io/oss-fuzz/ai-patches-beta/
> Publisher: OSS-Fuzz (Google) · Date: undated (docs page; read 2026-12-16)
> Captured: 2026-12-16 via `python3 -I tools/fetch_text.py` (HTTP 200, full text read; condensed paraphrase). The manifest says WebFetch; fetch_text.py worked.

## What it is

- For certain classes of vulnerabilities, OSS-Fuzz now sends AI-proposed patches along with bug reports. CodeMender, a Google DeepMind AI coding security agent, generates them.
- Reason given: maintainers are overwhelmed by AI-generated submissions. They need secure fixes that do not need intensive review to validate. Ready-made patches cut time to a viable fix.

## Scope of the beta

A project gets a patch only if all four hold:
- The project is already onboarded to OSS-Fuzz.
- The project's submission policy does not prohibit AI-generated submissions.
- The bug relates to memory safety in a C or C++ project.
- OSS-Fuzz found a reproducible vulnerability.

## How it works

- OSS-Fuzz gives crash details and source context to CodeMender. The agent analyzes the flaw, makes several patch attempts, and promotes the best candidate.

## Patch quality steps

- OSS-Fuzz checks the repository's guidelines first. If the project restricts AI code, it withholds submissions.
- It tests every fix in an isolated environment: the fix must compile cleanly and resolve the crash.
- Temporary during the beta: Google engineers called "patch shepherds" review proposed patches personally.
- Patch shepherd duties: review candidate patch sets and choose one; contact maintainers to include patches and land fixes; gather maintainer feedback on reports, patches, and supporting content.

## Sign-up and opt-out

- Onboarded projects need no action. Patches arrive with bugs in scope.
- Opt out by updating the submission policy to prohibit AI-generated submissions, or use the `disable_remediation` setting (new-project guide).
- Projects not onboarded follow the "accepting new projects" guidance.

## Reviewing AI patches

- Google recommends the same rigor as for any proposed submission. The OSS-Fuzz bug-fixing guidance now covers AI-proposed patches when you prioritize bugs.
- Feedback goes through the disclosure channel and the OSS-Fuzz Buganizer issue, or an OSS-Fuzz GitHub issue.
