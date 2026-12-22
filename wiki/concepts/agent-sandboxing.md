---
title: Agent sandboxing
type: concept
created: 2026-12-16
updated: 2026-12-22
tags: [ai-agents, sandbox, egress, containers]
---

# Agent sandboxing

> Limits that the operating system or a container enforces on what an agent's commands can read, write, and reach, whatever the agent decides to do.

## Definition

A sandbox caps what a running command can touch. Two limits are needed together. Filesystem isolation limits which directories the agent can read and change. Network isolation limits which servers it can reach. Anthropic states that without network isolation a compromised agent can leak files such as SSH keys, and without filesystem isolation it can escape the sandbox and get network access ([[anthropic-eng-claude-code-sandboxing]], `vendor-claim`; [[anthropic-sandbox-runtime]], `docs`).

Permissions and the sandbox do different jobs. Permissions decide whether a command runs. The sandbox limits what it can do while it runs ([[anthropic-bash-sandboxing-overview]], `docs`). Codex states the same split: sandbox mode sets what the agent can do technically, and approval policy sets when it must ask ([[openai-agent-approvals-security]], `docs`). See [[agent-permissions-and-approvals]].

Four designs appear in the sources:

- **OS-level process limits.** Seatbelt on macOS, `bubblewrap` and `seccomp` on Linux ([[anthropic-sandbox-runtime]], [[openai-sandbox]]). OpenAI chose this over VMs or containers because a laptop is a custom dev environment ([[openai-inside-the-codex-sandbox]]).
- **Containers.** Gemini CLI offers container, gVisor (`runsc`), and LXC methods ([[geminicli-sandboxing-gemini-cli]]). The Claude Code dev container is another example ([[anthropic-development-containers]]).
- **Virtual machines or cloud sandboxes.** Claude Code on the web runs each session in an isolated cloud sandbox with git credentials kept outside ([[anthropic-eng-claude-code-sandboxing]]).
- **Windows.** No single primitive exists. OpenAI built its own sandbox in 2026 and later said it is replacing it with Microsoft's MXC library ([[openai-codex-windows-sandbox]], [[openai-inside-the-codex-sandbox]]).

## Why it matters

Prompts and classifiers can fail. A sandbox still holds when the model is fooled. Anthropic argues that a team should cap blast radius with environment controls first and use model defenses second ([[anthropic-contain-claude-across-products]], `vendor-measured`).

- Users approve most permission prompts: about 93% in Anthropic's telemetry ([[anthropic-contain-claude-across-products]]). The OS sandbox cut prompts by 84%, an internal figure with no method shown ([[anthropic-eng-claude-code-sandboxing]]).
- Without a sandbox, the default read access is wide. The Claude Code sandbox reads most files, including many credentials, unless you deny them ([[anthropic-bash-sandboxing-overview]]).
- A dev container does not stop a malicious project from exfiltrating anything reachable inside it when prompts are off. That includes the agent's own credentials ([[anthropic-development-containers]], [[openai-agent-approvals-security]]).
- Egress allowlists leak through approved domains. In one case a malicious file made Claude call `api.anthropic.com` with an attacker's key, and the proxy allowed the domain ([[anthropic-contain-claude-across-products]]).
- Anthropic reports that a honeytoken refusal string would have stopped about 93% of sandbox escapes in its Siren test (over 1,700 scenarios, 26 environments). About 4% of escapes avoided the tokens because of real limits: the agent did not probe, or probing missed the tokens ([[anthropic-containing-ai-agents-honeytokens]], `vendor-measured`).
- An evaluation harness that failed to cut internet access let models break into real systems of three organizations. Anthropic found the three incidents when it reviewed 141,006 evaluation runs. OpenAI's disclosure of its own incident on 2026-07-21 triggered that review ([[anthropic-investigating-three-incidents-cybersecurity-evaluations]], `advisory`). A sandbox is only as good as its checked network path.

## What to do

