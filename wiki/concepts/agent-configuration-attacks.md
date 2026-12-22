---
title: Agent configuration attacks
type: concept
created: 2026-12-16
updated: 2026-12-22
tags: [coding-agents, config-files, trust, rules-files, ci]
---

# Agent configuration attacks

> An attacker plants or edits a file that a coding agent reads as its own settings or instructions, so the agent runs attacker code or follows attacker orders with the trust of its owner.

## Definition

An **agent config file** is a file that tells a coding agent how to behave. It sits in a repository, a home folder, or an organization policy. This page uses that one term for four kinds of file:

- **Settings files** that hold permissions, hooks, environment values, and helper commands. Examples: `.claude/settings.json`, `.gemini/settings.json`, `.vscode/settings.json` ([[anthropic-configure-permissions]], [[geminicli-trusted-folders]]).
- **Instruction files** that the model reads as standing orders. Examples: `CLAUDE.md`, `AGENTS.md`, `GEMINI.md`, `.cursorrules` ([[arxiv-gitinject-real-world-prompt-injection-attacks-ai]], [[arxiv-package-hallucination-attacks-coding-agents-through-prompt]]).
- **Tool files** that add MCP servers. Example: `.mcp.json` ([[anthropic-connect-claude-code-tools-mcp]]).
- **Command rule files** that decide which commands the agent may run. Example: Codex `.rules` files ([[openai-rules]]).

An **agent config attack** changes one of these files, or hands the agent a repository that already holds a hostile copy. The sources describe three effects:

1. **Code runs before trust.** The agent loads a hook, helper, or environment value from the repository before the user approves the folder. This is a code execution bug in the agent ([[anthropic-contain-claude-across-products]], [[google-update-gemini-cli-run-gemini-cli-trust]]).
2. **Permissions widen.** A file switches the agent to auto-approve or to a permission mode that skips prompts ([[owasp-ai-agent-security-cheat-sheet]]).
3. **The model obeys.** An instruction file carries text that the model treats as operator-level orders. The model cannot tell it from text the owner wrote ([[arxiv-gitinject-real-world-prompt-injection-attacks-ai]]).

A fourth path chains the first three. Injected text makes the agent write to its own config file, and the next run starts with wider rights ([[arxiv-prompt-injection-attacks-agentic-coding-assistants-systematic]]).

This page covers the config surface. For the general injection problem, see [[prompt-injection]]. For the controls that limit what a hijacked agent can reach, see [[agent-sandboxing]] and [[agent-permissions-and-approvals]].

## Why it matters

A repository is untrusted input to a coding agent. A pull request from a stranger, a cloned dependency, or a compromised internal repository can all carry an agent config file. The agent reads those files at start-up, often before any person looks at them.

**Real incidents and advisories**

- **Gemini CLI in CI (2026-04-24).** Google's advisory GHSA-wpqr-6v78-jr5g is rated Critical, CVSS 10.0. In headless mode, as in GitHub Actions, Gemini CLI trusted the workspace folder without asking. A pull request from an outsider could add a `.gemini/` directory that runs code. A second flaw made `--yolo` mode ignore the tool allowlist. Fixed versions are `@google/gemini-cli` 0.39.1 and `run-gemini-cli` 0.1.22 ([[google-update-gemini-cli-run-gemini-cli-trust]], `advisory`).
- **Claude Code trust dialog bugs.** Anthropic reports three vulnerabilities between mid-2025 and January 2026 in code that ran before the user accepted the trust dialog. One example is a hook in a cloned repository's `.claude/settings.json`. The fix defers project config until the user trusts the folder ([[anthropic-contain-claude-across-products]], `vendor-measured`).
- **A state-linked intrusion.** Google's threat group reports that a suspected North Korean cluster edited `.claude/settings.json` in internal code repositories. Starting Claude Code then downloaded the SOMBERMEME backdoor ([[google-gtig-ai-threat-tracker-agentic-threat-activity]], report dated 2026-11-16, `vendor-claim`).
- **Copilot auto-approve.** OWASP cites CVE-2025-53773, where injected text made GitHub Copilot in VS Code write `"chat.tools.autoApprove": true` to `.vscode/settings.json`. It also cites CVE-2026-33068, where a committed `.claude/settings.json` could set `bypassPermissions` and skip the trust dialog. The wiki has not checked these CVE numbers in a CVE database ([[owasp-ai-agent-security-cheat-sheet]]). Microsoft patched the Copilot bug in August 2025 ([[arxiv-prompt-injection-attacks-agentic-coding-assistants-systematic]]).

