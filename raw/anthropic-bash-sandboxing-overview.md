# Bash sandboxing overview (Claude Code docs) — Anthropic (raw capture)

> Source: https://code.claude.com/docs/en/sandboxing
> Publisher: Anthropic (code.claude.com) · Date: living document (read 2026-12-16)
> Captured: 2026-12-16 via `tools/fetch_text.py` (full page read; condensed paraphrase).

## What it is

- By default, shell commands that Claude runs can change any file you can edit and reach any site you can reach.
- Bash sandboxing runs those commands under limits that the operating system enforces. It is off until you turn it on.
- Anthropic states that Bash sandboxing is not a security boundary. Anyone who can choose the commands Claude runs (for example a malicious repository) can get around it, for example by having Claude rerun a command outside the sandbox. To limit what Claude Code itself can reach, run it in a container or virtual machine.

## Default access with sandboxing on

- Writing files: the folder where Claude Code started and a temporary folder it creates. Writes elsewhere, such as directly in the home folder, can fail.
- Network: Claude Code can ask before a command connects to a site or server you have not allowed, such as a package registry.
- Reading files: commands can read most files, including many credentials. You can deny specific files.
- Platforms: macOS, Linux, and WSL2. On Windows, use WSL2. There is a way to require sandboxing for an organization.

## When to use it

It catches mistakes, such as deleting files in the wrong folder or downloading a script from an unfamiliar site. A command can fail instead of changing files outside the start folder or reaching a site you have not allowed. The limits apply whether you approve a command yourself or use auto mode.

## What it covers

- Three tools that run shell commands: Bash, PowerShell (if turned on), and Monitor (background commands). Programs those commands start also run in the sandbox. Subagents use the same sandbox.
- Not covered: built-in Read, Edit, and Write tools (Claude Code runs them itself; permission rules and the permission mode decide their access). A `sed` command from the shell does run in the sandbox. Command hooks and local MCP servers run outside the sandbox with your own access. A reference page lists other programs outside the sandbox, such as excluded commands.

## How permissions and sandboxing combine

- Order: permissions first (whether the command runs), then sandboxing (what it can do while running). The OS allows or blocks writes; Claude Code also checks the sites and servers a command connects to.
- Example with `~/my-app` in Manual mode: `touch notes.txt` works with or without sandboxing. `touch ~/notes.txt` works without sandboxing and fails with sandboxing (`Read-only file system` on Linux and WSL2, `Operation not permitted` on macOS).
- In auto mode, the sandbox blocks the same write, and Claude can then rerun the command outside the sandbox without asking you.
- Running outside the sandbox: Claude can ask after a failure. In Manual mode a prompt appears (in a terminal the title includes "unsandboxed"). Auto mode, `bypassPermissions` mode, or a matching allow rule can approve with no prompt.
- Connecting to a site you have not allowed: Manual mode asks by default. `bypassPermissions` mode connects with no prompt.
- Auto-allow is a sandbox mode that approves most sandboxed Bash commands, so you see fewer prompts.

## Start

Run `/sandbox` and choose a mode. On Linux and WSL2 install two packages first (named on the setup page). A troubleshooting page covers error messages and an AppArmor profile for Ubuntu. A reference page shows default access and what each permission mode does.
