---
title: Codex Security
type: entity
subtype: product
created: 2026-12-16
updated: 2026-12-16
tags: [openai, ai-security-agent, vulnerability-discovery, patching]
---

# Codex Security

> OpenAI's agent that builds a threat model for a repository, finds and validates vulnerabilities, and proposes patches. It began as Aardvark.

## Overview

Codex Security works in three steps. It builds an editable threat model of the repository. It finds vulnerabilities and tests them in a sandbox. It proposes patches ([[openai-codex-security-now-research-preview]]). OpenAI announced the tool as Aardvark on 2025-10-30 and renamed it Codex Security on 2026-03-06 ([[openai-introducing-aardvark-openai-s-agentic-security-researcher]]).

Aardvark used model reasoning and tools. It used no fuzzing and no software composition analysis ([[openai-introducing-aardvark-openai-s-agentic-security-researcher]]). Google's [[codemender]] uses fuzzing, so the two designs differ on this point ([[deepmind-introducing-codemender-ai-agent-code-security]]).

You can run it four ways: the Daybreak Defense Factory web app, the Codex plugin, a command-line tool (`cs`), and a TypeScript SDK ([[openai-codex-security]], [[openai-github-openai-codex-security]]). A GitHub Action runs it in CI ([[openai-codex-security-github-action-readme]]).

## Key facts

- Beta numbers (`vendor-claim`): OpenAI reports noise down 84% in one repository, over-reported severity down more than 90%, and false positives down more than 50%. The post gives no method ([[openai-codex-security-now-research-preview]]).
- Scale numbers (`vendor-claim`): OpenAI reports more than 1.2 million commits scanned in 30 days, with 792 critical and 10,561 high findings ([[openai-codex-security-now-research-preview]]). A later post reports more than 30 million commits in more than 30,000 codebases ([[openai-daybreak-tools-securing-every-organization-world]]).
- Aardvark reached 92% recall on "golden" repositories (`vendor-claim`, no method shown) ([[openai-introducing-aardvark-openai-s-agentic-security-researcher]]).
- Open source: OpenAI lists 14 CVEs found with the tool ([[openai-codex-security-now-research-preview]]).
- Pull request Security Review reports High and Critical findings by default on automatic runs. A manual run (`@codex security review`) reports Medium and above ([[openai-codex-security]]).
- Findings posted to a pull request inherit GitHub visibility. A public repository shows them publicly ([[openai-codex-security]]).
- The Action defaults to model `gpt-5.6-sol` and is report-only until you set `fail-on-severity` ([[openai-codex-security-github-action-readme]]).
- The Action README says a finished scan "does not certify" that it found every vulnerability ([[openai-codex-security-github-action-readme]]).
- Reports can hold source code and credentials. Treat them as sensitive ([[openai-github-openai-codex-security]]).
- OpenAI's Linux kernel study used an analyst workflow "similar to" the plugin and reproduced 1,724 of 2,308 candidates (`vendor-measured`) ([[openai-thousand-fewer-paths-root]]).
- The UK NCSC names Codex Security next to [[codemender]] as an AI tool that scans for and finds vulnerabilities ([[ncsc-why-cyber-defenders-need-be-ready-frontier]]).

## Relationships

- Part of the [[daybreak]] program from OpenAI ([[openai-daybreak-tools-securing-every-organization-world]]).
- Compared with [[codemender]] and [[claude-security]], the Anthropic equivalent.
- Writes SARIF that appears next to [[codeql]] results. The README says to pair it with CodeQL ([[openai-codex-security-github-action-readme]]).
- Imports findings from other scanners and from [[dependabot]] alerts ([[openai-scaling-cyber-defenders-daybreak]]).
- Concepts: [[ai-vulnerability-discovery]], [[ai-patching]], [[threat-modeling]], [[ci-cd-security]].

## Appears in

- [[openai-codex-security]]
- [[openai-codex-security-now-research-preview]]
- [[openai-codex-security-github-action-readme]]
- [[openai-github-openai-codex-security]]
- [[openai-introducing-aardvark-openai-s-agentic-security-researcher]]
- [[openai-daybreak-tools-securing-every-organization-world]]
- [[openai-scaling-cyber-defenders-daybreak]]
- [[openai-thousand-fewer-paths-root]]
- [[ncsc-why-cyber-defenders-need-be-ready-frontier]]

## Contradictions / open questions

- Beta numbers (84%, 90%, 50%, 92% recall) come only from OpenAI and have no stated method. No outside measurement exists in the sources ([[openai-codex-security-now-research-preview]], 2026-03-06).
- Design difference: Aardvark used no fuzzing ([[openai-introducing-aardvark-openai-s-agentic-security-researcher]], 2025-10-30). CodeMender uses fuzzing ([[deepmind-introducing-codemender-ai-agent-code-security]]). The sources do not say whether Codex Security changed this.
