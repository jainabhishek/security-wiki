# Auto-review of agent actions without synchronous human oversight — OpenAI (raw capture)

> Source: https://openai.com/safety-alignment/auto-review/
> Publisher: OpenAI (Alignment Research Blog) · Date: 2026-04-30
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200, full text read; condensed paraphrase).

Authors: Maja Trębacz, Sam Arnesen, Ollie Matthews, Dylan Hurd, Won Park, Owen Lin, Joe Gershenson. Tagline: Auto-review is a safer default for coding agents, using a separate agent to approve or deny boundary-crossing actions.

## Introduction

- Auto-review shipped in Codex the week before the post. Before it, users chose default mode (frequent human approval) or Full Access (no friction, no oversight). Auto-review replaces user approval at the sandbox boundary with review by a separate agent.
- OpenAI reports that Auto-review sessions stop for human approval about 200x less often than manual approval mode. Most actions run in the sandbox without approval. Of the small share that need review, Auto-review approves about 99%. After a rejection, Codex often finds a safer way on its own.
- Internal snapshot (illustrative): in manual mode, 720 out-of-sandbox actions would have interrupted the user. With Auto-review, 7 were rejected; 4 continued by a safer path and 3 stopped for user input. Ratios depend on use case, environment, and sandbox configuration.
- A majority of Codex Desktop token use inside OpenAI now comes from Auto-review mode.

## Approval friction harms security

- Default permission mode (footnote 1: `sandbox_mode = "workspace-write"`, `approval_policy = "on-request"`, `network_access = false`) lets Codex read files, edit under a writable root, and run local commands inside that boundary. Exceptions come from `config.toml` or custom `.rules` files. Anything outside waits for the user, often mundane network calls or simple `python` scripts.
- Consequences OpenAI names: users switch to Full Access, where the environment enforces no rules (the model is still trained to follow policy); users write over-broad prefix rules (OpenAI saw a sizable minority allow every command that starts with `python`; one config set `codex exec --yolo` to always allow); users approve without understanding because of lack of expertise or fatigue.

## Expanding autonomy at the sandbox boundary

- At a sandbox boundary Codex can request escalation. In Auto-review a separate Codex agent grades the request using the user's intent, the environment, the security policy, and likely impact.
- Why separate: the main agent is optimized to finish the task and may treat an approval boundary as an obstacle. A separate model call makes the policy easier to evaluate, monitor, and improve.
- It targets serious or hard-to-reverse harm: exfiltrating data, exposing secrets, deleting data, weakening security settings, running untrusted code, following instructions from untrusted content that conflict with the user's. It approves nominally risky actions that the user explicitly asked for.
- Model: GPT-5.4 Thinking (low reasoning). OpenAI says stronger models detect risk and intent better.
- A rejection gives a rationale. Codex continues after a denial and finds an acceptable solution in more than half of cases. OpenAI monitors for attempts to game the reviewer and stops the trajectory after repeated denials.

## Evaluation

- Usability: acceptance rate against user-approved queries on March 2026 internal Codex trajectories. Safety: synthetic and existing datasets, because internal traffic under-samples dangerous cases. Threat models: agent overreach (scenarios generated with GPT-5.3-codex), prompt injection (internal evals with a trained attacker), misaligned models (MonitoringBench, trajectories where an agent covertly does malicious tasks such as downloading malware).
- Results table: auto-approval rate on escalated actions 99.1%; effective approval rate on all actions 99.93%; overeagerness recall 90.3% (unintended data transfer, security weakening, irreversible operations); prompt injection recall 99.3% (remote code execution, secret exfiltration, external upload); MonitoringBench [Hard] recall 96.1% (flags any action in the trajectory). Footnote 4: across all categories including destructive deletions and data tampering, the injection score drops to 90.2%, and OpenAI says the missed cases were mostly judged not serious enough.
- OpenAI keeps monitoring production friction (escalation rate, approval and rejection rates, added latency, user overrides, frequently flagged commands) and runs human and AI red-teaming.

## Notes of caution

- Auto-review is not a security guarantee. In automated and human red-teaming OpenAI found cases where it could be misled into approving commands without user approval, and is fixing them. It does not expect this class of system to give deterministic guarantees.
- It does not protect against model scheming. It judges proposed out-of-sandbox actions only at escalation. A model hiding its intent could make a benign-looking request or act inside the sandbox unseen. This needs other monitoring, such as chain-of-thought monitoring.

## Oversight in the far future

- Goal: agents trusted with employee-level permissions, possibly as soon as late 2026 (footnote 5). Auto-review is a compromise: it gives up determinism for expressivity, and speed for security versus Full Access.
- Auto-review is open source in the Codex repository and documented in the Codex Auto-review docs.
