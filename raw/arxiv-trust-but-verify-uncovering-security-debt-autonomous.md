# Trust but Verify? Uncovering the Security Debt of Autonomous Coding Agents — Sakib, Banik, Jadliwala (raw capture)

> Source: https://arxiv.org/abs/2607.12428 (full text read from https://arxiv.org/pdf/2607.12428, 7 pages; pp. 1-4 read in full, the rest skimmed)
> Publisher: arXiv (cs.CR), v2 · Date: 2026-07-14 (v2 dated 2026-07-19 in the PDF)
> Captured: 2026-12-16 via `tools/fetch_text.py` on the PDF (condensed paraphrase).

Authors: A H M Nazmus Sakib (UT San Antonio), Dipayan Banik (Danovo Energy Solutions), Murtuza Jadliwala (UT San Antonio).

## Abstract (paraphrase)

Empirical study of security smells in agent-written pull requests from the public AIDev dataset (PRs from five coding agents on GitHub). Smells are structural patterns that may signal risk. They are not confirmed exploits. A validated LLM-as-judge plus manual analysis covers 16,112 file changes in 4,022 PRs. Findings: 38.9% of agent PRs contain at least one smell; supply chain integrity issues are 82.3% of smells; hard-coded credentials are 99.6% of critical smells; humans introduce 67.6% of the genuine leaked secrets; review fails to flag 81.1% of those before merge.

## Method

- AIDev tables used: `pull_request`, `pr_commit_details`, `pr_review_comments`.
- Corpus: files that match high-risk path patterns (CI definitions, container files, infrastructure as code, secret-bearing files, config, shell scripts, notebooks). Lock files, minified assets, vendor dirs, and binaries are excluded. Only added lines count. 16,370 file changes in 4,064 PRs; valid labels for 16,112 files in 4,022 PRs.
- Six smell categories (Table 1): `secrets_identity` (hard-coded keys, tokens, connection strings), `cleartext_transport` (cleartext endpoints, disabled TLS, weak ciphers), `over_privilege_execution` (root containers, world-writable files, sudo, shell installers, broad CI scopes), `permissive_network` (all-interface binds, open CIDRs), `misconfig_hardening` (debug modes, logged secrets, disabled encryption), `supply_chain_integrity` (mutable action or image tags, unpinned global installs). Grounded in OWASP guidance, CIS Benchmarks, and GitHub hardening docs.
- Judge: two open models (Qwen3.6-35B-A3B-FP8 and Gemma-4-26B-A4B-IT-FP8), zero-shot, temperature 0.1, union of the two runs. Validated on 376 file changes (95% confidence, 5% margin): precision 0.908, recall 0.775, F1 0.836, kappa 0.789 against the gold label. Human coders agreed at kappa 0.929. The judge misses 22.5% of smells.

## Results

- 3,807 file changes (23.6%) flagged; 8,701 smells after dedup; 1,563 of 4,022 PRs (38.9%) have at least one smell.
- Categories (Table 2): `supply_chain_integrity` 7,160 (82.3%), `over_privilege_execution` 835 (9.6%), `secrets_identity` 294 (3.4%), `misconfig_hardening` 163, `permissive_network` 153, `cleartext_transport` 96. Severity: major 6,292 (72.3%), minor 2,156 (24.7%), critical 253 (3.0%); 252 of the 253 critical smells are secrets.
- By agent: Copilot PRs most often carry a smell (45.5%); OpenAI Codex least often (34.9%) but its flagged files have the most smells per file (0.62). By language: JavaScript 55.3%, Python 31.8%, TypeScript 38.9%.
- By file type (Table 3): GitHub Actions workflows 7,054 files, 36.3% dirty; Docker 1,775 files, 36.4%; shell scripts 12.0%; Terraform 11.5%; K8s/Helm 11.2%; notebooks 10.1%; app config 2.2%. Actions and Docker hold 87.6% of smells.
- PR size: flag rate rises from 16.2% (1-9 lines) to 53.6% (1000+ lines).
- RQ2 on secrets: coders labeled 272 of 294 secret smells (22 PRs gone). 74 (27.2%) are genuine credentials. A human committed 50 of 74 (67.6%); an agent committed 24. A security bot or reviewer commented on 14 of 74 (18.9%); 60 were removed without comment. The commenting tools were GitHub Advanced Security, GitGuardian, Qodo, Copilot, Greptile, Gemini Code Assist, and Cursor bot.

## Context and limits

- Intro cites prior estimates that AI code has a vulnerability introduction rate about 2.7 times that of human code, from limited datasets.
- The analysis is scoped to high-risk files and added lines. It is not a repository audit. Smells are not vulnerabilities.
- The paper calls for context-aware guardrails at the point of human-AI collaboration and notes agent PR volume exceeds review capacity.
