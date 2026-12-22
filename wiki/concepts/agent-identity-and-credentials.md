---
title: Agent identity and credentials
type: concept
created: 2026-12-16
updated: 2026-12-22
tags: [ai-agents, identity, credentials, least-privilege, oidc]
---

# Agent identity and credentials

> Which account an AI agent acts as, which keys it can read, and how to keep both narrow, short-lived, and separate from the developer's own.

## Definition

An agent acts in other systems: GitHub, a cloud account, a database, a chat tool. Each action needs an identity and a credential. The sources describe three questions.

1. **Whose identity does the agent use?** By default, Claude Code runs under its developer's identity ([[anthropic-securing-coding-agents-enterprise]]). Anthropic's agent identity model for Claude in Slack gives the agent its own admin-managed accounts instead ([[anthropic-agent-identity-access-model]]). OWASP calls the gap the "attribution gap": an agent with no identity of its own cannot get true least privilege ([[owasp-top-10-agentic-applications-2026]], `standard`).
2. **Which credentials can the agent read?** A token in the agent's environment, files, or context can be copied out by an injected instruction.
3. **How long do credentials last, and how far do they reach?** Short-lived, task-scoped credentials limit the damage.

OpenAI's white paper states the core problem: a valid credential grants access to a system but does not say which actions are authorized ([[openai-agent-security-enterprise]], `vendor-claim`). It also says a runtime credential is not task authority. OWASP gives a formula: effective scope is the user's permission, intersected with the agent's capability, intersected with the bound intent ([[owasp-securing-agentic-applications-v2]], `community-guide`).

## Why it matters

- A leaked write-access token is the first threat GitHub lists for hosted agents ([[github-s-agentic-security-principles-make-ai]], `vendor-claim`).
- `actions/checkout` stores `GITHUB_TOKEN` in `.git/config`. A live test found the token theft that simulated benchmarks missed. Setting `persist-credentials: false` removed that attack and cost nothing ([[arxiv-gitinject-real-world-prompt-injection-attacks-ai]], `preprint`).
- The Claude Code GitHub App holds a fixed permission set that you accept as a whole. GitHub does not let you accept a subset. For fewer permissions you create a custom GitHub App ([[anthropic-claude-code-github-actions]], `docs`).
- Agent API keys and tokens are targets. Anthropic reports a ShinyHunters-linked actor that scanned 1.8 million Android APKs for hard-coded secrets and moved from one developer token to cloud admin in about 3 hours ([[anthropic-detecting-countering-misuse-ai-september-2026]], `vendor-claim`).
- Humans, not agents, committed 67.6% of the genuine leaked secrets in agent pull requests (50 of 74). Reviewers flagged only 18.9% of the genuine secrets ([[arxiv-trust-but-verify-uncovering-security-debt-autonomous]], `preprint`). A measurement of real repositories finds AI-involved code has fewer hard-coded secrets than matched human code ([[arxiv-large-scale-comprehensive-measurement-ai-generated-code]], `preprint`). See Contradictions.
- Of 414 audited internet-facing MCP servers, 91.8% (380) lacked OAuth ([[arxiv-exposed-design-dynamic-security-assessment-internet-facing]], `preprint`).
- In a dev container with all prompts off, a malicious project can steal anything inside it, including the agent's own sign-in credentials ([[anthropic-development-containers]], [[openai-agent-approvals-security]], `docs`).

## What to do

