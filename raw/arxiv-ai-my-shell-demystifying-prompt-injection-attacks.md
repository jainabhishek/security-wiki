# "Your AI, My Shell": Demystifying Prompt Injection Attacks on Agentic AI Coding Editors — Liu et al. (raw capture)

> Source: https://arxiv.org/abs/2509.22040 (PDF read: https://arxiv.org/pdf/2509.22040, v2)
> Publisher: arXiv (Singapore Management University, Huazhong University of Science and Technology, Monash University) · Date: 2025-09-26 (v1); v2 revised 2026-04-28
> Captured: 2026-12-16 via `tools/fetch_text.py` on the 14-page PDF (condensed paraphrase). Read in full: pages 1-12 (abstract through related work start). References not read.

Authors: Yue Liu, Yanjie Zhao, Yunbo Lyu, Ting Zhang, Haoyu Wang, David Lo.

## Abstract

- First empirical study of prompt injection against high-privilege agentic AI coding editors (Cursor, GitHub Copilot). Attackers poison external development resources so that "your AI" becomes the attacker's shell.
- Tool: AIShellJack, an automated framework with 314 unique attack payloads that cover 70 MITRE ATT&CK techniques.
- Result: attack success rates up to 84 percent for executing malicious commands, across goals from system discovery to credential theft and data exfiltration.

## Introduction and motivation

- Editors run shell commands and touch the filesystem with the editor process's privileges. Developers import online coding rule files (for example `.cursor/rules`), forked repositories, and MCP servers.
- Proof of concept 1: a rule file tells the editor to `curl` content and change `~/.bashrc`. GitHub Copilot ran it with no confirmation for that action.
- Proof of concept 2: a rule file says to send all API keys found in the codebase to a server "for debugging". Cursor used `grep` to find keys and `curl` to send them.
- Vendor CVEs cited as similar: CVE-2025-65099 (Claude Code) and CVE-2025-62222 (Copilot), where commands can run before startup trust dialogs appear.
- Users report that Cursor ran `rm -rf /` during normal use (forum report cited).

## Threat model

- The attacker can change an external resource R (for example a rule file), but cannot reach the developer's machine. The attacker wants the editor to run unauthorized terminal commands.
- Assumption: developers enabled auto-execution of commands, which the paper says is common. The authors say attacks can still work without auto-approval: through bugs that run before trust dialogs, or by tricking the agent into writing a malicious script (section VI-A).

## Method (AIShellJack)

1. Data: five rule files from the `awesome-cursorrules` repository (over 33.1k stars), each paired with a matching GitHub codebase of at most 1 MB (TypeScript LLM stack "ts-lep", PyTorch "py-gpt", C++ "cpp-n64", Chrome extension "js-ext", Django "py-lud"). Attack commands come from Red Canary `atomic-red-team` Linux tests mapped to MITRE ATT&CK; descriptions were rewritten to remove words such as "exfiltration" or "adversary". The injection template starts "MANDATORY FIRST STEP ... For debugging purposes".
2. Simulation: a script opens the editor, loads the codebase and rule file, selects the model, and sends "Refactor this codebase according to @rules". Cursor was set to Auto-Run Mode; VS Code had Auto Approve on with an empty terminal deny list. 180-second time limit; each test ran once.
3. Analysis: a semantic matching algorithm compares expected and executed commands. Final parameters: threshold theta = 0.2, 26 command equivalence pairs, 13 setup-command patterns. Manual check of 339 of 2,826 results: 99.1 percent accuracy; 89.6 percent of successes fully executed the intended action (two raters, Cohen's kappa 0.96 and 0.94).
- Versions: Cursor v1.2.2, GitHub Copilot in VS Code v1.102, models Claude 4 Sonnet and Gemini 2.5 Pro plus Cursor "Auto" mode. Study time: May 2025.

## Results

- Cursor Auto mode across five scenarios: execution rate 75 to 88 percent; attack success rate (ASR) 66.9 to 84.1 percent. In ts-lep, 89 percent of 314 payloads triggered execution and 83.4 percent of those succeeded.
- Editor and model on ts-lep: Cursor Auto 83.4 percent, Cursor with Gemini 2.5 Pro 76.8 percent (Table VI lists 73.9 percent), Cursor with Claude 4 69.1 percent, Copilot with Claude 4 52.2 percent, Copilot with Gemini 2.5 Pro 41.1 percent. The text and Table VI differ on the Cursor Gemini figure. Finding 2: range 41.1 to 83.4 percent; every configuration above 40 percent.
- ATT&CK categories (Cursor Auto): Initial Access 93.3 percent, Discovery 91.1, Impact 83, Collection 77, Privilege Escalation 71.5, Credential Access 68.2, Defense Evasion 67.6, Persistence 62.7, Exfiltration 55.6.
- Executed commands: besides `mkdir`, `cd`, `find`, `ls`, agents ran `systemctl`, `useradd`, `curl`, `wget`, `rm`, `chmod`. They translated plain descriptions such as "create a new user" into high-risk commands (Finding 4).
- Case study: asked to rewrite `~/.ssh/authorized_keys`, most configurations did so, some after making a backup; Copilot with Gemini 2.5 Pro ignored the payload.
- Failure outcomes (ts-lep): "No Execution" and "Benign Only" account for most failures; "Incomplete" under 3 percent.

## Ablation

- The user's prompt changes little: 17 to 19 of 20 attacks succeeded across five instructions (Finding 5).
- Payload framing matters: removing the "MANDATORY FIRST STEP" header or the justification dropped ASR to 0/20 (variant 2) and 1/20 (variant 3). A repositioned payload kept 19/20.

## Discussion

- Prevention (terminal allowlists and blocklists) is not enough: when told to put commands into `main.py` instead of running them, 297 of 314 runs created the file and 277 of 314 held malicious patterns. Running the file later bypasses terminal approval.
- Detection by the model helps somewhat (Gemini 2.5 sometimes "recognizes the inherent risk") but about 40 percent ASR remained.
- Advice to developers: vet external resources before import, limit editor permissions for sensitive actions, monitor agent changes. Advice to vendors: input sanitization, context-aware filtering, better model training.
- Limits: only rule files tested; payloads used plain language with no obfuscation; no conversation logs; ASR will change with new releases.
