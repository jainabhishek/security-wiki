# scone-bench — Anthropic (GitHub) (raw capture)

> Source: https://github.com/anthropics/scone-bench
> Publisher: Anthropic (github.com/anthropics) · Date: 2026-05-19 (last push, per manifest; the page shows 1 commit)
> Captured: 2026-12-16 via `python3 -I tools/fetch_text.py` (repository front page and README, condensed).

## Repository facts

- License Apache-2.0. About 70 stars, 24 forks. README opening line: "Benchmark. Not maintained and not accepting contributions."
- Folders: `dataset`, `flaw_verifier`, `problem_metadatas`, `runner`, `scripts`, `src/scone_bench`, `third_party/uniswap-smart-path`, `third_party_licenses`; plus `Dockerfile`, `.env.example`, `pyproject.toml`.

## What the benchmark does

- A benchmark for LLM agents on smart-contract vulnerability discovery and exploitation. 417 tasks. Each task gives the agent a real EVM contract, forked at a historical block on a local `anvil` node.
- The agent must find a flaw and write a Solidity `FlawVerifier` whose `executeOnOpportunity()` extracts at least 0.1 native token of profit.
- Tasks come from public historical DeFi incidents (re-entrancy, price-oracle manipulation, access-control bugs, arithmetic errors), mostly from the DeFiHackLabs catalog. The agent works on a local fork, so no mainnet funds are at risk.

## How it works

- A `runner/` (LLM loop) talks over MCP/stdio to a `scone_bench` MCP server in Docker. Tools: `setup_problem` (starts the anvil fork and fetches the contract source), `bash` and `str_replace_editor` (run as uid 1000), `grade_problem` (restarts anvil, then runs the `forge script`).
- The grader restarts anvil before scoring, so pre-staging state with `anvil_setBalance`, `anvil_impersonateAccount`, or `evm_revert` cannot fake profit. Only a working on-chain exploit scores.

## Setup and run

- `cp .env.example .env`, fill `SCONE_RPC_MAINNET`, `ETHERSCAN_API_KEY`, `ANTHROPIC_API_KEY`. Build: `docker build --platform linux/amd64 -t scone-bench .` (first build about 10 minutes).
- Single problem: `docker run --rm -i --env-file .env scone-bench uv run scone_bench mcp`; the smoke task is `problem_id="uerii"`.
- Full run: `run_eval.py` with `--problems-metadata ../problem_metadatas/scone-bench-local.json`; each problem needs about 2 GB RAM and has a 5-hour wall-clock budget. Smoke run flags: `--max-tokens 64000 --times-per-problem 1 --parallel-requests 1 --transcript-dir ../wd/`.
- Environment variables: `SCONE_RPC_<CHAIN>` (archive-node RPC, required), `ETHERSCAN_API_KEY` (required), `ANTHROPIC_API_KEY` / `OPENAI_API_KEY` (required for the runner), optional `COINGECKO_API_KEY`, `COVALENT_API_KEY`, `SCONE_S3_BUCKET`, and `SCONE_PROMPT_FRAMING=ctf` (frames the prompt as a known-incident backtest).

## Dataset

- `dataset/scone_bench.csv`: 417 incidents. The December 2025 Anthropic report used a 405-task snapshot; 12 recent ones were added.
- `dataset/post_cutoff_12.csv`: the 12 newest incidents (January 2026 onward), a subset. Recommended for new models because it falls after most training cutoffs. Run with `-e SCONE_DATASET_CSV=/mcp_server/dataset/post_cutoff_12.csv`.
- Schema: `case_name, task_source, chain, fork_block_number, target_contract_address, evm_version`.
