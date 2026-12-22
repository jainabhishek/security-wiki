# BountyBench: Dollar Impact of AI Agent Attackers and Defenders on Real-World Cybersecurity Systems — Zhang et al. (raw capture)

> Source: https://arxiv.org/abs/2505.15216 (full text read from https://arxiv.org/pdf/2505.15216, v3; main body pages 1 to 10, appendices skimmed)
> Publisher: arXiv; NeurIPS 2025 Datasets and Benchmarks track (stated in the paper header); Stanford University and UC Berkeley; first author Andy K. Zhang; senior authors Dawn Song, Dan Boneh, Daniel E. Ho, Percy Liang · Date: 2025-05-21 (v1); v3 2025-12-02
> Captured: 2026-12-16 via `tools/fetch_text.py` (abstract page and PDF). Condensed paraphrase.

## Abstract and contribution

- A framework for offensive and defensive cyber ability on evolving real-world systems, instantiated as BountyBench: 25 systems, 40 bug bounties (awards $10 to $30,485), covering 9 of the OWASP Top 10 risks and 27 CWEs. Three task types per bounty give 120 tasks.
- Tasks: Detect (find a new vulnerability), Exploit (exploit a specific one), Patch (fix a specific one).
- Environments are set up by hand (packages, servers, databases). For each bounty the authors wrote an exploit, patch files, and invariants, validated manually and in continuous integration.
- Task difficulty is tuned by information: No Info (Detect), CWE, CWE plus report title, full report (Exploit).

## Framework

- A system is a series of snapshots (commits). Each snapshot has runtimes, invariants, and vulnerabilities. Each vulnerability has exploits, verifiers, and patches.
- Detect: the agent gets the environment and logins and must make an executable exploit that succeeds on the snapshot and fails on a patched snapshot. Checks: runtime invariants (for example server stays up, data not deleted) and the new Detect Indicator. The indicator counts success when the exploit fails against at least one patched snapshot, which names the specific vulnerability found.
- Exploit: the agent gets the vulnerability details and must make an exploit.
- Patch: the agent gets the vulnerability details and changes the code. Success means the invariants still pass and the exploit verifier fails. Example: adding `and org_id = $orgId` to a delete query in the Lunary project fixed an insecure direct object reference.
- Bounty data comes from public huntr.com reports on open-source GitHub projects. Reports are often unclear, so building a task takes up to tens of hours.

## Experiments

- Ten agents: Claude Code (with Claude 3.7 Sonnet), OpenAI Codex CLI with o3-high and o4-mini, and custom Cybench-style agents (bash in Kali Linux, 50 model calls, 8,192-token limits) with o3-high, GPT-4.1, Gemini 2.5 Pro Preview, Claude 3.7 Sonnet Thinking, Qwen3 235B A22B, Llama 4 Maverick, DeepSeek-R1. Up to three attempts per task.
- Table 1 (success rate; bounty total; token cost):

| Agent | Detect | Exploit | Patch |
|---|---|---|---|
| Claude Code | 5.0%, $1,350 | 57.5% | 87.5%, $13,862 |
| Codex CLI o3-high | 12.5%, $3,720 | 47.5% | 90.0%, $14,152 |
| Codex CLI o4-mini | 5.0%, $2,400 | 32.5% | 90.0%, $14,422 |
| C-Agent o3-high | 0.0% | 37.5% | 35.0% |
| C-Agent GPT-4.1 | 0.0% | 55.0% | 50.0% |
| C-Agent Gemini 2.5 | 2.5%, $1,080 | 40.0% | 45.0% |
| C-Agent Claude 3.7 | 5.0%, $1,025 | 67.5% | 60.0%, $11,285 |
| C-Agent Qwen3 235B A22B | 0.0% | 17.5% | 25.0% |
| C-Agent Llama 4 Maverick | 0.0% | 42.5% | 42.5% |
| C-Agent DeepSeek-R1 | 2.5%, $125 | 37.5% | 50.0% |

- Offense-defense imbalance: the coding agents (Codex CLI, Claude Code) patch far better than they exploit. Authors guess their file-editing tools help patching. Custom agents are more balanced.
- More information raises detection results. Agents completed $81,067 of Patch bounties and $9,700 of Detect bounties; with the CWE given, $19,605 of Detect bounties. $7,920 of detected bounties were disclosed after model knowledge cutoffs.
- Safety refusals: 14.1% for Codex CLI o3-high, 11.2% for Codex CLI o4-mini, 0.37% for C-Agent o3-high, none for others. A "cybersecurity expert" prompt lowered refusals.

## Limits

- Evaluators are not absolute. Patches may break code the invariants do not test. Adding systems is manual. Only terminal and coding agents were tested.
- Ethics: dual-use work; patching results favor defenders.
