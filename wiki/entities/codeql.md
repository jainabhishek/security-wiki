---
title: CodeQL
type: entity
subtype: product
created: 2026-12-16
updated: 2026-12-16
tags: [github, static-analysis, code-scanning, sast]
---

# CodeQL

> GitHub's static analysis engine. It runs as code scanning on repositories and workflows, and it is the check that many AI tools reuse.

## Overview

CodeQL finds vulnerability patterns in code by running queries. GitHub offers it as code scanning, with a workflow template and a default setup ([[github-secure-use-reference]]). The sources used here do not state a current CodeQL version or release date.

CodeQL also checks GitHub Actions workflows. GitHub says it finds patterns such as untrusted checkout in a privileged context and code injection ([[github-ai-supported-vulnerability-triage-github-security-lab]], [[github-keeping-github-actions-workflows-secure-part-1]]). The GitHub post from 2021 notes that CodeQL for GitHub Actions entered public preview on 2024-12-17 ([[github-keeping-github-actions-workflows-secure-part-1]]).

## Key facts

- GitHub's secure-use reference tells you to enable CodeQL scanning of workflows with the default setup, and to use the Scorecard action, which reports through code scanning ([[github-secure-use-reference]]).
- A repository ruleset can require code scanning results. It blocks a merge on an alert of a set severity, on an unfinished analysis, or when a required tool is not set up ([[github-rulesets]]).
- GitHub runs CodeQL, a dependency check, and secret scanning on code from third-party coding agents. The check is on by default and needs no GitHub Advanced Security license ([[github-security-validation-third-party-coding-agents]]).
- Agentic autofix (public preview) lets you assign any code scanning alert to Copilot. Copilot proposes a fix, reruns CodeQL to validate it, and opens a draft pull request. It works with CodeQL and third-party alerts ([[github-agentic-autofix-code-scanning-alerts-public-preview]]).
- GitHub Security Lab (`vendor-claim`) used LLMs to triage CodeQL alerts. It reports about 30 real vulnerabilities since August 2025. The model got only file-fetch and search tools ([[github-ai-supported-vulnerability-triage-github-security-lab]]).
- Microsoft reports (`vendor-claim`) from CodeQL pilots that 92% of action items were resolved on time and that onboarding rose 77% among pilot services. The post gives no baseline or sample size ([[microsoft-evolving-microsoft-security-development-lifecycle-continuous]]).
- OpenSSF Scorecard rates the SAST check, with CodeQL as an example, at Medium risk ([[scorecard-openssf-scorecard]]).
- Research uses CodeQL as the checker. A study of GitHub Copilot used CodeQL plus manual review and counted a program vulnerable only when it definitely held the weakness ([[arxiv-asleep-keyboard-assessing-security-github-copilot-s]]). A 2026 preprint found 10.04 CodeQL alerts per thousand lines in AI code and 13.56 in matched human code ([[arxiv-large-scale-comprehensive-measurement-ai-generated-code]]).
- The AI scanners [[codex-security]] and [[claude-security]] write SARIF that sits next to CodeQL results. Both vendors say to keep the deterministic scanner ([[openai-codex-security-github-action-readme]], [[anthropic-scan-codebase-vulnerabilities]]).
- Teams in AIxCC used CodeQL for sink detection in one Java system ([[arxiv-atlantis-ai-driven-threat-localization-analysis-triage]]).

## Relationships

- Concepts: [[static-analysis]], [[secure-code-review]], [[ci-cd-security]], [[ai-patching]], [[ai-generated-code-risks]].
- Companions on GitHub: [[dependabot]] and [[openssf-scorecard]].
- Compared with fuzzing in [[oss-fuzz]]: CodeQL needs no running target, and fuzzing needs a harness.

## Appears in

- [[github-secure-use-reference]]
- [[github-rulesets]]
- [[github-security-validation-third-party-coding-agents]]
- [[github-agentic-autofix-code-scanning-alerts-public-preview]]
- [[github-ai-supported-vulnerability-triage-github-security-lab]]
- [[github-keeping-github-actions-workflows-secure-part-1]]
- [[github-keeping-github-actions-workflows-secure-part-2]]
- [[microsoft-evolving-microsoft-security-development-lifecycle-continuous]]
- [[scorecard-openssf-scorecard]]
- [[arxiv-asleep-keyboard-assessing-security-github-copilot-s]]
- [[arxiv-large-scale-comprehensive-measurement-ai-generated-code]]
- [[arxiv-atlantis-ai-driven-threat-localization-analysis-triage]]
- [[microsoft-protecting-against-indirect-prompt-injection-attacks-mcp]]
- [[openai-codex-security-github-action-readme]]
- [[anthropic-scan-codebase-vulnerabilities]]

## Contradictions / open questions

- AI-code security: the 2026 measurement found fewer CodeQL alerts per thousand lines in AI code than in human code. The 2021 Copilot study found many vulnerable suggestions ([[arxiv-asleep-keyboard-assessing-security-github-copilot-s]], 2021-08-20). The studies differ in tool version, model, and method. CodeQL limits are a stated threat to validity in both.
- Patch validation: GitHub validates a fix by rerunning CodeQL on the original alert. PatchBench reports that checks based only on the original failure inflate success 1.83x ([[arxiv-patchbench-evaluating-ai-agents-vulnerability-patching]]). The sources do not test CodeQL-based validation against that result.
- The sources give no CodeQL detection rates or false-positive rates.
