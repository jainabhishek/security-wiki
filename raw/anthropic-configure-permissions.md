# Configure permissions (Claude Code docs) — Anthropic (raw capture)

> Source: https://code.claude.com/docs/en/permissions
> Publisher: Anthropic (code.claude.com) · Date: living page, read 2026-12-16
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200, full text read; condensed paraphrase).

Version numbers quoted below are the Claude Code versions the page names for each behavior.

## Permission system

- Claude Code uses tiers. In Manual mode: read-only tools (file reads, Grep) need no approval inside the working directory and added directories. Bash commands need approval except a built-in read-only set. File edits need approval except Claude Code's own plan and auto-memory files. WebFetch needs approval except for preapproved documentation domains. WebSearch always needs approval.
- "Yes, and don't ask again" saves a Bash or WebFetch rule permanently to `.claude/settings.local.json` at the git repository root (through worktrees, to the main checkout). A file-edit approval lasts until the session ends.
- Some prompts offer only a one-time approval, because the prompt cannot show everything a saved rule would allow.
- Comments on prompts: press `Tab` on Yes or No to attach a note. `Enter` submits, `Tab` closes without answering, `Shift+Tab` closes on file prompts (before v2.1.235 it approved for the session and dropped the comment).

## Manage permissions

- `/permissions` lists every rule and its `settings.json` source. Changes apply from the next tool call in the same turn (before v2.1.234 they queued until the turn ended).
- Three rule kinds: allow, ask, deny. Evaluation order is deny, then ask, then allow. The first match wins. Specificity does not change the order. `Bash(aws *)` in deny blocks even a call that matches the narrower allow rule `Bash(aws s3 ls)`.
- A bare tool name in deny (for example `Bash`) removes the tool from Claude's context. A scoped deny (for example `Bash(rm *)`) leaves the tool and blocks matching calls. `EndConversation` cannot be removed while any other tool remains.
- Rules are enforced by Claude Code, not the model. Text in a prompt or `CLAUDE.md` does not change them.

## Permission modes

- `default` (labelled Manual): prompts before most edits, shell commands, network requests.
- `acceptEdits`: auto-accepts file edits and common filesystem commands (`mkdir`, `touch`, `mv`, `cp`) in the working directory and `additionalDirectories`.
- `plan`: reads and explores; no writes.
- `auto`: runs without routine prompts; a background classifier checks actions against the request.
- `dontAsk`: auto-denies everything that would prompt. Pre-approved tools and in-directory reads still run.
- `bypassPermissions`: skips prompts, including writes to protected paths such as `.git` and `.claude`. The page says to use it only in containers or VMs.
- Settings `permissions.disableBypassPermissionsMode` and `permissions.disableAutoMode` (value `"disable"`) switch those modes off. Put them in managed settings so users cannot override them. `permissions.denyInsteadOfPrompting: true` denies instead of prompting, for unattended sessions.

## Rule syntax

- Format: `Tool` or `Tool(specifier)`. `Bash(*)` equals `Bash`. Examples: `Bash(npm run build)`, `Read(./.env)`, `WebFetch(domain:example.com)`.
- `Edit(*)`, `Write(*)`, `NotebookEdit(*)` allow rules cover only the working directories. The bare name (`Edit`) also covers outside paths. Before v2.1.317 the `(*)` form acted as the bare name.
- Parameter rules `Tool(param:value)` for deny and ask only, for example `Agent(model:opus)`, `Agent(isolation:worktree)`, `Bash(run_in_background:true)`. One parameter per rule. `*` is a wildcard. A rule on a primary content field (`command`, `file_path`, `path`, `url`) is ignored with a warning, because compound commands would bypass it. MCP tools take parameter deny rules only through `--disallowedTools`.
- Bash wildcards: `*` matches any text. Put it after the subcommand. `Bash(git log *)` allows only `git log`. `Bash(git * main)` also matches `git -c core.fsmonitor=<script> diff main`, and Claude Code warns about a `*` before the subcommand. A trailing ` *` also matches the bare command (`Bash(ls *)` matches `ls` but not `lsof`). `Bash(ls:*)` is the same as `Bash(ls *)`.
- Example config: allow `Bash(npm run *)` and `Bash(git commit *)`; deny `Bash(git push *)`. A push written as `git -C . push` is not matched.
- Tool-name globs: deny and ask accept `"*"` and `"mcp__*"`. Allow accepts a glob only after a literal `mcp__<server>__` prefix. An unanchored allow glob is skipped.

## Tool-specific rules

