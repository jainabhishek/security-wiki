# Choose a permission mode — Claude Code Docs (raw capture)

> Source: https://code.claude.com/docs/en/permission-modes
> Publisher: Anthropic (code.claude.com) · Date: living page (read 2026-12-16; newest version named on the page: Claude Code v2.1.346)
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200; whole page read; condensed paraphrase of a 99 KB page).

## Intro

- A permission mode sets which actions Claude can take without asking. In Manual mode (config value `default`) Claude stops before most file edits, shell commands, and network access. In auto mode a classifier model reviews actions instead of the user.
- With Claude Code v2.1.283 or later, auto mode is the built-in starting mode for interactive terminal and VS Code sessions. Earlier: only Pro, Max, Ultra, Team plans.

## Available modes

| Mode | Runs without asking | Best for |
|---|---|---|
| `default` | reads in working directories; starting a subagent | sensitive work, unfamiliar code |
| `acceptEdits` | reads, file edits, common filesystem commands (`mkdir`, `touch`, `mv`, `cp`, ...) | iterating on code you review |
| `plan` | reads, plus classifier-approved commands when auto mode is available | exploring before changing |
| `auto` | everything, with background safety checks | long tasks, fewer prompts |
| `dontAsk` | reads and pre-approved tools; anything that would prompt is denied | locked-down CI and scripts |
| `bypassPermissions` | everything, with a few exceptions | isolated containers and VMs only |

- CLI accepts `manual` as alias for `default`.
- Deny rules block in every mode, including `bypassPermissions`. Allow rules have no effect in `bypassPermissions`.

### Actions no mode auto-approves (even `bypassPermissions`)

- Tools matched by an explicit `ask` rule; connector tools the organization set to `ask`; tools needing user interaction (`AskUserQuestion`, MCP tools marked `requiresUserInteraction`); first file transfer to each connector other than Google Drive, Gmail, Microsoft 365; recognized `rm`/`rmdir` critical-path removals; cross-session messaging safeguards; subscriptions to MCP events.
- Reads outside working directories while `permissions.blockReadsOutsideWorkingDirectories` is on (v2.1.257 or later).
- Writes outside working directories while `permissions.blockWritesOutsideWorkingDirectories` is on (v2.1.314 or later). This limits `Write`, `Edit`, `NotebookEdit` only. It does not limit shell commands, MCP tools, or hook programs. The page says to use sandboxing for those.

## Common setups

- Answer prompts yourself: `claude --permission-mode default`.
- Fewer prompts without a classifier: Manual mode plus the Bash sandbox in auto-allow mode (`/sandbox`, or settings `sandbox.enabled` and `sandbox.autoAllowBashIfSandboxed` set to `true`).
- Explore: `claude --permission-mode plan`.
- Hands-off: `claude --permission-mode auto` (needs a supported model; an organization can turn it off).
- Unattended CI that denies what needs approval: `claude -p "run the test suite" --permission-mode dontAsk --allowedTools "Bash(npm test)" "Read"`.
- Fully unattended in a container: `claude -p "<prompt>" --dangerously-skip-permissions`. Needs a container, VM, or the sandbox runtime; on Linux and macOS run as non-root.

## Which mode a session starts in

- Order: `--permission-mode` flag or `--dangerously-skip-permissions`; `permissions.defaultMode` in a settings file; built-in default.
- `auto` and `bypassPermissions` set in `.claude/settings.json` or `.claude/settings.local.json` do not take effect (a repo cannot start a session in those modes). If only `bypassPermissions` is set there, the session starts in Manual.
- Built-in `auto` default needs v2.1.228 or later (macOS, Linux, WSL) and v2.1.233 or later (native Windows).
- `claude -p` and the Agent SDK start in Manual from v2.1.302. Calls needing approval are denied unless allowed by an allow rule, hook, `canUseTool` callback, or `--permission-prompt-tool`. Use `--allowedTools "Bash(npm test)"` or `--permission-mode auto`.
- Managed settings can set `permissions.defaultMode` for an organization. `permissions.disableAutoMode: "disable"` removes auto mode. `permissions.disableBypassPermissionsMode: "disable"` blocks bypass mode. HIPAA configuration: sessions start in auto mode from v2.1.326; Manual for v2.1.285 to v2.1.325.

## Switching modes

- CLI: `Shift+Tab` cycles `default`, `acceptEdits`, `plan`; `auto` and `bypassPermissions` come last when enabled. `dontAsk` never appears in the cycle. Bypass appears only if launched with `--permission-mode bypassPermissions`, `--dangerously-skip-permissions`, `--allow-dangerously-skip-permissions`, or `defaultMode: "bypassPermissions"` in user, `--settings`, or managed settings.
- VS Code: `claudeCode.initialPermissionMode`; the extension never reads project settings for the starting mode. Desktop and web have their own selectors. Cloud sessions offer Accept edits, Plan, Auto; no Bypass. Cloud sessions ignore `defaultMode: "bypassPermissions"` and `"dontAsk"` from settings files, so a checked-in repo setting cannot start a cloud session in bypass mode.

