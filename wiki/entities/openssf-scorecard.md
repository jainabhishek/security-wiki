---
title: OpenSSF Scorecard
type: entity
subtype: product
created: 2026-12-16
updated: 2026-12-16
tags: [openssf, supply-chain, scoring, open-source]
---

# OpenSSF Scorecard

> An OpenSSF tool that runs automated checks on an open-source project and gives it a score from 0 to 10 for supply chain risk.

## Overview

Scorecard checks open-source projects for supply chain risk. Its page says it guards against malicious maintainers, build system compromises, source code compromises, and malicious packages ([[scorecard-openssf-scorecard]]). Each check returns a score out of 10 and a risk level. The risk level weights the score, and the weighted scores form one aggregate score ([[scorecard-openssf-scorecard]]). The page says Scorecard launched in November 2020. It gives no current version or release date, and it names the project "Scorecard", not "Security Scorecards" ([[scorecard-openssf-scorecard]]).

## Key facts

- There are 18 checks in three groups: holistic practices (9), source risk (5), and build risk (4) ([[scorecard-openssf-scorecard]]).
- Risk levels from the page: Dangerous Workflow is Critical. Vulnerabilities (uses [[osv]]), Dependency Update Tool, Maintained, Binary Artifacts, Branch Protection, Code Review, Token Permissions, and Signed Releases are High. Fuzzing, SAST, Pinned Dependencies, and Packaging are Medium ([[scorecard-openssf-scorecard]]).
- The Fuzzing check names [[oss-fuzz]] as an example. The SAST check names [[codeql]]. The Dependency Update Tool check names [[dependabot]] ([[scorecard-openssf-scorecard]]).
- Run it as a GitHub Action, which scans each change and reports through code scanning. Or run the CLI, which needs a personal access token ([[scorecard-openssf-scorecard]]).
- The Scorecard action checks script injection, token permissions, and pinned actions in workflows ([[github-secure-use-reference]]). GitHub's guide to pwn requests cites the Dangerous-Workflow check ([[github-secure-use-reference]]).
- Open Source Insights shows a Scorecard in its project data: an overall score from 0 to 10 and per-check scores. A negative score means the check failed to run ([[docs-open-source-insights-documentation]]).
- The OpenSSF guide for evaluating open-source software points to deps.dev for the Scorecard score and known vulnerabilities ([[openssf-concise-guide-evaluating-open-source-software]]).
- The OpenSSF guide for developing software tells you to improve your Scorecard score and use the Allstar monitor ([[openssf-concise-guide-developing-more-secure-software]]).
- The OWASP MCP server guide lists Scorecard and OSV under supply chain vigilance ([[owasp-practical-guide-secure-mcp-server-development]]).
- Google says Scorecard covers only one part of the supply chain problem and often shifts work to maintainers. This is the stated motivation for OSS Rebuild ([[google-introducing-oss-rebuild-open-source-rebuilt-last]], `vendor-claim`).

## Relationships

- Concepts: [[software-supply-chain-security]], [[dependency-management]], [[ci-cd-security]].
- Neighbors: [[dependabot]], [[codeql]], [[oss-fuzz]], [[osv]], [[sigstore]].
- Standards: [[nist-sp-800-204d-strategies-integration-software-supply]] is linked from the sources but its captured text does not name Scorecard.

## Appears in

- [[scorecard-openssf-scorecard]]
- [[docs-open-source-insights-documentation]]
- [[github-secure-use-reference]]
- [[google-introducing-oss-rebuild-open-source-rebuilt-last]]
- [[openssf-concise-guide-developing-more-secure-software]]
- [[openssf-concise-guide-evaluating-open-source-software]]
- [[owasp-practical-guide-secure-mcp-server-development]]

## Contradictions / open questions

- Evidence: the sources give the check list and risk levels only. They give no study that links a high Scorecard score to fewer incidents. The page cites a 2021 Synopsys figure (84% of codebases have at least one vulnerability) as a third-party statistic ([[scorecard-openssf-scorecard]]).
- The capture read only the landing page, not the check documentation. Per-check scoring rules are not in the sources.
- Google (2025-07-21) says Scorecard covers one part of the problem ([[google-introducing-oss-rebuild-open-source-rebuilt-last]]). OpenSSF guides (2023-06-14, 2025-03-28) tell you to raise your score and read others' scores ([[openssf-concise-guide-developing-more-secure-software]], [[openssf-concise-guide-evaluating-open-source-software]]). These views are compatible.
