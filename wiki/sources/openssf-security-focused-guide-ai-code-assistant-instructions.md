---
title: Security-Focused Guide for AI Code Assistant Instructions
type: source
created: 2026-12-16
updated: 2026-12-21
author: OpenSSF Best Practices Working Group and AI/ML Working Group
date: 2025-08-01
source_url: https://best.openssf.org/Security-Focused-Guide-for-AI-Code-Assistant-Instructions
source_path: raw/openssf-security-focused-guide-ai-code-assistant-instructions.md
source_id: S201
publisher: OpenSSF Best Practices and AI/ML Working Groups
evidence: community-guide
edition: OpenSSF guide dated 2025-08-01
models: []
as_of:
status:
superseded_by: []
tags: [openssf, ai-code-assistants, instruction-files, secure-coding, claude-md, cursor-rules]
---

# Security-Focused Guide for AI Code Assistant Instructions

> An OpenSSF guide with copy-and-trim instruction lines that tell a code assistant to write more secure code.

## Summary

The guide tells teams to put security rules into the instruction files that AI code assistants read (`CLAUDE.md`, Copilot instructions, Cursor rules, Cline rules, Kiro steering). It lists six main points: the developer stays responsible, normal engineering controls still apply, assume AI code has bugs, give clear security instructions, ask the AI to review its own work (Recursive Criticism and Improvement), and state concerns in detail. It then offers a long sample block that covers input handling, secrets, errors, dependencies, SBOMs, containers, CI/CD, and language-specific rules. The authors say the advice is based on expert opinion and the literature, and they ask for experiments and feedback. The guide reports no test of its own sample instructions. It also advises against a persona prompt that tells the AI to act as a security expert.

## Key points

- Instruction files are the place to put standing security rules. Copy only the lines that apply, because irrelevant lines can cause extra or incorrect code.
- Recursive Criticism and Improvement: ask "Review your previous answer and find problems with your answer", then "Based on the problems you found, improve your answer".
- Supply chain lines: official package manager, pinned versions, no hallucinated packages, SBOM in SPDX or CycloneDX, in-toto attestations, checksum and signature checks, container images pinned by SHA256 digest and verified with `cosign` or `notation`.
- CI/CD lines: secrets in GitHub Secrets, SAST, DAST, and dependency checks in the pipeline, GitHub Actions pinned to a commit SHA.
- Language lines: C and C++ bounds-checked functions and compiler defenses; Rust `unsafe` avoidance; Python `subprocess` with `shell=False` and no `eval` on user input; Go race detector.
- Persona prompts are not recommended in general; some experiments found they hurt.
- The guide cites studies for the problem: BaxBench (about half of correct programs exploitable), ANSSI and BSI guidance, and a 19.7 percent package hallucination rate.

## Practical takeaways

- Add a security section to the repository's `CLAUDE.md`, `AGENTS.md`, `.github/copilot-instructions.md`, or `.cursor/rules`, using only the lines that match your stack.
- Include rules to never write secrets into code, to use parameterized queries, to pin dependencies and GitHub Actions to SHAs, and to use an official package manager.
- Add a review step: after the agent writes code, ask it to critique and fix its own work, then run your normal CI checks (SAST, dependency scan, tests).
- Keep those instruction files under code review, because a changed rule file changes what the agent does. See [[arxiv-ai-my-shell-demystifying-prompt-injection-attacks]].
- Treat the instruction file as a nudge, not a control. Enforce the same rules in CI (secret scanning, SAST, pinned actions).

## Entities

[[openssf]], [[claude-code]], [[github]], [[owasp]], [[owasp-top-10]], [[owasp-asvs]], [[cwe-top-25]].

## Concepts

[[secure-coding]], [[ai-generated-code-risks]], [[agent-configuration-attacks]], [[secrets-management]], [[dependency-management]], [[sbom]], [[signing-and-provenance]], [[ci-cd-security]], [[package-hallucination]].

## Notable claims & data

- No measurement of the sample instructions is given. The guide cites other work for effects.
- Numbers it quotes: 19.7 percent of proposed packages did not exist (Spracklen et al.), about 40 percent of programs vulnerable (ANSSI and BSI), about half of correct programs exploitable (BaxBench).
- Evidence label: community guidance, not a formal standard. The wiki label is `community-guide`.

## Connections

Cites [[usenix-have-package-you-comprehensive-analysis-package-hallucinations]] and [[arxiv-baxbench-can-llms-generate-correct-secure-backends]]. Complements [[ncsc-vibe-coding-spectrum-approach-ai-assisted-software]] (oversight levels) and the OpenSSF and CNCF guide "Securing Open Source in the Age of AI" (S199, not captured) (OpenSSF and CNCF guide for open source).