1. **Give each agent its own identity.** Use a service account or app identity in GitHub, chat, and the data warehouse. Do not reuse a person's token. The Claude Code GitHub Action runs as its own GitHub App. Revoking one identity then cuts access everywhere ([[anthropic-agent-identity-access-model]], [[anthropic-securing-coding-agents-enterprise]], [[microsoft-sdl-evolving-security-practices-ai-powered]]).
2. **Keep real secrets outside the agent.** Put a proxy or broker between the agent and the secret. Claude Code on the web keeps git credentials and signing keys outside the sandbox. A proxy checks the operation, then attaches the real token ([[anthropic-eng-claude-code-sandboxing]]). The `srt` tool can mask a secret so the proxy swaps in the real value only for allowed hosts ([[anthropic-sandbox-runtime]]). OpenAI uses a credential broker for persistent agents ([[openai-securing-persistent-agents-openclaw]]).
3. **Deny reads of credential paths.** Cover `~/.ssh`, `~/.aws`, `.env` files, and cloud credential folders. Do not mount them into containers ([[anthropic-bash-sandboxing-overview]], [[anthropic-development-containers]]). Exclude `GH_TOKEN` and `GITHUB_TOKEN` from the agent's shell environment. This does not hide credentials stored in files ([[openai-securing-persistent-agents-openclaw]]).
4. **Use short-lived, repository-scoped tokens.** In CI, use workload identity federation or OIDC instead of a stored key. Claude Code's GitHub Action takes `anthropic_federation_rule_id` and needs `id-token: write`. Cloud providers use OIDC with no static cloud credentials ([[anthropic-claude-code-github-actions]], [[anthropic-securing-coding-agents-enterprise]]). If Claude Code in a dev container uses Bedrock, Google Cloud, or Foundry, prefer workload identity. Anthropic also lists a Codespaces secret and `containerEnv` ([[anthropic-development-containers]]). This wiki adds one rule: never write a credential value in `devcontainer.json`, because teams commit that file.
5. **Set minimal `permissions:` on every workflow that runs an agent.** For example `issues: read` or `contents: read`. Split the work: one job reads with a read-only token, a second job posts with a write token ([[google-gemini-cli-github-actions-trust-guidance]], [[openai-codex-github-action]]). Install the GitHub App only on the repositories that need it.
6. **Use separate read and write credentials per service.** Attach the write credential only to a small, private context ([[anthropic-agent-identity-access-model]]). Request narrow OAuth scopes, and use a separate credential for each MCP server ([[owasp-mcp-security-cheat-sheet]]).
7. **Do not forward tokens.** Do not pass an MCP access token to an upstream API. Validate the audience. Use On-Behalf-Of token exchange (RFC 8693) ([[owasp-practical-guide-secure-mcp-server-development]], [[owasp-securing-agentic-applications-v2]]). Require OAuth on any HTTP MCP server ([[arxiv-exposed-design-dynamic-security-assessment-internet-facing]]).
8. **Lock the login path.** Deploy `forceLoginMethod` and `forceLoginOrgUUID` through device management. Add `allowedProviders` so a machine cannot send code to another provider. In Codex, pin login to one workspace and store credentials in the OS keyring ([[anthropic-authentication]], [[openai-running-codex-safely]]).
9. **Protect the agent's own keys.** Treat `CLAUDE_CODE_OAUTH_TOKEN` from `claude setup-token` as a long-lived secret. For rotating keys, use `apiKeyHelper` with a vault. Use it only on machines without `forceLoginOrgUUID`, because Claude Code refuses `apiKeyHelper` sessions when that key is set. Scan for AI API keys in CI and in built artifacts. Rotate on a schedule and on any leak ([[anthropic-authentication]], [[anthropic-detecting-countering-misuse-ai-september-2026]], [[owasp-secrets-management-cheat-sheet]]).
10. **Limit who can start an agent.** Keep write-access checks on. Limit `allowed_non_write_users` and `allowed_bots`, or `allow-users` and `allow-bots` for Codex ([[anthropic-claude-code-github-actions]], [[openai-codex-github-action]], [[github-s-agentic-security-principles-make-ai]]).
11. **Plan how to stop an agent.** Stopping execution and revoking authority are separate steps. Log who started the agent and which identity it used. Put both names in the commit ([[openai-agent-security-enterprise]], [[github-s-agentic-security-principles-make-ai]]).
12. **Set decoy secrets.** Put honeytokens where an agent should never look, and alert on any use ([[anthropic-containing-ai-agents-honeytokens]]).

## Evidence

- `standard`: OWASP's agentic list names identity and privilege abuse as ASI03 ([[owasp-top-10-agentic-applications-2026]]). ETSI EN 304 223 (V2.1.1, 2025-12) requires that permissions an AI system holds on other systems be limited to need ([[etsi-en-304-223-v2-1-1]]). NIST runs an agent standards initiative with research on agent authentication and identity, and a concept paper on agent identity and authorization ([[nist-ai-agent-standards-initiative]]). The initiative page is a program page and has no technical requirements.
- `community-guide`: the OWASP guides on MCP, agents, and secrets ([[owasp-mcp-security-cheat-sheet]], [[owasp-secrets-management-cheat-sheet]], [[owasp-ai-agent-security-cheat-sheet]]).
- `docs`: Claude Code authentication and GitHub Action settings. They state behavior and carry version limits ([[anthropic-authentication]]).
- `vendor-claim`: the agent identity design of Anthropic and the persistent-agent controls of OpenAI. Both describe designs and report no outcome data. The Anthropic page mixes shipped and planned features ([[anthropic-agent-identity-access-model]]).
- `preprint`: the CI token theft and the secret-leak studies.
- CISA's guidance on agentic AI names an identity risk group. Only its landing page was read ([[cisa-careful-adoption-agentic-ai-services]]).

## Tools and standards

- [[claude-code]], [[codex]], [[model-context-protocol]], [[github]].
- [[owasp-agentic-top-10]], [[owasp-llm-top-10]], [[saif]], [[nist-ssdf]].
- [[anthropic]], [[openai]], [[microsoft]]: Microsoft's Entra Agent ID adds identity types for local agents ([[microsoft-agents-newest-insiders-security-must-move-their]]).

## Related concepts

- [[coding-agent-security]], [[agent-sandboxing]], [[agent-permissions-and-approvals]].
- [[secrets-management]]: storage and rotation.
- [[repository-access-control]], [[ci-cd-security]], [[mcp-security]], [[agent-monitoring-and-audit-logging]].

## Contradictions / open questions

