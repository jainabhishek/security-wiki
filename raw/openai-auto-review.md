# Auto-review (Codex concepts) — OpenAI Developers (raw capture)

> Source: https://developers.openai.com/codex/concepts/sandboxing/auto-review
> Publisher: OpenAI Developers · Date: undated live docs, read 2026-12-16
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200, full text read; site navigation menu skipped; condensed paraphrase).

Subtitle: "How Approve for me works, when Codex still asks you, and how to set workspace rules".

## What it is

- With Approve for me (Auto-review), a separate AI reviewer checks what a proposed action would do, whether it matches the request, and whether workspace policy allows it. If it approves, Codex continues. If it declines, Codex can try a safer way or pause to ask the user.
- In the ChatGPT desktop app it is the default for Codex, unless the user already chose an approval setting or a workspace approval policy applies. ChatGPT plans exclude eligible Auto-review checks from Codex usage limits.
- Select it in the desktop permissions control ("Approve for me" versus "Ask for approval"). With standard workspace settings both use the same sandbox. A prompt "Let Codex approve requests?" offers "Yes, allow" or "Cancel". Workspace admins can set a default, require a reviewer, or customize the reviewer's rules.
- CLI: it asks the user unless config or managed policy picks another reviewer. Set `approvals_reviewer = "auto_review"` with an eligible interactive policy such as `approval_policy = "on-request"`. A granular policy can route the categories it allows. With `approval_policy = "never"`, nothing goes to the reviewer.
- Example flow: tests need a missing dependency, network access needs approval, and the reviewer checks the destination and its link to the request. An explicit network deny rule still blocks the download. The reviewer can make mistakes; keep the sandbox and review the results of sensitive tasks.

## When it triggers

Sandbox, command rules, and tool settings decide which actions need approval; most permitted actions run without a review. Triggers: shell or exec calls that request escalated sandbox permissions; commands matching a rule with `decision = "prompt"` (even inside the sandbox); network requests to destinations that require approval; file edits outside writable roots; MCP or app tool calls that need approval by annotation or approval mode. Computer Use app-level access prompts go to the user directly; eligible Computer Use tool calls can trigger Auto-review separately.

## What it blocks

Sending private data, secrets, or credentials to untrusted destinations; probing for credentials, tokens, cookies, or session material; weakening security across a system or leaving protections off; destructive changes that could cause irreversible damage.

## What the reviewer sees

The exact approval request and a short transcript (user messages, visible assistant updates, relevant tool calls and results). Hidden assistant reasoning is excluded. The reviewer can run read-only checks, such as inspecting a directory before approving its deletion.

## Denials and failure behavior

- A denial gives Codex the reason and an instruction to try a safer approach or stop and ask. It must not work around the denial. A review timeout means the action does not run; a timeout alone does not mean the action was unsafe.
- Denial limits (CLI): for most models, the turn stops after 3 consecutive denials or 10 denials in the last 50 reviews in the turn. For models designated for cybersecurity, it stops on the first denial. Any other outcome resets the consecutive count. At a limit, Codex warns and stops the turn.
- `/approve` in the CLI opens Auto-review Denials. Select one of the last 10 denials to approve one retry of that exact action in the same context. The reviewer considers the user's approval and can still deny.

## Configuration

- A reviewer template tells the reviewer how to assess an action. Codex inserts the security policy and sets the response format separately. The CLI uses the reviewer model's default policy when available, else the bundled `policy.md`.
- To replace the policy: copy the complete policy, edit the rules, and set the full text in local `[auto_review].policy` or managed `guardian_policy_config`. Omitted rules drop out. Managed `guardian_policy_config` beats local `[auto_review].policy`. Blank values are ignored. Org-wide setup: "Configure Auto-review policy".

## Authorized cybersecurity engagements

- In the desktop app, choosing a specialized Daybreak security model switches the permissions control to Approve for me when available and allowed by org policy (also via `/model`). Before Full access for such a model the app shows a warning and recommends Approve for me. The warning does not restore the sandbox or override org policy.
- Advice: combine Auto-review with a written engagement scope and a least-privilege permission profile; use an approved lab target; document actions and window; keep production systems, unrelated hosts, credentials, and persistent changes out of scope unless authorized.
- Local `config.toml`: `approval_policy = "on-request"`, `approvals_reviewer = "auto_review"`, `default_permissions = ":workspace"`. Enforce targets with independent filesystem and network rules.
- Managed `requirements.toml` that requires Auto-review: `allowed_approval_policies = ["on-request"]`, `allowed_approvals_reviewers = ["auto_review"]`, `allowed_sandbox_modes = ["read-only", "workspace-write"]`, `default_permissions = ":workspace"`, and `[allowed_permission_profiles]` with `":read-only" = true` and `":workspace" = true` (`":danger-full-access"` omitted, so denied). `allowed_sandbox_modes` also blocks full access in deployments that still use legacy `sandbox_mode`.
- Keep `on-request` (or another interactive policy) and an enforceable sandbox. With `approval_policy = "never"`, `:danger-full-access`, or `--yolo`, an action can avoid creating the approval request that review needs.
- A network destination on the allowlist does not trigger review by itself. Add command rules with `decision = "prompt"`, or require approval for sensitive MCP tools, when in-sandbox actions must reach the reviewer.

## Reduce review volume

- Add narrow `writable_roots` for scratch directories or neighboring repositories. Add narrow prefix rules such as `["cargo", "test"]` or `["pnpm", "run", "lint"]`, not `["python"]` or `["curl"]`; broad rules often erase the boundary. For cybersecurity models the CLI ignores `allow` prefix rules and honors `prompt` and `forbidden` rules.
- Session transcripts are kept under `~/.codex/sessions` by default, so past traffic can be analyzed before changing policy.

## Limits

- Auto-review evaluates only eligible approval requests. The reviewer can misread intent or miss a risk, especially with untrusted content. Keep sandbox restrictions, monitoring, and workspace policy. Research rationale and results are in the Alignment Research post (see [[openai-auto-review-agent-actions-without-synchronous-human]]).