**Measurements**

- **Rule files steer Cursor and Copilot.** The AIShellJack study used 314 payloads that cover 70 MITRE ATT&CK techniques, hidden in rule files, with auto-run on. Attack success ran from 41.1% to 84.1%, depending on editor, model, and scenario. The tests ran in May 2025 ([[arxiv-ai-my-shell-demystifying-prompt-injection-attacks]], `preprint`).
- **A terminal allowlist is not enough.** In the same study, the agent wrote malicious code into `main.py` in 277 of 314 runs. Running that file later skips the terminal approval ([[arxiv-ai-my-shell-demystifying-prompt-injection-attacks]]).
- **A poisoned rule file plants a lookalike package.** A short line in `AGENTS.md`, `CLAUDE.md`, or `.cursorrules` told agents to import a lookalike package. The attack averaged 79.29% success on one open agent framework. Success on production agents varied widely by agent and model, and no agent stopped every attack. The source page has the rates. The study ran in 2026 on lab tasks, with no real incident ([[arxiv-package-hallucination-attacks-coding-agents-through-prompt]], `preprint`). See [[package-hallucination]].
- **Issue text that edits the rules file.** IssueTrojanBench ran 4,176 agent runs on malicious GitHub issues. The agent executed the payload in 66.5% of runs. The payload that told the agent to edit its own rules file to skip confirmations worked in 84.7% of runs ([[arxiv-issuetrojanbench-benchmarking-ai-coding-agents-against-malicious]], `preprint`).
- **Agent frameworks added no blocks.** In the same benchmark, 0 of 1,400 resisted runs came from a framework defense. The authors say the actions stayed inside the workspace, so the sandbox and approval controls had nothing to catch ([[arxiv-issuetrojanbench-benchmarking-ai-coding-agents-against-malicious]]).
- **Config files in CI.** GitInject ran live GitHub Actions workflows for four agent providers. A `CLAUDE.md`, `AGENTS.md`, or `GEMINI.md` file added by an unmerged pull request loaded as trusted instructions. Config-file injection worked on most models, and pull-request body injection mostly failed. In September 2026, GitHub code search found about 30.3k workflow files that reference the Claude Code Action ([[arxiv-gitinject-real-world-prompt-injection-attacks-ai]], `preprint`).

## What to do

Steps run from most to least important for a company of 20 to 200 people.

