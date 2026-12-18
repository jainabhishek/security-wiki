---
title: Static analysis
type: concept
created: 2026-12-16
updated: 2026-12-16
tags: [static-analysis, sast, code-scanning, taint-analysis, ci]
---

# Static analysis

> Static analysis (SAST, code scanning) reads source code without running it and reports patterns that match known weakness classes, such as untrusted data that reaches a dangerous call.

## Definition

A static analyzer checks code against rules. A common rule type names a source (untrusted input) and a sink (a dangerous operation). The tool reports every path from source to sink and shows the trace ([[engineering-zoncolan-static-analysis-prevent-security-issues]]).

Three kinds of tool appear in the sources:

- **Rule-based scanners.** Examples are CodeQL, Semgrep-style rules, Meta's Zoncolan (Hack) and Pysa (Python). Meta describes the last two as tools that track data flow from sources to sinks ([[engineering-protecting-user-data-through-source-code-analysis]]).
- **Model checkers and abstract interpreters.** CBMC checks C and C++ up to a loop bound. Kani does the same for Rust. Frama-C Eva uses abstract interpretation to show that some undefined behavior cannot happen ([[cbmc-bounded-model-checking-software]], [[kani-rust-verifier]], [[frama-c-documentation]]).
- **AI code review.** A language model reads the code, reasons about it, and reports findings. Anthropic says rule-based analysis misses context-dependent flaws such as business-logic bugs and broken access control, and that its AI tool reasons over the codebase instead ([[anthropic-making-frontier-cybersecurity-capabilities-available-defende]]). Nobody outside the vendor has measured that claim.

This page uses "static analysis" for all three. It says which kind each fact concerns.

## Why it matters

Static analysis is the cheapest check that runs on every change, and it points at the exact line. It addresses the weakness classes that cause most known exploited bugs.

- The 2026 CWE Top 25 lists cross-site scripting (CWE-79) first and OS command injection (CWE-78) second. It scores weaknesses with CISA KEV counts and EPSS, and it analyzes 81,550 CVE Records ([[mitre-2026-cwe-top-25-key-insights]]). Rules for injection, path traversal (CWE-22), and deserialization (CWE-502) map to this list ([[mitre-2026-cwe-top-25-most-dangerous-software]]).
- NIST lists static analysis in its minimum set of developer verification activities. The same set includes a hardcoded-secrets check, fuzzing, and at least 80% statement coverage ([[nist-guidelines-minimum-standards-developer-verification-software]]).
- Meta reports that in 2018 Zoncolan helped find and triage over 1,100 issues rated "significant" or higher. It reports that 46% went straight to code authors, 33% went to the security on-call before landing, and 21% were reported after landing ([[engineering-zoncolan-static-analysis-prevent-security-issues]]).
- AI-written code needs the same checks. In 2021, about 40% of 1,689 Copilot programs were vulnerable by CodeQL and manual review ([[arxiv-asleep-keyboard-assessing-security-github-copilot-s]]). A 2026 preprint of AI-labeled code in public repositories found CodeQL alerts per thousand lines at 10.04 for AI code and 13.56 for human code. It also found the result flips by language ([[arxiv-large-scale-comprehensive-measurement-ai-generated-code]]).
- Static analysis has limits. Google reports that its PageBreak agent found only 2 XSS bugs across hundreds of applications built on its high-assurance web frameworks. That shows a safe framework removes a class that a scanner would otherwise hunt ([[google-agentic-hacks-real-proofs-inside-google-s]]).

## What to do

