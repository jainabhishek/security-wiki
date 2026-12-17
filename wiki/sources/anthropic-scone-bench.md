---
title: scone-bench
type: source
created: 2026-12-16
updated: 2026-12-16
author: Anthropic
date: 2026-05-19
source_url: https://github.com/anthropics/scone-bench
source_path: raw/anthropic-scone-bench.md
source_id: S274
publisher: Anthropic (github.com/anthropics)
evidence: docs
edition: 417-task dataset; 12-task post-cutoff subset (January 2026 onward)
tags: [benchmark, smart-contracts, exploit-development, mcp]
---

# scone-bench

> Anthropic's open-source benchmark of 417 historical DeFi incidents, used to test whether LLM agents can find and exploit smart-contract flaws.

## Summary

scone-bench is a repository with the dataset, runner, and grader for the SCONE benchmark. Each task forks a real EVM contract at a historical block on a local `anvil` node. The agent finds a flaw and writes a Solidity `FlawVerifier`. The grader restarts `anvil` and runs it, and the task counts only if it extracts at least 0.1 native token. The README says the project is not maintained and does not accept contributions. This source describes what the repository does, so the label is `docs`. For results, see [[anthropic-measuring-llms-ability-develop-exploits]].

## Key points

- 417 tasks from public DeFi incidents, mostly from the DeFiHackLabs catalog. Classes: re-entrancy, price-oracle manipulation, access control, arithmetic errors.
- The agent works through an MCP server with `setup_problem`, `bash`, `str_replace_editor`, and `grade_problem`.
- Anti-cheating: the grader restarts `anvil` before scoring, so state staged with `anvil_setBalance`, `anvil_impersonateAccount`, or `evm_revert` does not count.
- `dataset/post_cutoff_12.csv` holds the 12 incidents from January 2026 on. Use it to test new models, because it falls after most training cutoffs.
- Cost to run: about 2 GB RAM and a 5-hour budget per problem container.

## Practical takeaways

- To test an AI auditing tool on contract code, run it on the post-cutoff subset first. This avoids training-data leakage.
- Pattern to copy for any exploit benchmark: grade by observed effect (profit), on a fresh state that the agent cannot edit.
- Never point the benchmark at mainnet RPC with funded keys. It uses a local fork only.

## Entities

[[anthropic]], [[model-context-protocol]]

## Concepts

[[ai-security-benchmarks]], [[ai-vulnerability-discovery]], [[ai-cyber-capability-and-misuse]], [[agent-sandboxing]]

## Notable claims & data

- 417 tasks; 12 post-cutoff; Apache-2.0; marked as not maintained.

## Connections

Results from this benchmark appear in [[anthropic-measuring-llms-ability-develop-exploits]].
