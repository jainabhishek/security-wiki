# Hooks reference — Claude Code Docs (raw capture)

> Source: https://code.claude.com/docs/en/hooks
> Publisher: Anthropic (code.claude.com) · Date: living page (read 2026-12-16; newest version named: v2.1.346)
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200). The page is about 260 KB. Read in full: the intro, "Hook lifecycle", "Configuration", "Hook input and output", the `PreToolUse`, `InstructionsLoaded`, and `ConfigChange` event sections, "Run hooks in the background", "Security considerations", and "Debug hooks". Skimmed: the other per-event schemas and the prompt and agent hook sections. Condensed paraphrase.

## What hooks are

- Hooks are user-defined shell commands, HTTP endpoints, MCP tool calls, LLM prompts, or subagents that run at set points in the Claude Code lifecycle. They run in the terminal, IDE extensions, the Desktop app, and cloud sessions.
- Event cadences: per session (`SessionStart`, `SessionEnd`), per turn (`UserPromptSubmit`, `Stop`, `StopFailure`, `Interrupt`), and per tool call (`PreToolUse`, `PostToolUse`).

## Events (table summary)

`SessionStart`, `Setup`, `UserPromptSubmit`, `UserPromptExpansion`, `PreSkillShellCommand`, `PreToolUse` (can block), `PermissionRequest`, `PermissionDenied` (fires when auto mode denies a call; `hookSpecificOutput.retry: true` lets the model retry, ignored when the classifier gave no verdict), `PostToolUse`, `PostToolUseFailure`, `PostToolBatch`, `Notification`, `MessageDisplay`, `SubagentStart`, `SubagentStop`, `TaskCreated`, `TaskCompleted`, `Stop`, `StopFailure`, `Interrupt`, `TeammateIdle`, `InstructionsLoaded` (a `CLAUDE.md` or `.claude/rules/*.md` file loads), `ConfigChange`, `CwdChanged`, `DirectoryAdded`, `FileChanged`, `WorktreeCreate`, `WorktreeRemove`, `PreCompact`, `PostCompact`, `PreModelSwitch` (can block), `PostModelSwitch`, `Elicitation`, `ElicitationResult`, `SessionEnd`.

## Worked example

- A `PreToolUse` hook with `matcher: "Bash"` and `if: "Bash(rm *)"` runs `.claude/hooks/block-rm.sh`. The script reads JSON on stdin, extracts `.tool_input.command` with `jq`, and prints `hookSpecificOutput` with `permissionDecision: "deny"` and a reason when the command contains `rm -rf`. Exit 0 with no output means "no decision": the normal permission flow applies. Silence does not approve.
- The example script denies the call if `jq` cannot read the input (fail closed).

## Configuration

- Three nesting levels: hook event, matcher group, hook handler.
- Locations: `~/.claude/settings.json` (all projects, local); `.claude/settings.json` (project, committed); `.claude/settings.local.json` (project, gitignored); managed policy settings (organization, admin-controlled); plugin `hooks/hooks.json`; skill frontmatter; subagent frontmatter. Hooks from settings, managed policy, and plugins also run inside subagents.
- Managed setting `allowManagedHooksOnly` blocks user, project, local, and plugin hooks (except plugins force-enabled in managed `enabledPlugins`). It also narrows `statusLine` and `fileSuggestion` to managed settings and disables plugins with a `command` source unless `disableCommandPluginSources` is `false` (v2.1.229 or later). Hook entries merge across levels; `disableAllHooks` cannot disable managed hooks from outside managed settings.
- HTTP hook limits: `allowedHttpHookUrls` (a URL allowlist) and `httpHookAllowedEnvVars` (env vars that may be interpolated into headers).
- Matchers: `"*"`, empty, or omitted match all. Only letters, digits, `_`, `-`, spaces, `,`, `|` means exact string or list. Anything else is a JavaScript regex, unanchored (`Edit.*` matches `NotebookEdit`; use `^Edit$`). A matcher on an event without matcher support is silently ignored.
- MCP tool names follow `mcp__<server>__<tool>`. To match all tools from a server use `mcp__memory__.*` (the `.*` is required). Plugin-bundled servers use `mcp__plugin_<plugin-name>_<server-name>__<tool>`.
- Monitor commands: a `PreToolUse` or `PermissionRequest` hook with a `Bash` matcher also runs on Monitor commands, but `allow` and `updatedInput` have no effect on them (v2.1.314 or later).
- Handler types: `command`, `http`, `mcp_tool`, `prompt`, `agent` (experimental). Matching hooks run in parallel; at most 12 prompt or agent hooks run at once.
- Common fields: `type`, `if`, `timeout`, `statusMessage`, `once`. `if` holds one permission rule such as `"Bash(git *)"` or `"Edit(*.ts)"`. Leading `VAR=value` is stripped; each subcommand is checked; `$()` and backticks are checked. When Claude Code cannot split the Bash input, it runs the hook without applying the pattern. The page says the `if` filter is best-effort, so "use the permission system rather than a hook to enforce an allow or deny".
- Command hook fields: `command`, `args` (exec form, no shell), `async`, `asyncRewake`, `shell`, `onFailure` (`"continue"` or `"block"`; v2.1.295 or later). Exec form passes each `args` element as one argument with no quoting. Shell-form plugin hooks that reference `${user_config.*}` fail; use `$CLAUDE_PLUGIN_OPTION_<KEY>`.
- HTTP hook fields: `url`, `headers` (values interpolate `$VAR` only for names in `allowedEnvVars`), `onFailure`. With the Bash sandbox on, add the host to `sandbox.network.allowedDomains`.
- MCP tool hook fields: `server`, `tool`, `input` (supports `${tool_input.file_path}`), `onFailure`. Example: `security_scan` tool on `my_server` after `Write` or `Edit`. If the MCP tool returns `isError: true`, the hook error is non-blocking unless `onFailure: "block"`. On `PreToolUse`, an unreadable answer refuses the call. `SessionStart` and `Setup` fire before MCP servers exist, so their `mcp_tool` hooks are skipped.

