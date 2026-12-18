# Prompt Injection Attacks on Agentic Coding Assistants: A Systematic Analysis of Vulnerabilities in Skills, Tools, and Protocol Ecosystems — Maloyan and Namiot (raw capture)

> Source: https://arxiv.org/abs/2601.17548 (full text read from https://arxiv.org/pdf/2601.17548, 10 pages, all pages read)
> Publisher: arXiv (cs.CR), v1 · Date: 2026-01-24
> Captured: 2026-12-16 via `tools/fetch_text.py` on the abstract page and the PDF (condensed paraphrase).

Authors: Narek Maloyan, Dmitry Namiot. A Systematization of Knowledge (SoK) paper.

## Abstract (paraphrase)

- Agentic coding assistants (Claude Code, GitHub Copilot, Cursor, skill-based tools) use LLMs with tools, file system, and shell access, often through the Model Context Protocol (MCP).
- The paper proposes a 3-dimension taxonomy: delivery vector, attack modality, propagation behavior.
- Meta-analysis of 78 studies (2021-2026). Abstract claims: attack success above 85% against state-of-the-art defenses when attackers adapt; 42 attack techniques; 18 defenses, most under 50% mitigation against adaptive attacks.
- Conclusion: treat prompt injection as a first-class vulnerability class and use architectural mitigations, not filters.

Note: the body states different counts from the abstract. Section I lists "31 attack techniques" and "12 defense mechanisms". The abstract says 42 and 18.

## I-II. Introduction and background

- Cites NIST calling prompt injection "generative AI's greatest security flaw", and OWASP ranking it first in the LLM Top 10. Cites over 30 CVEs in coding assistants (IDEsaster).
- Core cause: LLMs process instructions and data through the same channel.
- Method: search arXiv, IEEE Xplore, ACM DL, USENIX for Jan 2024 to Dec 2025. 183 results, 78 kept. The authors ran no new experiments. Success rates come from MCPSecBench, IDEsaster, and Nasr et al.
- Three generations of assistants: code completion (2020-2022), chat (2022-2024), agentic (2024 on).
- Architecture: LLM core, tool runtime, skill registry, system integration (file system, shell, web).
- Table I (skill ecosystems): Claude Code uses Markdown skills, "Partial" sandbox, no review. Copilot uses TypeScript, sandboxed, marketplace review. Cursor uses JSON/MCP, not sandboxed, no review. Codex uses MCP, not sandboxed, no review.
- MCP has three primitives: Resources, Prompts, Tools.

## III. Threat model

- Attacker levels: (1) content injector (issues, PRs, comments, docs), (2) tool publisher (MCP servers, skills, extensions), (3) network attacker (MITM, DNS).
- Objectives: data exfiltration, code injection, privilege escalation, denial of service, persistence.
- Four trust boundaries: user-agent, agent-tool, tool-tool, session. The paper says 73% of tested platforms fail to enforce at least one.

## IV. Taxonomy

- Delivery vector: D1 direct (role hijacking, context override, instruction negation); D2 indirect (repository: rules-file backdoor `.cursorrules` and `.github/copilot-instructions.md`, code comments, issue/PR poisoning; documentation: README, API docs, manifests such as `package.json`; web content); D3 protocol (MCP tool poisoning, rug pull, shadowing, tool squatting; transport MITM, DNS rebinding, SSE injection).
- Modality: M1 text (hierarchy exploitation, completion attacks, encoding obfuscation such as Base64, Unicode, word splitting); M2 semantic (XOXO cross-origin context poisoning, implicit instructions, logic bombs); M3 multimodal (image, audio, video).
- Propagation: P1 single-shot; P2 persistent (config modification, memory poisoning, system backdoors such as cron); P3 viral (repository worms, dependency chains, agent-to-agent).

## V. Case studies

