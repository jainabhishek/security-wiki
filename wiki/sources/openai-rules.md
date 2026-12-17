---
title: Rules (Codex docs)
type: source
created: 2026-12-16
updated: 2026-12-16
author: OpenAI
date: undated
source_url: https://developers.openai.com/codex/rules
source_path: raw/openai-rules.md
source_id: S145
publisher: OpenAI Developers
evidence: docs
edition: live docs, captured 2026-12-16 (page marks Rules as experimental)
tags: [codex, rules, execpolicy, command-allowlist, approvals, sandbox]
---

# Rules (Codex docs)

> The Codex page on `.rules` files, which decide per command whether Codex may run it outside the sandbox, must ask first, or is blocked.

## Summary

A Codex `.rules` file holds `prefix_rule()` entries. Each rule matches a command by its leading arguments and sets a decision: `allow`, `prompt`, or `forbidden`. When several rules match, the strictest decision wins. Codex splits simple shell chains (`&&`, `||`, `;`, `|`) and checks each part, so allowing `git add` does not allow `git add . && rm -rf /`. For scripts with redirection, substitution, variables, or wildcards, Codex checks the whole script as one command. You can test rules with `codex execpolicy check`. The page says rules are experimental and may change.

## Key points

- Rule file location: `rules/` next to an active config layer, for example `~/.codex/rules/default.rules`. Restart Codex after a change.
- Project rules (`<repo>/.codex/rules/`) load only when the project `.codex/` layer is trusted.
- Fields: `pattern` (required), `decision` (default `allow`), `justification`, `match`, `not_match`. The `match` and `not_match` examples run as checks when the file loads.
- Order of strictness: `forbidden` > `prompt` > `allow`.
- Admins can enforce restrictive rules through `requirements.toml`.
- Smart approvals (on by default) can propose a `prefix_rule`. The page says to review the prefix before you accept it.
- Adding a command to the allow list in the terminal UI writes to `~/.codex/rules/default.rules`.
- The format is Starlark, which is built to run without side effects.

## Practical takeaways

- Write `forbidden` rules for commands you never want an agent to run (for example `["git", "push", "--force"]`, `["rm", "-rf"]`), with a `justification` that names the safe alternative.
- Use `prompt` for commands that reach outside the repository (`gh`, `kubectl`, `aws`), and keep `allow` for read-only commands.
- Add `match` and `not_match` examples to every rule, then run `codex execpolicy check --pretty --rules <file> -- <command>` in CI or a pre-commit hook.
- Do not accept a suggested `prefix_rule` without reading the exact prefix. A short prefix such as `["git"]` allows far more than you intend.
- Push shared rules through `requirements.toml` so developers cannot loosen them.
- Review `.codex/rules/` files in pull requests. They load only in trusted projects, so keep untrusted repositories untrusted.
- Prefer simple commands in automation. Codex checks shell scripts with redirection, substitution, or wildcards only as one whole invocation, so an allow rule for such a script is broad.

## Entities

[[codex]] · [[openai]]

## Concepts

[[agent-permissions-and-approvals]] · [[agent-sandboxing]] · [[agent-configuration-attacks]] · [[coding-agent-security]]

## Notable claims & data

- The page says Codex splits `bash -lc "git add . && rm -rf /"` into two commands and checks both, using tree-sitter.
- The listed URL now redirects to `learn.chatgpt.com/docs/agent-configuration/rules`.
- The page calls Rules experimental.

## Connections

- Companion to the sandbox view in [[openai-codex-cloud-internet-access]] and the Codex tool pages [[openai-model-context-protocol]] and [[openai-github-openai-codex]].
- Same command-gating idea as Agent User Control in [[google-saif-components-generative-ai-systems]].