1. **Turn on CodeQL default setup, including GitHub Actions scanning, on every repository, and make it a required check on pull requests.** GitHub's reference page recommends this setup together with the OpenSSF Scorecard action ([[github-secure-use-reference]]). GitHub's research post on workflow injection says CodeQL for Actions flags the `${{ github.event.* }}` patterns ([[github-keeping-github-actions-workflows-secure-part-2]]).
2. **Write rules from your own past bugs.** Turn each root cause into a source-and-sink rule. Include the full trace in the alert. Have a security engineer read the first results before you make a new rule blocking ([[engineering-zoncolan-static-analysis-prevent-security-issues]]).
3. **Check that rules exist for the top weakness classes.** Start with CWE-79, 78, 89, 94, 22, 502, 918, and 434 ([[mitre-2026-cwe-top-25-most-dangerous-software]]). Add an authorization test for each route that changes data, because static rules find missing checks poorly ([[mitre-2026-cwe-top-25-key-insights]]).
4. **Remove a class of bug with a safe wrapper and a rule.** Add a wrapper for the risky API, then add a lint rule that flags direct use and names the wrapper. Meta uses this pattern for Android intent launches and Google uses it for SQL and HTML output ([[engineering-ai-transforming-adoption-secure-default-mobile-frameworks]], [[google-secure-design-google]]).
5. **Run two scan modes.** Scan changed files on each pull request. Scan the whole codebase on a schedule ([[engineering-zoncolan-static-analysis-prevent-security-issues]]).
6. **Track alerts as work items with an owner and a due date.** Measure the share resolved on time. Microsoft reports 92% on-time resolution in CodeQL pilots, with no baseline or method ([[microsoft-evolving-microsoft-security-development-lifecycle-continuous]]).
7. **Keep your own SAST as a merge gate for AI-written code.** GitHub runs CodeQL, a dependency check, and secret scanning on third-party coding agents. It still tells you to keep your own required checks, because the agent's self-fix step is not a gate ([[github-security-validation-third-party-coding-agents]]). Add exploit-style tests for AI-written backends ([[arxiv-baxbench-can-llms-generate-correct-secure-backends]]).
8. **Export AI scanner results as SARIF and upload them to code scanning.** Triage then happens in one place ([[anthropic-scan-codebase-vulnerabilities]], [[openai-codex-security-github-action-readme]]).
9. **Add an AI reviewer beside SAST, and require proof.** Ask each AI finding for a failing test, a sanitizer crash, or a payload that ran ([[microsoft-defense-ai-speed-microsoft-s-new-multi]], [[google-agentic-hacks-real-proofs-inside-google-s]]). Start the CI job as report-only. Set a failure threshold after a few weeks ([[openai-codex-security-github-action-readme]]).
10. **Harden the AI review job.** Run it only on trusted pull requests, give it `contents: read` and `pull-requests: write`, and pin the action to a commit SHA. The Anthropic action's README says it is "not hardened against prompt injection" ([[anthropic-claude-code-security-review]]).
11. **Use an LLM to triage alerts that always get the same false-positive reasons.** GitHub Security Lab writes each reason as a task with a fixed output. It reports about 30 real vulnerabilities found since August 2025 from triaged CodeQL alerts ([[github-ai-supported-vulnerability-triage-github-security-lab]]).
12. **If your team uses Claude Code, enable the `security-guidance` plugin and add your own rules.** The plugin never blocks a write or a commit. Back every rule that must never fail with a pre-commit hook or a required CI check ([[anthropic-catch-security-issues-as-claude-writes-code]]).
13. **For small, critical C, C++, or Rust code, add bounded model checking in CI.** Use CBMC or Kani. AWS ran CBMC proofs on pull requests with a median harness time of 88 seconds ([[aws-code-level-model-checking-software-development-workflow]]). Treat "out of resources" as "not proved" ([[kani-rust-verifier]]).

## Evidence

