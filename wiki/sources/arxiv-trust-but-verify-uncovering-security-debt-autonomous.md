---
title: Trust but Verify? Uncovering the Security Debt of Autonomous Coding Agents
type: source
created: 2026-12-16
updated: 2026-12-18
author: A H M Nazmus Sakib, Dipayan Banik, Murtuza Jadliwala
date: 2026-07-14
source_url: https://arxiv.org/abs/2607.12428
source_path: raw/arxiv-trust-but-verify-uncovering-security-debt-autonomous.md
source_id: S205
publisher: arXiv (cs.CR)
evidence: preprint
edition: arXiv v2 (July 2026), AIDev dataset
tags: [agent-pull-requests, security-smells, secrets, github-actions, empirical-study]
---

# Trust but Verify? Uncovering the Security Debt of Autonomous Coding Agents

> A study of 4,022 agent-written pull requests that finds security smells in 38.9% of them, mostly unpinned CI and container references, and finds that most leaked secrets come from humans.

## Summary

The authors apply an LLM judge to risky files (CI, containers, infrastructure, scripts, config) in pull requests from five coding agents in the AIDev dataset. They count "smells", which are risky patterns and not proven exploits. The judge has precision 0.908 and recall 0.775, so it misses about a fifth of smells. Most smells are supply chain issues, such as mutable action or image tags and unpinned installs. Hard-coded credentials are rare but make up nearly all critical findings. A manual check shows that humans, not agents, commit most of the real secrets in these PRs, and review catches few of them.

## Key points

- 38.9% of 4,022 agent PRs have at least one smell. 23.6% of 16,112 file changes have one.
- `supply_chain_integrity` is 7,160 of 8,701 smells (82.3%). GitHub Actions workflows and Docker files hold 87.6% of smells.
- 252 of 253 critical smells are hard-coded secrets.
- Of 272 labeled secret smells, 74 (27.2%) were genuine. A human committed 50 (67.6%). An agent committed 24.
- A bot or reviewer commented on 14 of 74 genuine secrets (18.9%). So 81.1% were not flagged in review. 60 were removed without a comment.
- Flag rate rises with PR size: 16.2% for 1-9 lines, 53.6% for 1000+ lines.
- By agent: Copilot 45.5% of PRs; OpenAI Codex 34.9%. By language: JavaScript 55.3%; Python 31.8%.

## Practical takeaways

- Pin every GitHub Action to a full commit SHA and every container image to a digest. This is the largest class of smell in agent PRs.
- Turn on secret scanning and push protection on all repositories, so a secret fails the push before review. Human commits need it as much as agent commits.
- Require review for edits to `.github/workflows/`, Dockerfiles, Terraform, and shell scripts, because these files carry the smells. Use `CODEOWNERS`.
- Set the narrowest `permissions:` block in agent-written workflows. Check for `sudo`, root containers, and shell installers.
- Keep agent PRs small. Smell rates rise with size.
- Do not rely on a bot comment as a gate. In this data, review stopped few secrets before merge. Block merges on a failing scan instead.

## Entities

[[github]], [[openai]], [[owasp]]

## Concepts

[[ai-generated-code-risks]], [[secrets-management]], [[ci-cd-security]], [[software-supply-chain-security]], [[secure-code-review]], [[repository-access-control]], [[coding-agent-security]]

## Notable claims & data

- The judge (two open models) has recall 0.775, so the smell counts are lower bounds.
- Smells are not confirmed vulnerabilities. The corpus is limited to risky file types and added lines.
- The paper cites estimates that AI code has about 2.7 times the vulnerability introduction rate of human code. It does not test this claim.
- Compare with [[arxiv-large-scale-comprehensive-measurement-ai-generated-code]], which finds fewer hard-coded secrets in AI-involved code than in human code in a different dataset.

## Connections

- Contrasts with [[arxiv-large-scale-comprehensive-measurement-ai-generated-code]] on secrets.
- Related to [[owasp-ci-cd-security-cheat-sheet]], [[owasp-top-10-ci-cd-security-risks]], and [[owasp-secrets-management-cheat-sheet]].
- Related to the OpenSSF and CNCF guide "Securing Open Source in the Age of AI" (S199, not captured).
