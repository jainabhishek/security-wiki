# Security (Claude Code docs) — Anthropic (raw capture)

> Source: https://code.claude.com/docs/en/security
> Publisher: Anthropic (code.claude.com) · Date: living document (read 2026-12-16)
> Captured: 2026-12-16 via `tools/fetch_text.py` (full page read; condensed paraphrase).

## How Anthropic approaches security

- Claude Code is built under Anthropic's security program. Certificates (SOC 2 Type 2 report, ISO 27001) are at the Anthropic Trust Center.

### Permission-based architecture

- A session's permission mode sets which actions Claude can take without asking.
- Auto mode: the built-in starting mode for interactive terminal and VS Code sessions. A separate classifier model reviews actions and blocks those it judges unsafe. Your explicit ask and deny rules still apply. Your organization can turn auto mode off.
- Manual mode: starts with read-only permissions. It asks before edits, tests, or commands. You approve once or allow from then on. A built-in set of read-only commands (`ls`, `cat`, `git status`) runs without asking.

### Built-in protections

- Sandboxed Bash tool: filesystem and network isolation. Configure with `/sandbox`.
- Working directory boundary: in Manual mode, file tools ask before reading or writing outside the start folder and its subfolders. Some own files (auto memory) are exempt. The boundary is a prompt, so an approved Bash command can still write anywhere your user can. Add an additional directory to read without a prompt; turn on sandboxing to restrict Bash at the OS level.
- Prompt fatigue mitigation: allowlist safe commands per user, per codebase, or per organization.
- Accept Edits mode: auto-approves file edits and a fixed set of filesystem commands (`mkdir`, `touch`, `rm`, `mv`, `cp`, `sed`) for paths in the working directory. Other non-read-only commands and out-of-scope paths still prompt on your computer.
- User responsibility: you must review proposed code and commands before you approve them.

## Prompt injection protections

- Permission system: sensitive operations need explicit approval in Manual mode.
- Network command approval: in Manual mode, `curl` and `wget` prompt by default. Approve once or add an allow rule such as `Bash(curl *)`. To stop them, add to `permissions.deny`. A deny rule matches the command text as written, so for network enforcement that does not depend on command text, use sandbox network isolation.
- Privacy safeguards: limited retention, restricted access to session data, user control over training preferences (consumer users).
- Network request approval: most network tools need approval by default in Manual mode.
- Web page summaries: for most WebFetch calls, a separate model call reads the page and Claude receives its answer, not the raw page.
- Trust verification: a workspace trust dialog appears for untrusted folders. Servers in a project's `.mcp.json` have their own approval prompt. A `-p` session shows neither prompt. When you start in the home directory, trust is held for that session only; start from a project subdirectory to save trust.
- Prompts for commands Claude Code cannot analyze: in Manual mode it asks before running a Bash command it cannot fully analyze. An allow rule for part of a command, such as `Bash(git *)`, does not skip that prompt. Sandboxed commands in auto-allow mode can run without it.
- Fail-closed matching: unmatched commands need approval by default in Manual mode.
- Credential storage: macOS Keychain when available; on Linux a file with mode `0600`; on Windows a file that inherits the profile directory's access controls.
- Windows WebDAV risk: do not enable WebDAV or allow access to paths like `\\*`. WebDAV is deprecated by Microsoft and may let Claude Code trigger network requests that bypass the permission system.
- Best practices for untrusted content: review suggested commands; do not pipe untrusted content directly to Claude; verify changes to critical files; use virtual machines for scripts and tool calls, especially with external web services; report suspicious behavior with `/feedback`.
- Anthropic says no system is immune to all attacks.

## MCP security

- Project-scoped servers live in `.mcp.json`, which can be checked into source control. Servers at other scopes, claude.ai connectors, and plugins are configured elsewhere, so `.mcp.json` does not show every server a session can load. Managed MCP configuration restricts servers for an organization.
- Anthropic encourages writing your own MCP servers or using trusted providers. It reviews connectors against listing criteria before adding them to its Directory, but does not security-audit or manage any MCP server.

## IDE security

Pointer to the built-in IDE MCP server page.

## Cloud execution security

- Default: each session runs commands and edits in an isolated, Anthropic-managed VM. Self-hosted environments put isolation, egress, and git credentials on your deployment.
- Network access: limited by default; can be disabled or limited to specific domains.
- Credential protection: GitHub credentials are stored encrypted on Anthropic servers and never enter the VM. The VM holds a short-lived credential scoped to the session. GitHub traffic goes through an Anthropic proxy that attaches the credential on the server side.
- Push restrictions: the proxy rejects branch deletions and pushes of anything but a branch (for example a tag). Branch protection rules and rulesets apply to the GitHub access you connected. A rule that this access can bypass does not block a session's push.
- Audit logging of all operations; automatic cleanup after inactivity; deletion on request.
- Remote Control sessions: the web UI connects to a Claude Code process on your machine. Execution and file access stay local; traffic goes over TLS through the Anthropic API; the transcript is stored on Anthropic servers while connected to sync devices. No cloud VMs or sandboxing. It uses several short-lived, narrow credentials.

## Best practices

- Sensitive code: review all changes; use project-specific permission settings; for extra isolation run the whole local Claude Code process inside the sandbox runtime or a dev container; audit permissions with `/permissions`.
- Teams: use managed settings; share approved permission configurations in version control; train people; monitor usage with OpenTelemetry metrics; audit or block settings changes with `ConfigChange` hooks.
- Reporting vulnerabilities: do not disclose publicly; use Anthropic's HackerOne program; include reproduction steps; allow time to fix.

## Related resources named

Security guidance plugin; `/security-review` command (on-demand security pass over the branch's changes); sandbox environments comparison; sandboxing; permissions; monitoring usage; development containers; Anthropic Trust Center; CISO's guide to agentic AI.