- **Secrets in AI code.** One study finds humans committed 67.6% of genuine leaked secrets in agent pull requests ([[arxiv-trust-but-verify-uncovering-security-debt-autonomous]], 2026-07-14). Another finds AI-involved code has fewer hard-coded secrets than matched human code ([[arxiv-large-scale-comprehensive-measurement-ai-generated-code]]). The datasets differ. Do not merge the two rates.
- **Login limits have gaps.** `forceLoginOrgUUID` does not cover `claude setup-token` or `/install-github-app`, which enforce only `forceLoginMethod`. It does not check saved Console credentials at startup ([[anthropic-authentication]]). The same page says that the key makes Claude Code refuse sessions that use `ANTHROPIC_API_KEY`, `ANTHROPIC_AUTH_TOKEN`, or `apiKeyHelper`. Test on your own machines.
- **Default identity.** Claude Code runs as the developer by default. Anthropic's identity model for Slack uses the agent's own accounts ([[anthropic-securing-coding-agents-enterprise]], [[anthropic-agent-identity-access-model]]). Those are two products. No source shows a per-developer agent identity for local Claude Code.
- **Planned features.** Just-in-time grants and an identity-aware overlay were planned, not shipped, when the Anthropic article was written ([[anthropic-agent-identity-access-model]]). Check current docs.
- **Standards in motion.** The NIST page now carries the title "SI Agent Standards Initiative", and its text uses "SI" for "AI" ([[nist-ai-agent-standards-initiative]], updated 2026-11-09). OpenAI cites IETF drafts for agent authorization that are not final ([[openai-securing-persistent-agents-openclaw]]).
- **Gaps.** No source gives a tested design for per-agent identity on a developer laptop. The NSA joint guidance on AI supply chain and the CISA agentic guidance full text were not read.

## Appears in
- [[anthropic-agent-identity-access-model]]
- [[anthropic-authentication]]
- [[anthropic-bash-sandboxing-overview]]
- [[anthropic-claude-code-github-actions]]
- [[anthropic-configure-auto-mode]]
- [[anthropic-connect-claude-code-tools-mcp]]
- [[anthropic-contain-claude-across-products]]
- [[anthropic-containing-ai-agents-honeytokens]]
- [[anthropic-detecting-countering-misuse-ai-september-2026]]
- [[anthropic-development-containers]]
- [[anthropic-eng-claude-code-sandboxing]]
- [[anthropic-mapping-ai-enabled-cyber-threats]]
- [[anthropic-sandbox-runtime]]
- [[anthropic-securing-ai-native-sdlc]]
- [[anthropic-securing-coding-agents-enterprise]]
- [[anthropic-security]]
- [[arxiv-defeating-prompt-injections-design]]
- [[arxiv-exposed-design-dynamic-security-assessment-internet-facing]]
- [[arxiv-gitinject-real-world-prompt-injection-attacks-ai]]
- [[arxiv-large-scale-comprehensive-measurement-ai-generated-code]]
- [[arxiv-securing-ai-agents-information-flow-control]]
- [[arxiv-trust-but-verify-uncovering-security-debt-autonomous]]
- [[cisa-careful-adoption-agentic-ai-services]]
- [[etsi-en-304-223-v2-1-1]]
- [[github-s-agentic-security-principles-make-ai]]
- [[google-evolving-role-red-team-era-agentic-security]]
- [[google-faq]]
- [[google-gemini-cli-github-actions-trust-guidance]]
- [[google-saif-components-generative-ai-systems]]
- [[microsoft-agents-newest-insiders-security-must-move-their]]
- [[microsoft-red-teaming-network-agents-understanding-what-breaks]]
- [[microsoft-sdl-evolving-security-practices-ai-powered]]
- [[microsoft-securing-ai-agents-when-ai-tools-move]]
- [[microsoft-securing-future-july-2026-progress-report-microsoft]]
- [[microsoft-state-mcp-security-2026]]
- [[microsoft-taxonomy-failure-modes-agentic-ai-systems-v2]]
- [[microsoft-updating-taxonomy-failure-modes-agentic-ai-systems]]
- [[nist-ai-agent-standards-initiative]]
- [[nist-ai-risk-management-framework]]
- [[openai-agent-approvals-security]]
- [[openai-agent-security-enterprise]]
- [[openai-building-mcp-servers-plugins-api-integrations]]
- [[openai-codex-github-action]]
- [[openai-expanding-daybreak-as-cyber-defense-window-narrows]]
- [[openai-gpt-6-cyber-system-card]]
- [[openai-introducing-trusted-access-cyber]]
- [[openai-mcp-servers]]
- [[openai-model-context-protocol]]
- [[openai-running-codex-safely]]
- [[openai-scaling-trusted-access-cyber-gpt-5-5]]
- [[openai-securing-persistent-agents-openclaw]]
- [[openai-security-privacy]]
- [[openssf-finding-fixing-software-vulnerabilities-ai-guide-developers]]
- [[owasp-ai-agent-security-cheat-sheet]]
- [[owasp-mcp-security-cheat-sheet]]
- [[owasp-practical-guide-secure-mcp-server-development]]
- [[owasp-secrets-management-cheat-sheet]]
- [[owasp-securing-agentic-applications-v2]]
- [[owasp-top-10-agentic-applications-2026]]
- [[owasp-top-10-llm-applications-2026]]
