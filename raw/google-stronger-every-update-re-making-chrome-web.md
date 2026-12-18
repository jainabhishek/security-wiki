# Stronger with every update: How we're making Chrome and the web safer in the AI Era — Google (raw capture)

> Source: https://blog.google/security/chrome-stronger-with-every-update/
> Publisher: Google (Chrome Security Team) · Date: 2026-07-30
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200; whole page read). Condensed paraphrase.

## Introduction (no heading)

- Chrome Security says LLMs now find bugs beyond human scale. Goal: deploy AI models at scale to find and fix hundreds of bugs, faster than before.

## The Life of A Bug

- Five steps: found, triaged, fixed, new Chrome release with the fix, Chrome restarted and the update applied. Chrome wants each step as fast as possible.

## Finding vulnerabilities

- History: 2023 LLMs to raise fuzzing coverage; 2024 Naptime with Project Zero; 2025 Big Sleep with DeepMind and Project Zero (found bugs in V8 and the graphics stack).
- Early 2026: a Gemini-based agent harness across the Chrome codebase. One find was a sandbox escape (crbug 487383169) that let a compromised renderer trick the browser into reading local files. The bug had lived more than 13 years.
- Harness improvements: model interoperability (open-weights and proprietary models); a knowledge base of all earlier Chrome CVEs plus the full Git history; `SECURITY.md` files from developers that describe trust boundaries and the threat model; a "critic" agent with separate context that reads those files; repeated runs over the codebase to cover model non-determinism.
- Guardrails: the AI reads source code at rest on locked-down machines without general internet access; a dedicated setup intercepts network requests with allowlists by initiating app and destination; models never run in unrestricted mode; subagents cannot change the local system or read files outside designated source directories.
- Fuzzing still matters for bugs that come from long-range interactions between distant parts of the code.
- Vulnerability Reward Program (VRP): in early 2026 reports rose in every category. By March 2026 Chrome had more reports than in all of 2025. Chrome changed the VRP to favor reports that add to internal findings and that its automated pipelines can ingest.

## Triaging vulnerabilities

- Manual triage took 5 to 30 or more minutes per report. Chrome now blends rules and AI in four phases: filter noise (spam, duplicates, intake criteria); reproduce (test the proof of concept on the affected OS and browser versions, attach stack traces); enrich (when the bug was introduced, severity from the Chromium severity guidelines); assign (route to the component and human owner).
- Developers can change a severity rating. Chrome estimates the process saves hundreds of developer hours per month.

## Fixing vulnerabilities

- Multi-agent workflow: a fixing agent returns several candidate fixes; a critic agent picks the best and produces review artifacts; the two loop like a code review for style and conventions; test-writing agents write tests that run across supported platforms before a developer reviews.
- LLMs now generate candidate fixes for most vulnerabilities. Chrome 149 and 150 together fixed 1072 security bugs, more than the 23 earlier milestones combined.
- Big Sleep and CodeMender run in Chrome's CI every 24 hours across all CLs. In May 2026 they blocked over 20 vulnerabilities from reaching production, including a critical S1+ issue.

## Releasing fixes

- "Patch gap": once a fix is public in the open-source tree, attackers can reverse it (N-day attacks) while it takes weeks to reach Stable.
- Fixes merge from the main tree into the active stable branch by severity. Chrome is moving to a two-week major milestone cadence with weekly security updates, and is piloting two security releases per week.
- Every security bug that reaches Stable is publicly disclosed. Chrome is automating release notes and CVE descriptions.

## Applying updates

- Triage, fix, test, and release take 1 to 2 days; waiting for a user restart can be longer.
- Chrome is working on dynamic patching (replace renderer and GPU child processes without a full restart), better session restore, and auto-restart at quiet moments. Chrome 150 auto-restarts on macOS when it has a pending update and no windows open.
- Enterprise advice: set the `RelaunchNotification` policy; use the Chrome Extended Stable Channel for sensitive environments; use Chrome Enterprise Core or Premium to track fleet versions.

## Prevention is better than cure

- Memory safety, C++: expand MiraclePtr to Skia, ANGLE, Dawn, C++ iterators, and `std::` containers; deploy MiracleObject (aim: neutralize up to 90% of use-after-free bugs on the GPU main thread, at a runtime cost); "spanification" to `std::span` (97% of first-party Chrome code compiles with strict unsafe-buffer warnings); checked math for allocation sizes; heap partitioning that separates pointer-containing types.
- Chrome expects runtime mitigations to reach diminishing returns within a few years. Long term: Rust (a central Rust SDK for Chromium APIs; Rust for bug-dense code such as parsers, image codecs, font stacks; Rust for modular code in high-privilege processes without sandbox cost). It also explores a top-level UI in HTML, CSS, and TypeScript.
- Pre-submit: AI models scan diffs in CI and the commit queue (CQ). They suggest spanification fixes, flag dangling pointers, enforce numeric safety, and use semantic analysis to catch "latent" issues where an unrelated change makes safe code unsafe.

## Securing the internet

- Google joined others in donating $12.5M to Alpha-Omega. Google is a founding member of Akrites.
- Chrome has more than 2,300 third-party dependencies (V8, BoringSSL, Skia, ANGLE, Dawn); about 1,700 ship to users. Scanning pipelines ingest NVD, OSV, and Google feeds.
- In 2026 Chrome began moving all third-party dependencies to automated update pipelines that roll to the latest upstream, with safety signals from GOSSIP.

## Moving forward

- More bugs found and fixed is not a sign of failure. Shipping fixes and applying updates faster than attackers can exploit remains the other half.