- Bash compound commands. Separators `&&`, `||`, `;`, `|`, `|&`, `&`, newline. Every subcommand must be allowed. A deny or ask rule fires when any subcommand matches, including inside subshells, command substitution, and `for` bodies. A command ending in `&&` is treated as unparseable. "Yes, and don't ask again" on a compound saves one rule per subcommand, up to 5.
- Wrappers stripped before matching: `timeout`, `time`, `nice`, `nohup`, `stdbuf`, `command`, `builtin`, `noglob`; leading environment assignments (allow matches only known-safe variables, deny and ask match past any); `xargs` with no flags. Not stripped: `direnv exec`, `devbox run`, `mise exec`, `npx`, `docker exec`. So `Bash(devbox run *)` matches `devbox run rm -rf .`. Write `Bash(devbox run npm test)` instead.
- Exec wrappers (`watch`, `setsid`, `ionice`, `flock`) and `find` with `-exec`, `-delete`, `-rm`, `-fprint`, or `-files0-from` always prompt under a prefix rule. Use an exact-match rule or a PreToolUse hook.
- What a Bash rule does not match: `Bash(curl *)` does not stop `/usr/bin/curl ...` or `sh -c 'curl ...'`. `Bash(rm *)` does not stop `/bin/rm` or `bash -c 'rm ...'`. `Bash(git push *)` does not stop `git -C . push` or `git -c push.default=current push`. The page says these rules are not a security boundary. For enforcement, use the sandbox or a PreToolUse hook.
- Argument-constrained Bash rules are fragile. `Bash(curl http://github.com/*)` misses `curl -X GET http://github.com/...`, `https://`, redirects, and variables. The page suggests: deny `curl` and `wget`, allow `WebFetch(domain:github.com)`, pair with the sandbox network allowlist, or use a PreToolUse hook. A `CLAUDE.md` note does not enforce anything. WebFetch rules alone do not block network access if Bash is allowed.
- Read-only built-in set: `ls`, `cat`, `echo`, `pwd`, `head`, `tail`, `grep`, `find`, `wc`, `which`, `diff`, `stat`, `du`, `cd`, read-only `git`. These still prompt for paths outside the working directory, unquoted globs with write-capable flags, `docker` aimed at another daemon (`-H`, `--context`), `file -m`/`-f`, `git` in another repository after `cd` (v2.1.325+), `ps auxe` (v2.1.290+), `which -i`, Windows UNC paths, writes to `PATH` or `IFS`, unparseable commands, and commands over 10,000 characters. `cd` plus `git` prompts, because git can run hooks in the new directory.
- Redirections: `>`, `>>`, `2>` are checked against `Edit` rules, protected paths, and working directories. A `~` or glob target needs approval. `<` targets are checked against `Read` rules (v2.1.257+). `tee` targets are checked (v2.1.269+). `/dev/null`, `2>&1`, and here-docs are not checked.
- PowerShell: same rule shape. Cmdlet aliases are canonicalized (`Get-ChildItem` matches `gci`, `ls`, `dir`). Matching is case-insensitive. Not a security boundary.
- Read and Edit: `Edit` rules cover all built-in editing tools. `Read(path)` deny is best-effort for Grep, Glob, `@file` mentions, pasted image paths, and IDE context (image and directory checks need v2.1.290+). A `Read` deny also blocks Edit and Write on the path (Write check needs v2.1.228+). NotebookEdit needs its own `Edit` deny. `.claudeignore` has no effect; move entries to `Read` deny rules. Bash can still read a denied file indirectly (`grep -r` from its directory, or a script that opens the file). Use the sandbox for OS-level limits.
- `Write(path)`, `Glob(path)`, `Grep(path)` rules with a path do not match. Use `Edit(path)` or `Read(path)`.
- Path patterns use gitignore syntax. `//path` is absolute, `~/path` is from home, `/path` is relative to the settings source, `path` or `./path` is relative to the current directory. `Read(//Users/alice/secrets/**)` is absolute; `/Users/alice/file` is not. A `/path` rule in user settings anchors at `~/.claude/`, so use `//` or `~/` for rules that apply in every project.
- Depth: `Read(.env)` equals `Read(**/.env)`. `Edit(src/**)` as an allow rule matches only `<cwd>/src`; as a deny or ask rule it also matches `vendor/pkg/src`. `Edit(**/src/**)` matches at any depth in every rule type.
- `!` negation in deny and ask carves paths out of earlier rules from the same source only. It cannot reopen a file inside a directory that a rule blocks as a whole.
- Symlinks: an allow rule applies only if both the requested path and the resolved target match. A deny rule applies if either matches. The Edit and Write tools refuse a write to a path that is itself a symlink. Writes through a symlinked directory that resolve outside the working directories are not auto-approved in `acceptEdits`, and prompt in auto mode.
- Network paths (UNC on Windows, `/net` on macOS and Linux) always prompt for Read, Grep, Glob from v2.1.292, even with an allow rule, a hook, or auto mode. `dontAsk` denies them.
- WebFetch rules use `domain:` and match the hostname, case-insensitively. `domain:example.com` excludes subdomains. `domain:*.example.com` matches subdomains but not the apex. `domain:example.*` matches `example.org` but not `example.evil.com`. Wildcards need v2.1.172+. Bare `WebFetch` in allow does not change the sandbox host list. `WebFetch(domain:*)` in allow also lets sandboxed commands reach any host; in deny it blocks all hosts.
- MCP: `mcp__<server>` or `mcp__<server>__*` covers a server; `mcp__<server>__<tool>` one tool. Allow rules for MCP tools must not carry a specifier, or they match nothing. Characters such as `.` and spaces in server names become `_`. Plugin servers use `mcp__plugin_<plugin>_<server>__*`. A claude.ai connector tool that the organization sets to `ask` overrides allow rules and prompts even in `auto` and `bypassPermissions`.
- Agent: `Agent(Explore)`, `Agent(Plan)`, `Agent(my-custom-agent)` in deny block a subagent.
- `Cd` rules limit the user-run `/cd` command. Any `Cd` allow rule switches `/cd` to allowlist mode.

