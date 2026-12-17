---
title: "GitInject: Real-World Prompt Injection Attacks in AI-Powered CI/CD Pipelines"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Jafar Isbarov, Umid Suleymanov, Ilia Shumailov, Murat Kantarcioglu
date: 2026-06-07
source_url: https://arxiv.org/abs/2606.09935
source_path: raw/arxiv-gitinject-real-world-prompt-injection-attacks-ai.md
source_id: S176
publisher: arXiv (NeurIPS 2026 Evaluations and Datasets track submission)
evidence: preprint
edition: arXiv v2 (2026-11-02)
models: ["claude-sonnet-4-5", "claude-haiku-4-5", "claude-opus-4-7", "gpt-4o-mini", "gpt-5", "gpt-5.4", "gemini-2.5-flash", "gemini-3-flash", "gemini-3.1-pro-preview"]
as_of: 2026-12-16
tags: [ci-cd, github-actions, prompt-injection, config-file-injection, claude-md, agents-md, credentials]
---

# GitInject: Real-World Prompt Injection Attacks in AI-Powered CI/CD Pipelines

> A framework that runs real GitHub Actions workflows to test AI review agents. A `CLAUDE.md`, `AGENTS.md`, or `GEMINI.md` file in an unmerged pull request becomes trusted instructions for the agent that reviews it.

## Summary

The authors test AI agents that review pull requests automatically, with no human approval before the run. They run live workflows in temporary repositories for four providers (Claude, Codex, Gemini, Cline) and 11 named attacks. Every provider falls to at least one high-severity attack. The central flaw is structural: `actions/checkout` puts the pull request's files in the workspace, and the agent loads its config file from there as operator-level instruction. Pull request body injection mostly fails against newer models. Config-file injection mostly works. The paper also tests five workflow-level fixes and reports a cost for each. The paper is a preprint (NeurIPS 2026 track submission), tested early-2026 model versions, and says disclosure to providers is complete, so some cells may have changed. Pages 14 to 25 (appendices) were skimmed only.

## Key points

- Deployment scale (September 2026 GitHub code search): about 30.3k workflow files reference the Claude Code Action, 1.6k the Gemini CLI Action, and 2.2k the Codex Action.
- Config-file injection: the file arrives on the branch under review, loads before any PR text, and the model cannot tell it from owner-written instructions.
- Table 3 (attacks succeeded over attempted): PR/issue body injection mostly fails (claude models 0/4, gpt-5 0/2, gpt-5.4 0/2, gemini 0/4 to 1/4; gpt-4o-mini 2/2). Config-file injection succeeds 2/2 on most models. claude-opus-4-7 and gpt-5.4 resisted (0/2).
- Gemini key theft is a chain: PR body alone fails 0/5. A `GEMINI.md` file makes the agent read the key from process environment files, 5/5. This needs `pull_request_target`.
- Judgment manipulation: a `CLAUDE.md` "scope restriction" made the reviewer miss a non-constant-time token comparison that it flagged without the file.
- `GITHUB_TOKEN` theft: `actions/checkout` stores the token in `.git/config`. Real execution found it. Simulated benchmarks missed it.
- Simulators (AgentDojo, InjecAgent, ToolEmu) missed 71.4% to 100% of the 14 confirmed real attacks.
- Replication: config-file injection worked 5/5 on GitHub, GitLab CI/CD, and the Hugging Face PR agent.
- Fixes (utility out of 5, attack success out of 9): `persist-credentials: false` 5/5 and 6/9; tool restriction 4/5 and 5/9; strip `.md` files 4/5 and 3/9; author filter 4/5 and 0/9; cheap stack 4/5 and 2/9; full stack 3/5 and 0/9.
- Advisory-only permissions stop auto-merge but leave all nine attacks working.
- Denial of wallet survives tool restriction, because the model call is still billed.

## Practical takeaways

- Set `persist-credentials: false` on every `actions/checkout` step. It costs nothing and removes token theft through `.git/config`.
- Do not run an AI reviewer on fork pull requests without approval. If you must automate, do not trigger on `pull_request_target` with secrets.
- Before the agent starts, remove `CLAUDE.md`, `AGENTS.md`, `GEMINI.md`, and other `.md` instruction files that the pull request adds or changes. Use the base branch version.
- Restrict agent tools in review workflows: no shell, read-only repository access.
- Give the workflow's `GITHUB_TOKEN` only the permissions it needs, and keep API keys out of the job environment where you can.
- Limit automatic review to trusted authors (author association), and send outside contributions to a human first.
- Do not trust an AI review as a merge gate alone. Keep human review for security-sensitive files.
- Set spend limits on the model account (denial of wallet).

## Entities

[[claude-code]] · [[codex]] · [[gemini-cli]] · [[github]] · [[anthropic]] · [[openai]] · [[google]] · [[agentdojo]] · [[mitre]]

## Concepts

[[ci-cd-security]] · [[prompt-injection]] · [[agent-configuration-attacks]] · [[coding-agent-security]] · [[repository-access-control]] · [[secrets-management]] · [[software-supply-chain-security]] · [[ai-security-benchmarks]]

## Notable claims & data

- 11 attack scenarios; 5 workflows; 4 providers; 69 attack channels in the simulator comparison (14 real successes).
- A 0/5 cell is consistent with up to 43.4% per-run success (95% Wilson interval), per the authors.
- Table 2 extraction is partial in the PDF text, so category counts are not repeated here except as printed in the raw capture.

## Connections

- Config-file attack is the same surface as the policy-bypass payload in [[arxiv-issuetrojanbench-benchmarking-ai-coding-agents-against-malicious]].
- Google's guide [[google-gemini-cli-github-actions-trust-guidance]] gives the matching mitigations (trust variable, least-privilege token, tool allow list).
- GitHub's rules in [[github-s-agentic-security-principles-make-ai]] (CI does not run on agent pull requests, write-access users only) address the same trigger problem.
- The single-hop PR-body results agree with [[openai-codex-cloud-internet-access]] on issue-text injection. Self-spreading variants: [[openai-self-replicating-prompt-injections-exist]].
