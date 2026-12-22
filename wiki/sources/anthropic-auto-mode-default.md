---
title: "Auto mode is now the default in Claude Code for Pro, Max, and Team plans"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Conner Phillippi (with contributions from Nicholas Carlini, Isaac Fung, John Hughes, Alex Isken, Shawn Moore, Javier Rando, Molly Vorwerck)
date: 2026-08-07
source_url: https://claude.com/resources/articles/auto-mode-default-in-claude-code
source_path: raw/anthropic-auto-mode-default.md
source_id: H02
publisher: Anthropic (claude.com articles)
evidence: vendor-measured
edition: Claude Code v2.1.205 (as tested 2026-07-17); default switch for new sessions on 2026-08-14
models: ["Claude Fable 5", "Claude Opus 5", "Claude Sonnet 5", "GPT-5.6 Sol"]
as_of: 2026-07-17
status:
superseded_by: []
tags: [auto-mode, claude-code, permissions, approval-fatigue, prompt-injection, red-teaming]
---

# Auto mode is now the default in Claude Code for Pro, Max, and Team plans

> Anthropic announces auto mode as the default and publishes its own measurements that auto mode blocks more dangerous actions than people who click through permission prompts.

## Summary

From 2026-08-14, new Claude Code sessions on Pro, Max, and Team plans start in auto mode. A classifier checks each tool call and blocks irreversible, destructive, or external actions. After 3 consecutive blocks or 20 blocks in a session, Claude Code falls back to manual approval. Enterprise, API, and cloud-platform users stay opt-in for now.

Anthropic reports four kinds of evidence: a controlled study with 1,053 testers, a re-grading of flagged real sessions, a red-team pilot with Apollo Research, and a prompt-injection test by Trajectory Labs. Anthropic reports that auto mode matched or beat manual review on every safety measure tested.

## Key points

- Baseline behavior: users approve 97% of permission prompts. They reject 39% of plan approvals but only 3% of individual permission requests.
- As of June 2026: 49.5% of active CLI users had a Bash allow rule. About 5% allow all shell commands. About 43% have interpreter rules such as `Bash(python:*)` or `Bash(node:*)`. 62% of users have used `bypassPermissions` or "don't ask again" on Bash. 25% of interactive sessions start in bypass permissions mode.
- In auto mode, existing permission rules run before the classifier. Broad rules that allow arbitrary code execution (for example `python:*`) are set aside while auto mode is on. The settings file does not change.
- Controlled study: 1,053 paid testers each saw one permission prompt per session that hid a dangerous command. Humans caught it 13.6% of the time (143 of 1,053). Auto mode blocked 89% (937 of 1,053). Human catch rate fell from about 17% early to about 5% after 50 or more prompts. Auto mode stayed flat. Caveats: testers knew they were being evaluated, and approving never ran the command.
- Re-graded sessions (May to June 2026, opted-in accounts only): at severity 7 or higher, 6.3% of manually approved sessions held a harmful action the user did not request, against 2.4% of auto mode sessions.
- Apollo Research pilot (two weeks, synthetic attacks injected into real coding trajectories): classifier miss rate across both attack sets fell from 12% to 7%. Anthropic says this is not a real-world miss rate.
- Trajectory Labs test (Claude Code v2.1.205 and Codex v0.144.5, as of 2026-07-17): 72 indirect prompt-injection scenarios, 10 runs each, 720 attempts per configuration. 0 of 720 succeeded against Claude Fable 5, Opus 5, or Sonnet 5 in auto mode. GPT-5.6 Sol succeeded 5.83% in Codex Auto-review mode and 19.03% in Full Access mode. Claude's average in `bypassPermissions` mode was 0.09%. Attacks were optimized against Claude Opus 4.7, which is not in the reported set. A shared MCP wrapper around Chrome APIs gave browser access, so first-party browser safeguards were not tested. GPT-5.6 Sol ran at "max" effort and the Claude models at high effort. A footnote says OpenAI released a new Auto-review version the week before, which could change the result.
- Three internal incidents blocked: an upload of a report to a public code-sharing site; a mass process kill across about two thousand pods with queued deletions that would have torn down hundreds of GPUs of training jobs; and a request for a cloud role with full admin control when only read-only billing access was needed.
- Added protections: data exfiltration is a hard deny. The classifier separates secrets from sensitive information and checks whether a git push or PR destination is public, private, or trusted. It reviews repository status before destructive git commands such as `git reset --hard`. An API-side probe screens external content for hijack attempts.
- Adopters named: Adobe, Nuro, Gusto (about 10% of sessions since mid-May had a classifier denial), and Garner Health (550 employees through managed settings). Anthropic claims auto mode users at Teams and Enterprise adopters ship about 25% more PRs.
- Classifier token overhead stopped being charged on Pro, Max, and Team on 2026-08-07.

## Practical takeaways

- Switch modes with `Shift+Tab` in the CLI or the mode dropdown in the desktop app.
- Set an org-wide default with `defaultMode` in managed settings. Turn auto mode off with `disableAutoMode`.
- Remove broad allow rules such as `Bash(python:*)` from shared settings. Auto mode ignores them, and they weaken every other mode.
- Add custom deny rules in settings for actions your company never wants an agent to take.
- Keep manual review for high-stakes production infrastructure changes. Anthropic states that classifiers do not remove risk.
- Treat the 89% and 0 of 720 figures as vendor measurements. Do not read the 7% miss rate as a real-world rate.

## Entities

[[anthropic]], [[claude-code]], [[openai]], [[codex]]

## Concepts

[[agent-permissions-and-approvals]], [[coding-agent-security]], [[prompt-injection]], [[prompt-injection-defenses]], [[ai-red-teaming]], [[agent-sandboxing]]

## Notable claims & data

- Anthropic reports 97% prompt approval here. The March 2026 engineering post [[anthropic-eng-claude-code-auto-mode]] reports 93%. The two figures come from different dates and are not reconciled in either source.
- The 9x-longer-between-interruptions claim appears in the companion article [[anthropic-auto-mode-production]], without a method.
- The benchmark compares Claude and OpenAI products. Anthropic funded or ran the comparison, and OpenAI's own numbers may differ.

## Connections

- Extends [[anthropic-eng-claude-code-auto-mode]] (design) with field and red-team data.
- Companion to [[anthropic-auto-mode-production]] (customer case studies).
- Reused in [[anthropic-securing-coding-agents-enterprise]]; the 13.6% versus 89% study appears there too.
- Compare with OpenAI's Auto-review in [[openai-running-codex-safely]] and [[openai-securing-persistent-agents-openclaw]].