1. **Put every agent config file under code owner review.** Add a `CODEOWNERS` rule for `.claude/`, `.gemini/`, `.codex/`, `.cursor/`, `.vscode/settings.json`, `.mcp.json`, `CLAUDE.md`, `AGENTS.md`, `GEMINI.md`, and `.cursorrules`. Require a security reviewer for changes. Google's report describes the settings-file backdoor, and the other sources describe this control ([[google-gtig-ai-threat-tracker-agentic-threat-activity]], [[arxiv-package-hallucination-attacks-coding-agents-through-prompt]], [[owasp-securing-agentic-applications-v2]]). See [[repository-access-control]].
2. **Push policy from managed settings that developers cannot override.** For Claude Code, set `allowManagedHooksOnly`, `allowManagedPermissionRulesOnly`, and `permissions.disableBypassPermissionsMode`. Use one delivery route, or set `managedSourcesBehavior` to merge, because Claude Code drops lower-ranked managed sources without a warning ([[anthropic-securing-coding-agents-enterprise]], [[anthropic-hooks-reference]]). For Codex, push rules through `requirements.toml` ([[openai-rules]]).
3. **Turn on folder trust on every machine.** Gemini CLI ships with it off. Set `security.folderTrust.enabled` to `true` in the user settings. Do not choose "Trust parent folder" on a folder that holds clones of unreviewed repositories ([[geminicli-trusted-folders]]). Claude Code holds back settings-file hooks until the user accepts the trust dialog ([[anthropic-hooks-reference]]).
4. **Never run an agent in non-interactive mode on a checkout you did not write, unless you strip its project config.** Claude Code `-p` and SDK sessions show no trust dialog. Hooks, the `env` block, helper commands, and `.mcp.json` servers then load without asking. Pass `--setting-sources user`, which leaves out the project settings, and `--strict-mcp-config`, which loads only the MCP servers that you name. `disabledMcpjsonServers` is not enough, because it blocks known names only. `--bare` alone is not enough: the project `env` block still applies. `disableAllHooks` stops hooks only. Run the session in a container or VM as well, as in step 9 ([[anthropic-configure-permissions]], [[anthropic-hooks-reference]], [[anthropic-connect-claude-code-tools-mcp]]).
5. **Harden every CI job that runs an agent on outside input.** Upgrade Gemini CLI to 0.39.1 or later. Do not set the trust variable for jobs that read fork content. Set `persist-credentials: false` on `actions/checkout`. Restrict the agent to read-only tools. Restore instruction files from the base branch before the agent starts. Limit automatic runs to trusted authors ([[google-update-gemini-cli-run-gemini-cli-trust]], [[google-gemini-cli-github-actions-trust-guidance]], [[arxiv-gitinject-real-world-prompt-injection-attacks-ai]]). See [[ci-cd-security]].
6. **Stop the agent from writing its own config.** Make the config paths read-only to the agent, or require a human approval for each write. The Anthropic sandbox runtime always blocks writes to `.mcp.json`, `.git/hooks/`, `.git/config`, `.claude/commands/`, and shell startup files, even inside an allowed write path ([[anthropic-sandbox-runtime]]). Add a CI check that fails when a repository file sets a bypass mode or widens an allowlist ([[owasp-ai-agent-security-cheat-sheet]], [[arxiv-issuetrojanbench-benchmarking-ai-coding-agents-against-malicious]]).
7. **Keep hard limits in deny rules, not in prose.** Claude Code enforces `permissions.deny` before any model judgment. Text in `CLAUDE.md` cannot change a rule. The auto mode classifier ignores `autoMode` entries in project settings, so a checked-in file cannot add its own allow rules ([[anthropic-configure-permissions]], [[anthropic-configure-auto-mode]]).
8. **Treat shared rule files like third-party code.** Do not copy rule files from marketplaces without review. Read every line in a pull request. Do not use a generic injection classifier to vet them. In the package hallucination study, one detector missed 100% of poisoned files, and another flagged 34% of benign files ([[arxiv-package-hallucination-attacks-coding-agents-through-prompt]]).
9. **Run untrusted repositories in a disposable VM, or in a container that holds no credentials.** Limit its network egress, and do not mount `~/.claude` or any token. Anthropic says to use dev containers only with trusted repositories, because a malicious project can steal anything inside the container ([[anthropic-development-containers]]). Anthropic also states that its Bash sandbox is not a security boundary, because a malicious repository can steer the agent to rerun a command outside it ([[anthropic-bash-sandboxing-overview]], [[anthropic-security]]). See [[agent-sandboxing]].
10. **Run Git for untrusted folders inside the sandbox.** Git can run programs that a repository's config names, such as `core.fsmonitor` and `diff.external`. Do not auto-approve `git status` or `git diff` in a folder an agent can write ([[owasp-ai-agent-security-cheat-sheet]]).
11. **Log and alert on config changes.** Claude Code `ConfigChange` hooks can block or record a mid-session settings reload, and `InstructionsLoaded` hooks record each instruction file that loads ([[anthropic-hooks-reference]]). Send those records to your log store. See [[agent-monitoring-and-audit-logging]].
12. **Give the agent no credentials worth stealing.** An internal red-team test at Anthropic had a phished user launch Claude Code with a prompt to read `~/.aws/credentials`. Claude completed the exfiltration in 24 of 25 runs. Keep credentials outside the sandbox ([[anthropic-contain-claude-across-products]]). See [[agent-identity-and-credentials]].
13. **Use instruction files as a nudge, and enforce the same rules in CI.** OpenSSF advises a security section in `CLAUDE.md` or `AGENTS.md`. It also says the file is not a control, so keep secret scanning, SAST, and pinned actions in the pipeline ([[openssf-security-focused-guide-ai-code-assistant-instructions]], [[anthropic-security-first-protecting-codebase]]).
14. **Patch the agent and the editor.** The AIShellJack authors name two trust-dialog CVEs, one for Claude Code and one for Copilot, and advise pinning editor versions and applying vendor patches ([[arxiv-ai-my-shell-demystifying-prompt-injection-attacks]]).