## Hook input and output

- Common input fields: `session_id`, `prompt_id`, `transcript_path`, `cwd`, `scratchpad_dir`, `permission_mode`, `effort`, `hook_event_name`, `agent_id`, `agent_type`. `PreToolUse` adds `tool_name`, `tool_input`, `tool_use_id`.
- A hook process inherits the parent environment, except `OTEL_*` exporter variables. `CLAUDE_CODE_SUBPROCESS_ENV_SCRUB=1` strips more. With the HIPAA configuration, Anthropic credentials are removed from the hook environment.
- Exit codes: `0` success (JSON on stdout applies). `2` blocking error on events that can block (stderr is the reason; a `PreToolUse` call stays blocked even if JSON says `"allow"`). Any other code is a non-blocking error: the action proceeds unless `onFailure: "block"`. The page says: to enforce a policy, use `exit 2`. Exit 1 does not block.
- Stdout is JSON output only if it is one JSON object. Invalid JSON is a non-blocking error.
- Timeouts: default 600 s for `command`, `http`, `mcp_tool`; 30 s for `prompt`; 60 s for `agent`; 30 s for `UserPromptSubmit`, `Interrupt`, `PreModelSwitch`, `PostModelSwitch`; 10 s for `MessageDisplay`; `SessionEnd` shares 1.5 s. A timed-out hook usually renders no decision. On `PreModelSwitch`, a timeout blocks the switch.

## PreToolUse decision control

- Output goes in `hookSpecificOutput`: `permissionDecision` (`"allow"`, `"deny"`, `"ask"`, `"defer"`), `permissionDecisionReason`, `updatedInput` (replaces the whole input object; permission rules are evaluated against the returned input), `additionalContext`.
- `"allow"` skips the prompt but not actions no mode auto-approves. Deny and ask rules are still evaluated whatever the hook returns. Precedence across hooks: `deny` > `defer` > `ask` > `allow`. `"defer"` needs `-p` mode.
- The old top-level `decision` and `reason` fields are deprecated for this event (`"approve"` and `"block"` map to `"allow"` and `"deny"`).
- In auto mode, `updatedInput` with no `permissionDecision` can be denied, because the server reviewed the input Claude wrote, not the rewritten input. The denial text includes "a hook changed this call's input after auto mode reviewed it".
- Prompts from hooks carry a source label: `[settings]`, `[plugin:<name>]`, or `[skill]`.

## ConfigChange and InstructionsLoaded

- `ConfigChange` fires when a configuration file changes mid-session. Matcher sources: `user_settings`, `project_settings`, `local_settings`, `policy_settings`, `skills`. Exit 2 or `"decision": "block"` skips the reload. `policy_settings` changes cannot be blocked, though hooks still fire for logging. The page gives an audit example.
- `InstructionsLoaded` fires when `CLAUDE.md` or `.claude/rules/*.md` loads (and, from v2.1.346, when Claude reads `AGENTS.md`). Fields: `file_path`, `memory_type` (`User`, `Project`, `Local`, `Managed`), `load_reason` (`session_start`, `nested_traversal`, `path_glob_match`, `include`, `compact`). No decision control; use it for audit logging.

## Async hooks

- `"async": true` (command hooks only) runs a hook in the background. Async hooks cannot block or control Claude, because the action already finished. They deliver `additionalContext` and `systemMessage` on the next turn. `asyncRewake` wakes Claude on exit 2.

## Security considerations

- Command hooks run shell commands with the user's full permissions. They can modify, delete, or read any file the account can. Review and test hook commands before adding them.
- Workspace trust: in an interactive session, Claude Code holds back hooks from every settings file, including the user's own, until the user accepts the workspace trust dialog. In `-p` or SDK sessions the dialog never shows, and the folder counts as trusted, so hooks committed in a repo's `.claude/settings.json` run in a folder never trusted. Before scripting `claude -p` over a repo you did not write, review its `.claude/` settings, start with `--bare`, or turn hooks off with `--settings '{"disableAllHooks": true}'`.
- Best practices: validate and sanitize input; quote shell variables (`"$VAR"`); block path traversal (`..`); use absolute paths (`${CLAUDE_PROJECT_DIR}`); skip sensitive files (`.env`, `.git/`, keys).

## Debugging

- `claude --debug-file <path>` or `claude --debug` (log at `~/.claude/debug/<session-id>.txt`). From v2.1.296, each command hook leaves a `Hooks: <event>:<match> [<command>] finished with status N (Xms)` line.