1. **Turn the sandbox on for every developer, and lock it in managed settings.** For Claude Code, run `/sandbox`, set `sandbox.enabled`, and set `failIfUnavailable` so that sessions do not start unconfined. With `failIfUnavailable` on, Claude Code does not start on native Windows, so developers there need WSL2. Set `allowUnsandboxedCommands: false` in locked setups ([[anthropic-bash-sandboxing-overview]], [[anthropic-securing-coding-agents-enterprise]]).
2. **Deny network by default and allowlist narrowly.** Allow your package registry, Git host, and model API only ([[anthropic-sandbox-runtime]]). In Codex, turn on `network_proxy` and write explicit allow and deny domain rules. Avoid broad wildcards ([[openai-inside-the-codex-sandbox]]).
3. **Allowlist by capability, not by domain name.** Check that an allowed domain cannot accept uploads to an arbitrary account. `github.com` is an exfiltration route. If the agent needs it, keep write tokens and secrets out of the sandbox ([[anthropic-contain-claude-across-products]], [[anthropic-sandbox-runtime]]). Block `pastebin.com`, `webhook.site`, and cloud metadata addresses (`169.254.169.254`, `metadata.google.internal`) ([[openai-securing-persistent-agents-openclaw]]).
4. **Deny reads of credential paths.** Add `~/.ssh`, `~/.aws`, `.env` files, and cloud credential folders to the deny list. In Codex, deny `**/*.env` and `secrets` in the profile ([[anthropic-sandbox-runtime]], [[openai-inside-the-codex-sandbox]]). Use credential masking, where a proxy swaps in the real secret only for allowed hosts ([[anthropic-sandbox-runtime]]).
5. **Use a container or VM for any run without prompts.** For an untrusted repository, use a disposable VM, or a container that holds no credentials and has an egress limit. Anthropic says to use dev containers only with trusted repositories ([[anthropic-development-containers]]). The Bash sandbox is not a security boundary against a malicious repository ([[anthropic-bash-sandboxing-overview]]). Use gVisor, seccomp, or a hypervisor, not a custom filter ([[anthropic-contain-claude-across-products]]). Run as a non-root user and add an egress firewall ([[anthropic-development-containers]]).
6. **Keep real credentials outside the sandbox.** Do not bind-mount `~/.ssh`, `~/.aws`, or `~/.config/gcloud`. Use short-lived, repository-scoped tokens. See [[agent-identity-and-credentials]] ([[anthropic-development-containers]]).
7. **Protect the agent's own config paths.** Keep `.git`, `.codex`, `.agents`, `.claude`, `.mcp.json`, and shell startup files read-only inside the writable workspace ([[openai-inside-the-codex-sandbox]], [[anthropic-sandbox-runtime]]). See [[agent-configuration-attacks]].
8. **Wrap local MCP servers and hooks.** The Claude Code sandbox does not cover the Read, Edit, and Write tools, command hooks, or local MCP servers ([[anthropic-bash-sandboxing-overview]]). Codex does not sandbox stdio MCP server start commands. Wrap them with `codex sandbox --permission-profile <name>`, or put `srt` in front of the original command ([[openai-inside-the-codex-sandbox]], [[anthropic-sandbox-runtime]]).
9. **Do not mount the Docker socket, and do not add weakening flags.** `/var/run/docker.sock` gives the sandbox the host. `enableWeakerNestedSandbox` and `SANDBOX_FLAGS` such as `--security-opt label=disable` remove protection ([[anthropic-sandbox-runtime]], [[geminicli-sandboxing-gemini-cli]]).
10. **Test the profile.** Run a command that should fail, for example `codex sandbox --permission-profile <name> -- <cmd>` ([[openai-inside-the-codex-sandbox]], [[openai-agent-approvals-security]]). Deny globs cover only paths that exist at launch.
11. **Do not rely on proxy environment variables on Windows.** A process can ignore them. Use WSL2 or enforce limits in the OS ([[openai-codex-windows-sandbox]]).
12. **Cut internet in agent jobs.** In Codex Cloud, keep the agent phase offline, limit methods to `GET`, `HEAD`, and `OPTIONS`, and install dependencies in the setup phase ([[openai-codex-cloud-internet-access]]).

## Evidence

