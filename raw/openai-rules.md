# Rules (Codex docs) — OpenAI (raw capture)

> Source: https://developers.openai.com/codex/rules (redirected to https://learn.chatgpt.com/docs/agent-configuration/rules)
> Publisher: OpenAI Developers (ChatGPT Learn docs) · Date: undated (live docs)
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200, full page text read; navigation menus skipped) (condensed).

## Status

- Rules control which commands Codex can run outside the sandbox. The page says rules are experimental and may change.

## Create a rules file

- Local computer access with Work Cloud: managed command rules use the `rules` TOML field in Agent Security. They apply to local executors. Work cloud containers use existing Work Cloud policies. Local `.rules` files apply to Codex, not to Work Cloud local access.
- Steps: (1) create a `.rules` file in a `rules/` folder next to an active config layer, for example `~/.codex/rules/default.rules`; (2) add a rule; (3) restart Codex.
- Example rule: `prefix_rule(pattern = ["gh", "pr", "view"], decision = "prompt", justification = "...", match = [...], not_match = [...])`. The example prompts before `gh pr view` runs outside the sandbox. `not_match` shows that `gh pr --repo openai/codex view 7888` does not match, because the pattern must be an exact prefix.
- Loading: Codex scans `rules/` under every active config layer at startup, including Team Config locations and the user layer `~/.codex/rules/`. Project rules under `<repo>/.codex/rules/` load only when the project `.codex/` layer is trusted.
- When you add a command to the allow list in the terminal UI, Codex writes to `~/.codex/rules/default.rules`.
- With Smart approvals on (the default), Codex may propose a `prefix_rule` during an escalation request. Review the prefix before you accept it.
- Admins can enforce restrictive `prefix_rule` entries from `requirements.toml`.

## `prefix_rule()` fields

- `pattern` (required): non-empty list. Each element is a literal string, or a union of literals such as `["view", "list"]` for alternatives at that position.
- `decision` (default `"allow"`): `allow` runs the command outside the sandbox without a prompt; `prompt` asks before each match; `forbidden` blocks without a prompt. When several rules match, the most restrictive wins: `forbidden` > `prompt` > `allow`.
- `justification` (optional): reason, may show in approval or rejection messages. For `forbidden`, include an alternative (example: use `rg` instead of `grep`).
- `match` and `not_match` (default `[]`): examples that Codex checks when it loads the file. They work as inline unit tests.
- Codex compares the command's argument list (like `execvp(3)` input) to `pattern`.

## Shell wrappers and compound commands

- Codex treats `bash -lc`, `bash -c`, and the `zsh` and `sh` equivalents specially, because one string can hide several commands (example: `git add . && rm -rf /`).
- Split case: if the script is a linear chain of plain words (no variable expansion, `VAR=...`, `$FOO`, or `*`) joined by `&&`, `||`, `;`, or `|`, Codex parses it with tree-sitter into separate commands and checks each against the rules. The most restrictive result wins. Allowing `["git", "add"]` does not allow `git add . && rm -rf /`.
- No-split case: redirection (`>`, `>>`, `<`), substitutions (`$(...)`), environment assignments, wildcards (`*`, `?`), or control flow (`if`, `for`). Then the whole invocation is `["bash", "-lc", "<full script>"]` and the rules apply to that single invocation. The page calls this conservative.

## Test a rule file

- Command: `codex execpolicy check --pretty --rules ~/.codex/rules/default.rules -- gh pr view 7888 --json title,body,comments`. It prints JSON with the strictest decision and matching rules (with `justification`). Use several `--rules` flags to combine files.

## Rules language

- The `.rules` format is Starlark: Python-like syntax, designed to run without side effects such as filesystem access.
