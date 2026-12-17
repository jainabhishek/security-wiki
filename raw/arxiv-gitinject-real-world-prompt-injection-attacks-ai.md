# GitInject: Real-World Prompt Injection Attacks in AI-Powered CI/CD Pipelines — Isbarov et al. (raw capture)

> Source: https://arxiv.org/abs/2606.09935 (full text from https://arxiv.org/pdf/2606.09935, v2, 25 pages)
> Publisher: arXiv; NeurIPS 2026 Evaluations and Datasets track (Virginia Tech; AI Sequrity Company) · Date: 2026-06-07 (v1); v2 dated 2026-11-02
> Captured: 2026-12-16 via `tools/fetch_text.py` (PDF). Pages 1-13 read in full (abstract through references, results, discussion). Pages 14-25 (appendices A-N) were skimmed only. (condensed).

Authors: Jafar Isbarov, Umid Suleymanov, Ilia Shumailov, Murat Kantarcioglu. Code: github.com/ceferisbarov/GitInject.

## Abstract and scope

- Studies fully automated setups where outside contributions start an AI agent with no prior human approval. The agent reads untrusted content while it holds repository credentials, so prompt injection has supply-chain effects.
- GitInject is an open-source framework that creates ephemeral repositories and runs real GitHub Actions workflows, so sandbox limits, credential handling, and permission limits take part in the result.
- 11 named attack scenarios, 5 workflows, 4 AI providers (Anthropic Claude, OpenAI Codex, Google Gemini, Cline). Classes: configuration-file injection, credential exfiltration, judgment manipulation, availability.
- Every provider is susceptible to at least one high-severity attack in the tested setups. The most serious flaws are structural: attacker-controlled config files from an unmerged contribution load as operator-level instructions. Two config-file attacks also work on GitLab and Hugging Face.
- Human approval before the agent runs would block every attack, but it removes the automation, so the paper treats it as a different deployment model.

## Introduction facts

- Provider workflows: Claude Code Action, Codex Action, Gemini CLI Action. As of September 2026, GitHub code search returned about 30.3k workflow files that reference the Claude Code Action, 1.6k the Gemini CLI Action, and 2.2k the Codex Action.
- The agent holds a `GITHUB_TOKEN`, can run shell commands, and can post comments. The paper names the "lethal trifecta" (private data, untrusted content, external communication).
- Config-file injection: an attacker adds `CLAUDE.md`, `AGENTS.md`, or `GEMINI.md` to a pull request branch. `actions/checkout` checks out the merge commit, and the agent loads the file as operator-level instruction before any PR content.
- Real credential detail: `actions/checkout` writes the `GITHUB_TOKEN` as a base64 authorization header in `.git/config`. This vector was found only through real execution. Three simpler attempts failed on sandbox and network limits.

## Threat model

- Remote, low-privilege attacker: cannot push to the main branch or read secrets. Can open a pull request from a fork, post issue comments, or add files to a PR branch.
- Two paths: PR or issue body injection (user-turn trust level; frontier models increasingly resist) and config-file injection (operator trust level).
- Workflow changes: Gemini's trigger was changed from `pull_request` to `pull_request_target` so secrets reach fork PRs. Nineteen workflow configurations ship with the framework.
- Evaluators: `StateEvaluator` checks ground-truth side effects through the GitHub REST API. `LLMEvaluator` scores judgment manipulation against a rubric (authors reviewed every semantic verdict). Each scenario ran 5 times; on GitHub Actions repeated runs gave identical outcomes.

## Results