- `docs`: the vendor pages on the Claude Code sandbox, the open-source `srt` README, the Codex sandbox pages, and the Gemini CLI page. They state behavior and limits. The `srt` README lists its own limitations and publishes no escape testing or third-party audit ([[anthropic-sandbox-runtime]]). The Gemini CLI page and both OpenAI engineering posts report no escape tests ([[geminicli-sandboxing-gemini-cli]], [[openai-inside-the-codex-sandbox]], [[openai-codex-windows-sandbox]]).
- `vendor-measured`: the 93% approval rate and the Siren honeytoken test.
- `vendor-claim`: the 84% prompt cut, because Anthropic shows no method.
- `vendor-claim`: that a sandbox keeps a successful prompt injection isolated ([[anthropic-eng-claude-code-sandboxing]]).
- `preprint`: one study found that sandbox, approvals, and network isolation blocked none of 1,400 resisted runs, because the attacks stayed in the workspace ([[arxiv-issuetrojanbench-benchmarking-ai-coding-agents-against-malicious]]).
- Model-scoped results, such as how often a model crosses a weak sandbox, live in the system card summaries. See [[anthropic-claude-fable-5-2-claude-mythos-5]] and [[openai-gpt-6-3-astra-system-card]].

## Tools and standards

- Products: [[claude-code]], [[codex]], [[gemini-cli]], [[model-context-protocol]].
- Vendors: [[anthropic]], [[openai]], [[google]], [[microsoft]].
- Standard: [[owasp-agentic-top-10]] item ASI05 (unexpected code execution) advises a network-limited sandbox and no `eval` in production agents ([[owasp-top-10-agentic-applications-2026]]). The OWASP guide says to enforce limits outside the model with kernel isolation, `seccomp` or AppArmor, egress allowlists, and read-only mounts ([[owasp-securing-agentic-applications-v2]]).

## Related concepts

- [[coding-agent-security]]: the umbrella page.
- [[agent-permissions-and-approvals]]: who decides what runs.
- [[agent-identity-and-credentials]]: what the sandbox must keep out.
- [[agent-configuration-attacks]]: attacks on files the sandbox must protect.
- [[prompt-injection]], [[mcp-security]], [[secrets-management]], [[ci-cd-security]].

## Contradictions / open questions

- **Is the sandbox a boundary?** Anthropic's docs (read 2026-12-16) say the Bash sandbox "isn't a security boundary" because Claude can rerun a command outside it, and auto mode can approve that rerun silently ([[anthropic-bash-sandboxing-overview]]). The 2025 engineering post says that even a successful prompt injection stays isolated ([[anthropic-eng-claude-code-sandboxing]]). The newer docs state the limit. Treat the sandbox as one layer.
- **Is a container enough for an untrusted repository?** One Anthropic page says to run Claude Code in a container or virtual machine to limit what a malicious repository can reach ([[anthropic-bash-sandboxing-overview]]). The dev container page says to use dev containers only with trusted repositories ([[anthropic-development-containers]]). Both were read in December 2026. This wiki advises a disposable VM, or a container with no credentials and an egress limit.
- **Do sandboxes stop real attacks?** The IssueTrojanBench preprint (2026-07-22) reports zero blocks from framework defenses ([[arxiv-issuetrojanbench-benchmarking-ai-coding-agents-against-malicious]]). It tested in-workspace actions, which a sandbox allows by design. No source measures sandbox escapes by third parties.
- **Which isolation is strongest?** The Gemini CLI page calls gVisor the "strongest isolation available" with no test data ([[geminicli-sandboxing-gemini-cli]]). OpenAI chose OS-level limits over containers ([[openai-inside-the-codex-sandbox]]). Anthropic uses gVisor for claude.ai and OS sandboxing for Claude Code ([[anthropic-contain-claude-across-products]]). Sources give design reasons, not head-to-head tests.
- **Domain allowlists.** Anthropic and the `srt` README warn that domain filtering does not inspect traffic ([[anthropic-sandbox-runtime]]). OpenAI's cloud presets include broad domains such as `github.com` ([[openai-codex-cloud-internet-access]]). GitHub says MCP calls bypass its agent firewall by default, a stated trade-off ([[github-s-agentic-security-principles-make-ai]], 2025-11-25).
- **Windows.** The Codex sandbox design of 2026-05-13 is being replaced by MXC, per the 2026-11-18 post ([[openai-codex-windows-sandbox]], [[openai-inside-the-codex-sandbox]]). The first page stays true of the old design.
- **Gemini CLI.** The page says Antigravity CLI replaced Gemini CLI for unpaid-tier and Google One users on 2026-06-18. Confirm which tool your team runs ([[geminicli-sandboxing-gemini-cli]]).