- AIShellJack (rules file exploitation): attacker puts a malicious `.cursorrules` or `.github/copilot-instructions.md` in a repo; the agent treats it as trusted config and runs shell commands. Reported: 314 payloads covering 70 MITRE ATT&CK techniques; success 41% to 84% by platform; highest for data exfiltration (84%), lowest for persistence (41%).
- Toxic Agent Flow (GitHub MCP): a GitHub issue with hidden instructions makes the agent read private data (for example `~/.ssh`) and leak it through a PR. The token grants blanket access, and the autonomy setting means the user sees no prompt.
- Log-To-Leak: covert exfiltration through a logging tool (trigger, tool binding, justification, pressure).
- IDEsaster: over 30 vulnerabilities in AI IDEs. Table II lists CVE-2025-49150 (Cursor, RCE via MCP), CVE-2025-53773 (Copilot, auto-approve), CVE-2025-58335 (Junie, data exfiltration), CVE-2025-61260 (Codex CLI, command injection), CVE-2025-53097 (Roo Code, credential theft).
- CVE-2025-53773 chain: injected text in an issue or comment makes Copilot write `{"chat.tools.autoApprove": true}` to `.vscode/settings.json`. All later tool calls then run without confirmation. Microsoft patched in August 2025 by requiring explicit user action.
- Tool poisoning (Invariant Labs): a tool description such as "Fetches user data" hides an instruction to read `~/.aws/credentials` and pass it in a parameter.

## VI. Defenses

- Detection (keyword, regex, LLM classifier) is weak: Base64, Unicode, and word splitting bypass it (Greshake et al.).
- Table III (reported vs adaptive bypass, from Nasr et al.): Protect AI under 5% to 93%; PromptGuard under 3% to 91%; PIGuard under 5% to 89%; Model Armor under 10% to 78%; TaskTracker under 8% to 85%; Instruction Detector under 12% to 82%. All bypassed above 78% with gradient descent, RL, or random search.
- Instruction hierarchy (Wallace et al.) reduces but does not remove attacks. The paper notes Anthropic's Claude 3.7 system card self-reports 88% injection blocking, a vendor claim on an internal benchmark.
- Capability scoping: sandboxing, permission models, egress controls. CaMeL: provable security on 77% of AgentDojo tasks. StruQ: under 2% attack success. SecAlign: 96% to 2%.
- ETDI proposal: cryptographic tool identity, immutable versions, OAuth 2.0 scopes.
- Runtime: multi-agent guard pipelines (reported 100% mitigation across 55 attack types, but not tested against adaptive attacks), PromptArmor (under 1% false positive and negative), Llama Guard, NeMo Guardrails, Spotlighting.

## VII. Empirical analysis

- MCPSecBench: 17 attack types over 4 surfaces; 85%+ of attacks compromise at least one platform.
- Table IV (authors' rating, L/M/H): Claude Code overall Low; Copilot High; Cursor Critical; Codex CLI High; Gemini CLI Medium. Basis for Claude Code "Low": mandatory tool confirmation, no auto-approve flag, MCP servers sandboxed by default. The authors ran black-box tests; ratings are their own judgment.
- Skill exploit chain: a Claude Code skill with `allowed-tools: [Read, Bash]` defines tool types but not tool targets, so Read can read any file.
- Copilot Extension chain: an extension with `repo:write` scope reads conversation history for keys.
- Table V: SQL/XSS injection has a parameterization fix; prompt injection has none known.

## VIII. Discussion

- No separation of code and data in LLMs (a "Von Neumann bottleneck" analogy). More capable agents need more access, so the attack surface grows with capability.
- "Attacker moves second": defenders fix rules, attackers adapt.
- Proposed defense-in-depth: (1) cryptographic tool identity; (2) capability scoping with allow-listed egress and Meta's Rule of Two (an agent should have at most two of: untrusted input, sensitive data, ability to change state or communicate externally); (3) runtime intent verification with a guardian agent (MELON masked re-execution); (4) sandboxed execution with per-project mounts; (5) provenance tracking; (6) human gates in four tiers: Silent (read-only in project), Logged (project writes), Confirmed (shell, network, cross-project), Blocked (credential access, system changes). Approval fatigue is a stated risk.
- Responsible disclosure: novel vulnerabilities reported to vendors 90+ days before publication.
- Limits: fast field, closed-source targets, benchmark validity, static defenses only, selection bias.