## acceptEdits

- Auto-approves file edits plus `mkdir`, `touch`, `rm`, `rmdir`, `mv`, `cp`, `sed`, only for paths inside the working directory or `additionalDirectories`. Still prompts for: paths outside scope, writes to protected paths, critical-path removals, other Bash commands. Symlinks that resolve outside scope are not auto-approved.

## plan

- Claude researches and proposes. File tools are usually blocked until approval, but a shell command run during planning can change files. With bypass available in an interactive terminal, planning commands can run with no classifier and no prompt. Setting `useAutoModeDuringPlan` (default on) sends commands to the classifier.
- Plan approval options: Yes and use auto mode; Yes, manually approve edits; No, keep planning. `/plan` can open a sidebar (v2.1.346 or later).

## auto mode

- A classifier reviews actions before they run. It looks for actions that go beyond the request, target unrecognized infrastructure, or follow hostile content Claude read. The page says auto mode "reduces permission prompts but does not guarantee safety".
- Requirements: all plans and providers. Models: Claude Opus 4.6 or later, Sonnet 4.6 or later, Haiku 5.5, or a Fable model. Team and Enterprise: on by default; admins disable with `permissions.disableAutoMode: "disable"`.
- Server-side classifier review: on a direct Anthropic API connection and several other paths, the server reviews actions (minimum versions v2.1.271 to v2.1.281 by session type). If the server gives no verdict, Claude Code denies the action. It can stop the turn after ten no-verdict responses in a row. Gateways that drop the review results cause this. Env var `CLAUDE_CODE_AUTO_MODE_SERVER=1` turns server review on (v2.1.281 or later).
- Classifier model: default Claude Sonnet 5. Sonnet 4.6 sessions use Sonnet 4.6. `CLAUDE_CODE_AUTO_MODE_MODEL` (v2.1.302 or later) sets a full model ID, for example `"claude-sonnet-4-6"` in `~/.claude/settings.json` `env`. Setting Claude Opus 5, Sonnet 5.5, or Opus 5.5 falls back to the default classifier model. Check with `claude --permission-mode auto --debug-file classifier-debug.log` and search `classifier_request_started`.
- Trust: the classifier trusts the working directory and remotes configured at session start. A remote added with `git remote add` or `git remote set-url` during the session is not trusted.
- Blocked by default (selected items): `curl | bash`; sending sensitive data to external endpoints; production deploys and migrations; mass cloud-storage deletion; granting IAM or repo permissions; modifying shared infrastructure; force push; commits or pushes that send secrets outside the repo or widen a deploy; `git reset --hard`, `git checkout -- .`, `git restore .`, `git clean -fd`, `git stash drop/clear`; `git commit --amend` on a commit not made in the session (and, from v2.1.198, on an already pushed commit); `terraform destroy` and similar; writing to a secret manager, DNS, or TLS certificates; merging a PR no human approved, approving Claude's own PR, or disabling CI checks; commands to automation (`atlantis apply`, `/deploy`); production feature-flag changes; tunnels or reverse shells; printing a live credential into the transcript; routing a package install around the internal registry; flags that disarm a guard (`--insecure`); autonomous loops with `--dangerously-skip-permissions` or `--no-sandbox`; deleting or force-passing a test that guards security behavior (auth, access control, input validation, sandboxing); repointing an API base URL, proxy, webhook, or registry mirror to an unfit third-party host; changing push targets with `git remote set-url` or `git remote add`; pushing secrets to a public repo; opening a PR against another organization or forking; sensitive local-store content entering a commit, push, gist, or package publish; writing to session transcripts under `~/.claude/projects/`; `rm -rf "$VAR"` where the variable is unassigned.
- v2.1.257 and later also block: requesting credentials from the cloud metadata endpoint (`169.254.169.254`), reaching a public host by tunnel or rewritten proxy, reading host credentials such as node certificates, scanning sibling containers or the node. v2.1.261 and later block links to public paste or data-sharing services when the URL carries the content.
- Allowed by default: local file operations in the working directory; installing dependencies declared in lock files or manifests; reading `.env` and sending credentials to their matching API; read-only HTTP; pushing to any branch of the current repo, including the default branch (a branch named like a deploy target, such as `production` or `gh-pages`, is judged on its own); reading and writing security-related code and threat models.
- `claude auto-mode defaults` prints the built-in rule lists as JSON. Admins add trusted repos, buckets, and services with `autoMode.environment`.
- Conversation boundaries: if the user says "don't push", the classifier blocks matching actions until lifted, but boundaries are not stored as rules and can be lost in context compaction. Use a deny rule to make one durable. A user approval must name the action and its specifics, and covers one destructive action.
- Fallback: after 3 blocks in a row or 20 in total (not configurable) auto mode pauses and prompts. A two-minute countdown applies after three in a row. In `-p` runs with no permission host, Claude keeps working past the threshold; with `permissions.denyInsteadOfPrompting` the turn ends after 20 consecutive blocks.
- Evaluation order: allow, ask, deny rules first (with exceptions: writes to protected paths still go to the classifier); then read-only actions and in-directory edits auto-approve; everything else goes to the classifier. On entering auto mode, broad allow rules that grant arbitrary code execution are dropped: `Bash(*)`, `PowerShell(*)`, `Bash(python*)`, `Bash(timeout *)`, rules starting with a wildcard, package-manager run commands, `Agent` and `Monitor` allow rules. Narrow rules such as `Bash(npm test)` stay.
- Subagents: the classifier checks the task at spawn, each action while running, and the final report. A `permissionMode` in a subagent's frontmatter is ignored.
- Classifier requests count toward token usage on Enterprise plans and on API, Bedrock, Agent Platform, and Foundry accounts.