## Hooks and precedence

- PreToolUse hooks run before the prompt. A hook cannot override deny or ask rules: a matching deny blocks, a matching ask still prompts even if the hook returns `"allow"`. A hook that exits with code 2 blocks the call before allow rules are evaluated.
- To allow all Bash except a few commands: put `Bash` in allow and add a PreToolUse hook that rejects those commands.
- Plan mode: a hook `"allow"` has no effect on non-read-only calls (except `ExitPlanMode`). Auto mode: an `"allow"` from a hook in a skill, command, or subagent is ignored (v2.1.345+). Move a trusted hook into a settings file to lift that.
- Mods that handle `tool.check` answer after hooks. With managed settings, a `managed-mcp.json`, or a Team or Enterprise login, a built-in guard keeps deny rules, ask rules, and blocked hooks in force against a mod. Without those, a mod can approve calls that a hook blocked and some that a deny rule refused. Do not rely on a permission rule to stop a call a mod makes.

## Working directories

- Default access: the launch directory. Extend with `--add-dir`, `/add-dir`, or `additionalDirectories`. Adding a directory trusts it first in an interactive session (v2.1.326+).
- `permissions.blockReadsOutsideWorkingDirectories` and `permissions.blockWritesOutsideWorkingDirectories` (v2.1.314+) make file tools refuse outside paths in every mode, including `bypassPermissions`. The write key does not limit shell, MCP tools, or hooks.
- `/cd <path>` moves the session. It loads the new directory's project settings, hooks, `.mcp.json` servers, plugins, skills, and `env`, and prompts for trust (lists allow rules, directories, hooks, helpers).
- `--add-dir` directories load skills, commands, subagents, and only `enabledPlugins` and `extraKnownMarketplaces` from settings. `CLAUDE.md` loads from them only if `CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD=1`.

## Sandbox, managed settings, trust

- Permissions control tools, files, and domains. The sandbox gives OS-level limits for Bash, PowerShell, and Monitor commands and children. The page says the sandbox "isn't a security boundary". Claude Code merges both into the final sandbox config.
- `sandbox.autoAllowBashIfSandboxed: true` runs sandboxed Bash without prompts, even with a bare `Bash` ask rule. In plan mode and in auto mode (v2.1.345+) it does not approve commands.
- Managed settings cannot be overridden. `allowManagedPermissionRulesOnly` makes managed settings the only source of permission rules. A deny at any level wins over allow at any level.
- Project `permissions.allow` and `additionalDirectories` in `.claude/settings.json` apply only after the user accepts the workspace trust dialog. `deny` and `ask` rules apply without trust. Trust keys on the git repository root. A `.claude/settings.local.json` that git tracks, or a symlinked `.claude`, is treated as repository-supplied and held until trust.
- What runs before trust (parent folder trusted only, or `claude -p`/SDK never trusted): hooks in settings, the `env` block, helpers such as `apiKeyHelper`, and project skill hooks and `allowed-tools` are used. `.mcp.json` servers connect without asking in `claude -p`. `headersHelper` is not run. Project `allow` rules are not used.
- Before `claude -p` in an unfamiliar repository: pass `--setting-sources user`; or `--bare` (skips hooks, skills, commands, subagents, `.mcp.json`; the project `env` block still applies); or `--settings '{"disableAllHooks": true}'`; or add `disabledMcpjsonServers`.