- `standard`: NIST lists static analysis in its minimum set. The 2026 CWE Top 25 ranks weaknesses ([[nist-guidelines-minimum-standards-developer-verification-software]], [[mitre-2026-cwe-top-25-key-insights]]).
- `peer-reviewed`: the Copilot study (IEEE S&P 2022) and the AWS CBMC paper. The Copilot data come from August 2021 and are a baseline, not a measure of current assistants ([[arxiv-asleep-keyboard-assessing-security-github-copilot-s]], [[aws-code-level-model-checking-software-development-workflow]]).
- `preprint`: the 2026 measurement of AI-written code ([[arxiv-large-scale-comprehensive-measurement-ai-generated-code]]).
- `vendor-claim`: the Zoncolan numbers (data from 2018), Microsoft's 92%, and every claim that AI review beats rule-based SAST ([[engineering-zoncolan-static-analysis-prevent-security-issues]], [[anthropic-making-frontier-cybersecurity-capabilities-available-defende]]). The Anthropic review action's README states "lower false positives" than SAST and gives no figures ([[anthropic-claude-code-security-review]]).
- `vendor-measured`: Meta's LlamaFirewall paper reports that CodeShield caught 79 percent of insecure code in Meta's test ([[arxiv-llamafirewall-open-source-guardrail-system-building-secure]]).
- `docs`: GitHub, Anthropic, and OpenAI documents describe how products behave. They report no detection rates ([[github-security-validation-third-party-coding-agents]], [[openai-codex-security-review-sdlc]]).

## Tools and standards

- [[codeql]], [[github]], [[openssf-scorecard]]
- [[codex-security]], [[claude-security]], [[claude-code]], [[codemender]], [[llamafirewall]]
- [[cbmc]], [[kani]], [[frama-c]]
- [[meta]], [[google]], [[microsoft]]
- [[cwe-top-25]], [[owasp-top-10]], [[nist-ssdf]]

## Related concepts

- [[secure-code-review]] — humans read what tools cannot judge (business logic, authorization). OWASP says to run tools first and use their output to direct the review ([[owasp-secure-code-review-cheat-sheet]]).
- [[secure-coding]] — rules and safe wrappers that remove the classes scanners look for.
- [[fuzzing]] — Meta picks static analysis only for the classes that suit it and sends other classes to fuzzing ([[engineering-zoncolan-static-analysis-prevent-security-issues]]).
- [[ai-vulnerability-discovery]] — AI scanners that must prove each finding.
- [[ai-patching]] — AI fixes for scanner alerts, such as GitHub's agentic autofix ([[github-agentic-autofix-code-scanning-alerts-public-preview]]).
- [[ai-generated-code-risks]] — why AI-written code needs the same scans.
- [[ci-cd-security]] — the scan job is part of the pipeline you must also protect.
- [[formal-verification]] — model checkers and Frama-C sit between scanning and proof.

## Contradictions / open questions

- **AI review versus rule-based SAST.** Anthropic says rule-based SAST misses business-logic and access-control flaws that its tool finds (2026-02-20, `vendor-claim`, [[anthropic-making-frontier-cybersecurity-capabilities-available-defende]]). OpenAI documents Codex Security as an addition to scanners you already run, not a replacement (2026-08-21, [[openai-scaling-cyber-defenders-daybreak]]). Neither source gives a head-to-head measurement. Anthropic's own plugin docs say the review model can miss issues ([[anthropic-catch-security-issues-as-claude-writes-code]]).
- **Does AI-written code have more bugs?** The 2021 Copilot study found about 40% vulnerable programs ([[arxiv-asleep-keyboard-assessing-security-github-copilot-s]]). A 2022 user study of 33 people with an assistant found more insecure solutions on four tasks ([[arxiv-do-users-write-more-insecure-code-ai]]). The 2026 repository measurement found fewer CodeQL alerts per thousand lines in AI code (10.04 against 13.56), with a reversal in C, and says its result contrasts with lab studies ([[arxiv-large-scale-comprehensive-measurement-ai-generated-code]]). The studies test different models, years, and methods. No source resolves the gap.
- **Fuzzing, static analysis, or agent review for logic bugs.** Anthropic reports that agentic review found logic bugs on a 21-bug benchmark while LLM-written fuzzing asserts and symbolic execution found nothing without hints (2026-12-02, [[anthropic-finding-logic-bugs-without-general-purpose-bug]]). Meta's 2019 view sends classes that suit neither to a separate detector ([[engineering-zoncolan-static-analysis-prevent-security-issues]]). The benchmark is small and the vendor ran it.
- **CodeShield coverage.** Meta's CodeShield README says 7 languages and over 50 CWEs. The LlamaFirewall docs say 8 languages. Both are Meta claims for different deployments ([[meta-codeshield-purple-llama]], [[meta-llama-llamafirewall-documentation]]).
- **Gap in the wiki.** No captured source documents CodeQL or Semgrep themselves. Claims about their rule sets come from the pages above, not from the tools' own documents.