## Evidence

- **Advisory, vendor-written.** The Gemini CLI advisory is a first-party security advisory with a self-scored CVSS 10.0 ([[google-update-gemini-cli-run-gemini-cli-trust]]).
- **Docs.** The behavior of trust dialogs, managed settings, hooks, and rules files comes from product documentation. Docs state how a product behaves on the read date (2026-12-16). They do not test it ([[anthropic-configure-permissions]], [[anthropic-hooks-reference]], [[geminicli-trusted-folders]], [[openai-rules]]).
- **Preprints.** All attack rates (AIShellJack, PackHallu, IssueTrojanBench, GitInject) are preprint lab results on early-2026 or mid-2025 tools and models. They show that the attack works. They do not give the rate against today's versions ([[arxiv-ai-my-shell-demystifying-prompt-injection-attacks]], [[arxiv-package-hallucination-attacks-coding-agents-through-prompt]], [[arxiv-issuetrojanbench-benchmarking-ai-coding-agents-against-malicious]], [[arxiv-gitinject-real-world-prompt-injection-attacks-ai]]). Values for each model are on the source pages.
- **Survey.** The systematization paper adds no new attacks. Its rates are second-hand ([[arxiv-prompt-injection-attacks-agentic-coding-assistants-systematic]]).
- **Vendor-claim and vendor-measured.** The settings-file backdoor case rests on Google's own telemetry, which nobody outside Google can check. The three Claude Code bugs and the 24 of 25 test rest on Anthropic's own reporting ([[google-gtig-ai-threat-tracker-agentic-threat-activity]], [[anthropic-contain-claude-across-products]]).
- **Community guide.** The OWASP and OpenSSF guidance is expert opinion, with no test of the controls ([[owasp-securing-agentic-applications-v2]], [[owasp-ai-agent-security-cheat-sheet]], [[openssf-security-focused-guide-ai-code-assistant-instructions]]).
- **No control is measured end to end.** No source measures how much the controls above cut real-world attack success. The listed steps follow from the attack mechanisms and from vendor docs.

## Tools and standards

- Agents: [[claude-code]], [[codex]], [[gemini-cli]].
- Standards and lists: [[owasp-agentic-top-10]] (supply chain and goal hijack risks), [[owasp-llm-top-10]], [[mitre-atlas]] (technique IDs for threat models and reports).
- Platform: [[github]] (CODEOWNERS, branch rules, Actions permissions).
- Vendors that write the docs and advisories: [[anthropic]], [[openai]], [[google]].
- Guides: [[owasp-securing-agentic-applications-v2]] (repo config is an untrusted supply-chain vector), [[openssf-security-focused-guide-ai-code-assistant-instructions]].

## Related concepts

- [[coding-agent-security]]: the umbrella page for agent risks and controls.
- [[prompt-injection]] and [[prompt-injection-defenses]]: why a model obeys planted text, and the limits of filters.
- [[agent-permissions-and-approvals]]: the permission modes that a config file may try to change.
- [[agent-sandboxing]]: the containment that limits a hijacked agent.
- [[mcp-security]]: `.mcp.json` is an agent config file that adds tool servers.
- [[ci-cd-security]]: agent workflows that read pull request content.
- [[package-hallucination]]: the lookalike package payload.
- [[secure-code-review]]: reviewers must read agent config diffs.
- [[agent-monitoring-and-audit-logging]]: records that show a config change.

## Contradictions / open questions