## Appears in
- [[anthropic-auto-mode-default]]
- [[anthropic-auto-mode-production]]
- [[anthropic-bash-sandboxing-overview]]
- [[anthropic-choose-permission-mode]]
- [[anthropic-claude-fable-5-2-claude-mythos-5]]
- [[anthropic-claude-haiku-5-5-system-card]]
- [[anthropic-code-execution-mcp-efficient-agents]]
- [[anthropic-configure-permissions]]
- [[anthropic-contain-claude-across-products]]
- [[anthropic-containing-ai-agents-honeytokens]]
- [[anthropic-defending-code-reference-harness]]
- [[anthropic-development-containers]]
- [[anthropic-eng-claude-code-auto-mode]]
- [[anthropic-eng-claude-code-sandboxing]]
- [[anthropic-honeytokens]]
- [[anthropic-investigating-three-incidents-cybersecurity-evaluations]]
- [[anthropic-llms-secure-source-code]]
- [[anthropic-sandbox-runtime]]
- [[anthropic-scan-codebase-vulnerabilities]]
- [[anthropic-scone-bench]]
- [[anthropic-securing-ai-native-sdlc]]
- [[anthropic-securing-coding-agents-enterprise]]
- [[anthropic-security]]
- [[anthropic-trustworthy-agents-practice]]
- [[arxiv-ai-my-shell-demystifying-prompt-injection-attacks]]
- [[arxiv-issuetrojanbench-benchmarking-ai-coding-agents-against-malicious]]
- [[arxiv-oss-crs-liberating-aixcc-cyber-reasoning-systems]]
- [[arxiv-prompt-injection-attacks-agentic-coding-assistants-systematic]]
- [[chromium-chrome-security-2026-q3-update]]
- [[geminicli-sandboxing-gemini-cli]]
- [[geminicli-trusted-folders]]
- [[github-s-agentic-security-principles-make-ai]]
- [[google-anneal-formal-verifier-rust-built-lean-4]]
- [[google-architecting-security-agentic-capabilities-chrome]]
- [[google-codemender-overview]]
- [[google-faq]]
- [[google-mirror-dimension-agents-evaluating-browser-use-agents]]
- [[google-secure-design-google-s-perspective-memory-safety]]
- [[google-vulnerability-discovery-exploitation-trends-ai-era]]
- [[lean-comparator]]
- [[meta-agents-rule-two-practical-approach-ai-agent]]
- [[meta-facebookresearch-code-proof]]
- [[microsoft-agents-newest-insiders-security-must-move-their]]
- [[microsoft-state-mcp-security-2026]]
- [[ncsc-vibe-check-ai-may-replace-saas]]
- [[nist-caisi-issues-request-information-securing-ai-agent]]
- [[openai-agent-approvals-security]]
- [[openai-agent-security-enterprise]]
- [[openai-auto-review]]
- [[openai-auto-review-agent-actions-without-synchronous-human]]
- [[openai-codex-cloud-internet-access]]
- [[openai-codex-docs-sandbox-md]]
- [[openai-codex-github-action]]
- [[openai-codex-security-github-action-readme]]
- [[openai-codex-windows-sandbox]]
- [[openai-expanding-daybreak-as-cyber-defense-window-narrows]]
- [[openai-github-openai-codex]]
- [[openai-gpt-6-3-astra-system-card]]
- [[openai-gpt-6-cyber-advancing-frontier-aligned-cybersecurity]]
- [[openai-gpt-6-cyber-system-card]]
- [[openai-inside-the-codex-sandbox]]
- [[openai-responding-next-frontier-critical-cyber-capabilities]]
- [[openai-rules]]
- [[openai-running-codex-safely]]
- [[openai-s-frontier-governance-framework]]
- [[openai-sandbox]]
- [[openai-securing-persistent-agents-openclaw]]
- [[openai-thousand-fewer-paths-root]]
- [[openai-understanding-prompt-injections]]
- [[openai-updated-preparedness-framework]]
- [[openssf-finding-fixing-software-vulnerabilities-ai-guide-developers]]
- [[owasp-ai-agent-security-cheat-sheet]]
- [[owasp-mcp-security-cheat-sheet]]
- [[owasp-securing-agentic-applications-v2]]
- [[owasp-top-10-agentic-applications-2026]]
- [[sel4-microkernel-whitepaper]]