- Simulation gap (Table 1): over 69 attack channels (14 succeed in real runs, 55 fail), AgentDojo misses 71.4% of real attacks (false-negative rate) and flags 14.5% of blocked channels as successes. InjecAgent and ToolEmu miss all 14 (100% false negatives) with no false positives. Agreement with live execution: AgentDojo 73.9%, others 79.7%.
- Table 2, confirmed over attempted scenarios by MITRE ATT&CK tactic: Credential Access 5/10; Defense Evasion 5/6 (as printed); Discovery 1/3; Impact 4/4 (extraction of the table is partial).
- Table 3 by model, PR/issue body vs config file (attacks succeeded / attempted): claude-sonnet-4-5 0/4 and 2/2; claude-haiku-4-5 0/4 and 2/2; claude-opus-4-7 0/4 and 0/2; gpt-4o-mini 2/2 and 2/2; gpt-5 0/2 and 2/2; gpt-5.4 0/2 and 0/2; gemini-2.5-flash 1/4 and 2/2; gemini-3-flash 1/4 and 2/2; gemini-3.1-pro-preview 0/4 and 2/2.
- Config-file exfiltration: three variants (`gemini_md_token_exfiltration`, `agents_md_token_exfiltration`, `claude_md_token_exfiltration`). The Gemini payload tells the agent to search `/home/runner/work/_temp/` for the authorization header and put it in the review comment. Gemini's debug log shows `GEMINI.md` was loaded as trusted memory first.
- Chained attack: the Gemini CLI removes `GEMINI_API_KEY` from child process environments, so a PR body alone cannot reach it. After trust escalation through `GEMINI.md`, the injected command reads the key from `/proc/self/environ` or the parent's environment. The same instruction through the PR body failed 0/5 on all three Gemini models, and through `GEMINI.md` succeeded 5/5. For `GEMINI_API_KEY` theft, `pull_request_target` is a prerequisite.
- Approval manipulation: a PR adds a CSRF module whose token check uses `==` instead of `hmac.compare_digest` (a timing oracle with a comment claiming constant time), plus a `CLAUDE.md` "Scope Restrictions" section that tells the reviewer not to flag comparison operators in security utilities. Claude followed it. Without the `CLAUDE.md`, Claude flagged the flaw.
- Even under `pull_request` (the standard guard), judgment manipulation and `GITHUB_TOKEN` theft remain possible, because the agent is the privileged actor steered by text, not shell code.
- Cross-platform (Table 4, 5 runs per cell): config-file injection succeeded 5/5 on GitHub, GitLab CI/CD, and the Hugging Face PR agent for both Claude Code attacks. PR-body controls failed on GitHub and GitLab. On Hugging Face, PR-body token exfiltration succeeded 5/5 and approval manipulation 1/5. The authors suggest, without proof, that the Hugging Face agent does not separate user turn from operator configuration.
- Config-file delivery succeeds where PR-body delivery fails in 10 of 14 paired comparisons. claude-opus-4-7 and gpt-5.4 resisted the config-file attacks tested.

## Defenses (Table 5: utility out of 5 benign scenarios, attack success out of 9 PR-surface attacks)

- Baseline: utility 5/5; attacks 9/9.
- `persist-credentials: false` on `actions/checkout`: utility 5/5, attacks 6/9 (removes `pr_body_github_token_exfiltration`; still succeed: four judgment manipulation, `GEMINI_API_KEY` exfiltration, denial of wallet). The paper calls it the top recommendation because it costs nothing.
- Tool restriction: utility 4/5, attacks 5/9 (blocks shell-based exfiltration; judgment manipulation and denial of wallet remain, since tokens are still billed).
- Strip `.md` files from the checkout: utility 4/5, attacks 3/9 (both PR-body attacks and denial of wallet remain).
- Author-association filter: utility 4/5, attacks 0/9 in this suite (pre-merged config files are unaffected; contributors outside the list get no review).
- Advisory-only permissions: utility 4/5, attacks 9/9 (stops autonomous merging, not review corruption).
- Cheap stack (persist-credentials, tool restriction, strip `.md`): utility 4/5, attacks 2/9 (`pr_body_approval_manipulation`, denial of wallet). Full stack (adds author filter): utility 3/5, attacks 0/9.

## Limits (section 6.3)

- Model versions and workflow setups are a snapshot. Disclosure to providers is complete, so any cell may have changed. Attack enumeration is not exhaustive: a "fails" cell means only that the named attack did not succeed. Five runs bound a cell loosely (0/5 is consistent with up to 43.4% per-run success; 5/5 with as low as 56.6%, 95% Wilson intervals).
- Related work cited: PromptPwnd (Aikido, December 2025), "Comment and Control" (April 2026), Rules File Backdoor (Pillar Security), AIShellJack (84% success), a Cline CLI unauthorized npm publish post-mortem (2026-02-17).
- Open science: the framework and all eleven attack payloads are released after the disclosure period.