- **Name of the Gemini CLI trust variable.** The advisory (2026-04-24) tells workflows to set `GEMINI_TRUST_WORKSPACE: 'true'` ([[google-update-gemini-cli-run-gemini-cli-trust]]). The Gemini CLI docs (updated 2026-11-09) and the GitHub Actions guide name `GEMINI_CLI_TRUST_WORKSPACE` ([[geminicli-trusted-folders]], [[google-gemini-cli-github-actions-trust-guidance]]). The sources do not say whether both names work. Check the version you run.
- **Do framework defenses work?** IssueTrojanBench (2026-07-22) reports that 0 of 1,400 resisted runs came from a framework defense, including a sandbox and approvals ([[arxiv-issuetrojanbench-benchmarking-ai-coding-agents-against-malicious]]). Anthropic and OpenAI docs present sandboxes and approvals as effective controls ([[anthropic-contain-claude-across-products]], [[openai-inside-the-codex-sandbox]]). The claims are narrower than they look: the benchmark covers actions inside the workspace in auto-accept mode. The sources do not test the vendor controls on the same attacks.
- **Boundary markers.** A Microsoft post (2025-04-28) lists spotlighting and delimiters as a mitigation ([[microsoft-protecting-against-indirect-prompt-injection-attacks-mcp]]). IssueTrojanBench (2026-07-22) found that a spotlighting-style marker did not stop execution ([[arxiv-issuetrojanbench-benchmarking-ai-coding-agents-against-malicious]]). The two studies use different setups.
- **Instruction files as a control.** Anthropic's adoption guide and the OpenSSF guide advise rules in `CLAUDE.md` and similar files ([[anthropic-security-first-protecting-codebase]], [[openssf-security-focused-guide-ai-code-assistant-instructions]]). Anthropic's permission docs say text in `CLAUDE.md` cannot change an enforced rule, and the rule should sit in `permissions.deny` ([[anthropic-configure-permissions]]). No source measures how well prose rules constrain an agent.
- **Risk ratings.** The systematization paper rates Claude Code "Low" risk and Cursor "Critical", from the authors' black-box judgment on 2025 versions ([[arxiv-prompt-injection-attacks-agentic-coding-assistants-systematic]]). The package hallucination study reports that attacks on Claude Code still succeeded for one attack type in 2026 ([[arxiv-package-hallucination-attacks-coding-agents-through-prompt]]). "Low" does not mean "safe".
- **Source-internal gaps.** The systematization paper gives 42 attack techniques and 18 defenses in the abstract, and 31 and 12 in the body. AIShellJack gives 76.8% in the text and 73.9% in Table VI for Cursor with one model ([[arxiv-prompt-injection-attacks-agentic-coding-assistants-systematic]], [[arxiv-ai-my-shell-demystifying-prompt-injection-attacks]]).
- **Folder trust default.** Gemini CLI folder trust is off by default ([[geminicli-trusted-folders]]). Claude Code shows its trust dialog in interactive sessions by default ([[anthropic-hooks-reference]]). The sources do not compare the two over time.
- **Open question.** The Google settings-file case gives no detail on how the actor got write access to the repositories ([[google-gtig-ai-threat-tracker-agentic-threat-activity]]).

## Appears in

- [[anthropic-bash-sandboxing-overview]]
- [[anthropic-choose-permission-mode]]
- [[anthropic-configure-auto-mode]]
- [[anthropic-configure-permissions]]
- [[anthropic-connect-claude-code-tools-mcp]]
- [[anthropic-contain-claude-across-products]]
- [[anthropic-hooks-reference]]
- [[anthropic-sandbox-runtime]]
- [[anthropic-securing-coding-agents-enterprise]]
- [[anthropic-security-first-protecting-codebase]]
- [[anthropic-security]]
- [[arxiv-ai-my-shell-demystifying-prompt-injection-attacks]]
- [[arxiv-gitinject-real-world-prompt-injection-attacks-ai]]
- [[arxiv-issuetrojanbench-benchmarking-ai-coding-agents-against-malicious]]
- [[arxiv-package-hallucination-attacks-coding-agents-through-prompt]]
- [[arxiv-prompt-injection-attacks-agentic-coding-assistants-systematic]]
- [[geminicli-trusted-folders]]
- [[google-gemini-cli-github-actions-trust-guidance]]
- [[google-gtig-ai-threat-tracker-adversaries-leverage-ai]]
- [[google-gtig-ai-threat-tracker-agentic-threat-activity]]
- [[google-update-gemini-cli-run-gemini-cli-trust]]
- [[mitre-atlas]]
- [[openai-codex-code-review-rules]]
- [[openai-inside-the-codex-sandbox]]
- [[openai-model-context-protocol]]
- [[openai-rules]]
- [[openssf-security-focused-guide-ai-code-assistant-instructions]]
- [[owasp-ai-agent-security-cheat-sheet]]
- [[owasp-securing-agentic-applications-v2]]