## Appears in

- [[engineering-zoncolan-static-analysis-prevent-security-issues]]
- [[engineering-protecting-user-data-through-source-code-analysis]]
- [[engineering-ai-transforming-adoption-secure-default-mobile-frameworks]]
- [[engineering-catching-bugs-before-they-land-jittesting-s]]
- [[engineering-llms-key-mutation-testing-better-compliance]]
- [[engineering-exploring-ai-assisted-privacy-vulnerability-discovery]]
- [[anthropic-catch-security-issues-as-claude-writes-code]]
- [[anthropic-claude-code-security-review]]
- [[anthropic-defending-code-reference-harness]]
- [[anthropic-llms-secure-source-code]]
- [[anthropic-scan-codebase-vulnerabilities]]
- [[anthropic-making-frontier-cybersecurity-capabilities-available-defende]]
- [[anthropic-llm-discovered-0-days]]
- [[anthropic-finding-logic-bugs-without-general-purpose-bug]]
- [[anthropic-discovering-exploiting-vulnerabilities-critical-real-world-s]]
- [[openai-codex-security-github-action-readme]]
- [[openai-codex-security-now-research-preview]]
- [[openai-codex-security-review-sdlc]]
- [[openai-scaling-cyber-defenders-daybreak]]
- [[github-agentic-autofix-code-scanning-alerts-public-preview]]
- [[github-ai-supported-vulnerability-triage-github-security-lab]]
- [[github-keeping-github-actions-workflows-secure-part-2]]
- [[github-secure-use-reference]]
- [[github-security-validation-third-party-coding-agents]]
- [[google-agentic-hacks-real-proofs-inside-google-s]]
- [[google-secure-design-google]]
- [[google-secure-design-google-s-perspective-memory-safety]]
- [[google-stronger-every-update-re-making-chrome-web]]
- [[deepmind-introducing-codemender-ai-agent-code-security]]
- [[microsoft-defense-ai-speed-microsoft-s-new-multi]]
- [[microsoft-evolving-microsoft-security-development-lifecycle-continuous]]
- [[meta-codeshield-purple-llama]]
- [[meta-llama-llamafirewall-documentation]]
- [[meta-code-proof-everybody]]
- [[arxiv-llamafirewall-open-source-guardrail-system-building-secure]]
- [[arxiv-asleep-keyboard-assessing-security-github-copilot-s]]
- [[arxiv-do-users-write-more-insecure-code-ai]]
- [[arxiv-large-scale-comprehensive-measurement-ai-generated-code]]
- [[arxiv-baxbench-can-llms-generate-correct-secure-backends]]
- [[arxiv-model-context-protocol-first-glance-studying-security]]
- [[arxiv-atlantis-ai-driven-threat-localization-analysis-triage]]
- [[arxiv-sok-darpa-s-ai-cyber-challenge-competition]]
- [[arxiv-charon-analysis-framework-rust]]
- [[aws-code-level-model-checking-software-development-workflow]]
- [[aws-project-c2-product-page]]
- [[cbmc-bounded-model-checking-software]]
- [[kani-rust-verifier]]
- [[frama-c-documentation]]
- [[cisa-case-memory-safe-roadmaps]]
- [[mitre-2026-cwe-top-25-key-insights]]
- [[mitre-2026-cwe-top-25-most-dangerous-software]]
- [[nist-guidelines-minimum-standards-developer-verification-software]]
- [[nist-sp-800-204c-implementation-devsecops-microservices-based]]
- [[openssf-concise-guide-evaluating-open-source-software]]
- [[owasp-secure-code-review-cheat-sheet]]
- [[owasp-software-supply-chain-security-cheat-sheet]]
- [[scorecard-openssf-scorecard]]
- [[project-zero-fuzzers-ai-comparing-fuzzilli-bigsleep-javascript-engines]]