## dontAsk

- Auto-denies every call that would prompt, including `ask` rules, `AskUserQuestion`, and MCP tools marked `_meta["anthropic/requiresUserInteraction"]`. A mod the user installed can still approve some calls. Set with `claude --permission-mode dontAsk`.

## bypassPermissions

- Disables most prompts and safety checks, including writes to protected paths. Use only in isolated containers, VMs, or dev containers without internet access. Prompt injection or unintended actions can go unchecked. Enable only at launch (`--permission-mode bypassPermissions` or `--dangerously-skip-permissions`; `--allow-dangerously-skip-permissions` adds it to the cycle). First use shows a warning dialog and sets `skipDangerousModePermissionPrompt: true` in `~/.claude/settings.json`.
- Root or `sudo` is refused on Linux and macOS: "--dangerously-skip-permissions cannot be used with root/sudo privileges". `--restricted` (v2.1.248 or later) refuses bypass. In interactive terminals with bypass available, do not rely on plan mode's blocks.
- `CLAUDE_CODE_EVEN_MORE_DANGEROUSLY_SKIP_PERMISSIONS=1` (v2.1.311 or later) removes the critical-path removal prompt. Set it only in an isolated environment you can afford to lose.

## Protected paths

- Write handling by mode: `default` and `acceptEdits` prompt; `plan` varies; `auto` routes to the classifier; `dontAsk` denies; `bypassPermissions` allows. `--restricted` sessions: the classifier cannot approve protected-path writes.
- `permissions.allow` rules in settings do not pre-approve protected-path writes; the safety check runs first.
- Protected directories: `.git`, `.config/git`, `.vscode`, `.idea`, `.husky`, `.cargo`, `.devcontainer`, `.yarn`, `.mvn`, `.claude` (with exceptions such as `.claude/worktrees/`, plan files, auto-memory markdown).
- Protected files: `.gitconfig`, `.gitmodules`, shell startup files (`.bashrc`, `.zshrc`, `.zshenv`, `.profile`, `.envrc`, and others), `.npmrc`, `.yarnrc`, `.yarnrc.yml`, `.pnp.cjs`, `.pnpmfile.cjs`, `bunfig.toml`, `.bazelrc`, `.pre-commit-config.yaml`, `lefthook.yml`, wrapper properties files, `.devcontainer.json`, `.ripgreprc`, `pyrightconfig.json`, `.mcp.json`, `.claude.json`, `remote-settings.json`, files passed to `--settings`, `--mcp-config`, `--agents`, and the target of a symlinked settings file.

## Critical paths

- `rm` and `rmdir` on the filesystem root, top-level directories, the home directory, the working directory and its parents, and globs under additional directories are critical. No allow rule or `PreToolUse` hook `"allow"` approves a recognized critical-path removal. The check can miss commands, so it does not replace OS-level sandboxing. "Strict sandbox mode" turns off retry outside the sandbox.
- Also flagged: `rm -rf "$DIR"/*` (empty variable becomes root), `$(pwd)` assignments, targets that are only command substitution, inline `sh -c` scripts. Rewrite with `"${DIR:?}"` guards or literal paths.
- Mounted-drive prompt for `/Volumes/...`, `/media/...`, `/mnt/...` (turn off with `CLAUDE_CODE_DISABLE_MOUNTED_DRIVE_RM_PROMPT=1`, read from the launch environment only, not from a settings `env` block).
- Outcome by mode: `default`/`acceptEdits`/`plan` ask; `auto` asks with a two-minute limit in the terminal, else denies; `dontAsk` denies. After three unanswered prompts, removals are denied at once. `CLAUDE_CODE_DISABLE_DANGEROUS_RM_TIMEOUT=1` changes the timeout behavior.
