---
title: "Finding and Fixing Software Vulnerabilities Using AI: A Guide for Developers"
type: source
created: 2026-12-16
updated: 2026-12-16
author: David A. Wheeler and OpenSSF contributors
date: 2026
source_url: https://best.openssf.org/Finding-and-Fixing-Vulnerabilities-Using-AI/
source_path: raw/openssf-finding-fixing-software-vulnerabilities-ai-guide-developers.md
source_id: S223
publisher: OpenSSF Best Practices WG and AI/ML WG
evidence: community-guide
edition: undated live guide (cites sources up to late August 2026); basis of Linux Foundation course LFD126
models: []
as_of:
status:
superseded_by: []
tags: [openssf, ai-vulnerability-discovery, sandbox, triage, patching, guide]
---

# Finding and Fixing Software Vulnerabilities Using AI: A Guide for Developers

> An OpenSSF working-group guide that walks a team through the full loop of AI bug finding: prepare, find, validate, triage, fix, verify, release, and harden.

## Summary

The guide gives general principles rather than tool instructions. It argues that AI makes bug finding cheap for attackers, so defenders must use AI too. It then lists steps: write a threat model, sandbox the agent, make CI a trusted verifier, run narrow parallel scans, validate with an independent agent and a proof, triage by reachability, write a test before a fix, and review AI fixes with humans. Many figures are quotes from other sources, which the guide cites.

## Key points

- Prepare first: a threat model kept with the code (`THREAT_MODEL.md`), an `AGENTS.md`, fast CI with negative tests and 90 to 100% coverage, and dependency update automation.
- Sandbox by capability: a container may do for read-only scans; use a VM or microVM when the agent builds, runs, fuzzes, or writes a PoC. Keep `~/.aws`, `~/.ssh`, and `.env` out of reach. Set time, CPU, network, and budget limits.
- Human gate and kill switch: enforce them outside the AI. Give the agent its own account that cannot push to protected branches. On GitHub use stale-approval dismissal, approval of the most recent push, and Code Owners review.
- Find with many narrow agents, then deduplicate by root cause. Separate finding from validation. Use an independent verifier that tries to disprove each finding.
- Define the proof level in advance: crash or sanitizer error, then violated property, then full exploit.
- Fixes: write a failing test first, fix the root cause, then check variants and run the PoC against the patch. Cited studies put AI success on complex fixes at 26.0% (1Password) and about half (PatchBench), for 2026 models.
- Release: shorten the gap between public fix and release, patch all supported versions together, publish advisories.
- Reports from others: require a reproducing input. The guide cites curl ending its bug bounty on 2026-01-31.
- Run AI several times, because output is not deterministic.

## Practical takeaways

- Write a `THREAT_MODEL.md` and an `AGENTS.md` for each repository before you scan. The guide quotes 90% exploitable findings when the threat model was well defined.
- Run AI scanners in a VM or microVM with no home-directory secrets and a cut network. Log every run to a place the agent cannot edit.
- Set GitHub branch rules: dismiss stale approvals, require approval of the most recent push, require Code Owners. Give agents separate accounts that cannot push to `main`.
- Never run an AI agent with secrets or write tokens on pull requests from untrusted contributors. Avoid `pull_request_target` for such jobs.
- Use two agents: one finds, a separate one in a fresh container tries to disprove. Require a PoC or sanitizer crash.
- Triage with reachability, attacker control, and number of preconditions. Keep your own severity thresholds.
- Require a failing test with every fix. Re-run the PoC and variants against the patch. Have a human review each AI patch.
- Check every new dependency in an AI-written fix for existence (package hallucination).
- Publish a `SECURITY.md` that asks for a reproducing input and human-reviewed reports.
- Release security fixes to all supported branches together and ship them fast.

## Entities

[[openssf]], [[anthropic]], [[openai]], [[github]], [[claude-code]], [[codex]], [[owasp]], [[owasp-top-10]], [[owasp-asvs]], [[google]], [[meta]]

## Concepts

[[ai-vulnerability-discovery]], [[ai-patching]], [[agent-sandboxing]], [[agent-permissions-and-approvals]], [[agent-identity-and-credentials]], [[threat-modeling]], [[ci-cd-security]], [[repository-access-control]], [[prompt-injection]], [[package-hallucination]], [[coordinated-vulnerability-disclosure]], [[vulnerability-management]], [[memory-safety]], [[ai-generated-code-risks]], [[secure-code-review]], [[dependency-management]]

## Notable claims & data

- All headline figures are quotes from other sources (Mandiant M-Trends 2026, ZeroDayClock, 1Password, Anthropic, Mozilla). The guide does not produce its own measurements.
- Two sources in the guide disagree on exploitation timing in different years: one gives a mean of 7 days before the patch (2025), another says most exploited bugs in 2025 were weaponized before public disclosure. They use different metrics.
- The 1Password 26.0% figure covers only complex multi-file bugs, and the guide notes critics of the study.
- The guide records that 2026 model incidents (escapes from test environments) are the reason to sandbox.

## Connections

Confirms [[openai-daybreak-tools-securing-every-organization-world]] and [[microsoft-3-lessons-frontier-ai-vulnerability-research]] on the point that fixing, not finding, is the bottleneck. Cites the Chrome post ([[google-stronger-every-update-re-making-chrome-web]]) and Patch the Planet ([[openai-patch-planet-daybreak-initiative-support-open-source]]). Related: [[anthropic-claude-mythos-preview-s-cybersecurity-capabilities]], [[anthropic-project-glasswing-initial-update]].
