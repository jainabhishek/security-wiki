---
title: "defending-code-reference-harness (Anthropic)"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Anthropic
date: 2026-08-06
source_url: https://github.com/anthropics/defending-code-reference-harness
source_path: raw/anthropic-defending-code-reference-harness.md
source_id: S246
publisher: Anthropic (github.com/anthropics)
evidence: docs
models: ["Claude Mythos Preview"]
as_of: 2026-12-16
tags: [ai-vulnerability-discovery, agent-sandboxing, gvisor, triage, patching, anthropic, reference-implementation]
---

# defending-code-reference-harness (Anthropic)

> Anthropic's open-source reference for an autonomous find-verify-patch pipeline built on Claude Code skills, with sandboxing rules and field-tested best practices.

## Summary

The repository holds Claude Code skills (`/threat-model`, `/vuln-scan`, `/triage`, `/patch`, `/customize`) and an autonomous pipeline for C/C++ memory bugs with seven stages: build, recon, find, verify, dedupe, report, patch. The README sets a five-step ramp: threat model and static scan on day 1, the pipeline on day 2, customization on days 3 to 5, autonomous waves in week 2. The docs say the agents run target code, so they must run in a gVisor container with egress limited to the model API. The best-practices page puts most effort into the verifier. Anthropic says the repository is unmaintained, and points to its hosted product Claude Security.

## Key points

- Pipeline: a find agent must crash the ASAN binary 3 out of 3 times. A separate grader reproduces it in a fresh container. Only the proof of concept crosses between them.
- Patch check: build, original PoC no longer crashes, tests pass, and a fresh find agent cannot get around the fix.
- Sandbox: gVisor (`runsc`), a Docker network `vp-internal` with no internet route, and an allowlist proxy (default `api.anthropic.com:443`). Set `VP_EGRESS_ALLOW` to change it.
- Rules: no plain Docker with `runc`, no `--privileged`, no host networking, no credential paths mounted, no MCP servers that write to the outside world.
- Anthropic's principle: "constraints must be enforced in code, not in prompts."
- Severity from preconditions. Do not let the model compute CVSS scores; use a calculator.
- Find, fix, then find again beats more parallel agents.
- Turn each PoC into a regression test. Have the model write Semgrep or CodeQL rules for repeatable patterns.
- Treat model output as a lead. A human reproduces it before it goes to a maintainer. Report privately and say that AI was involved.
- Anthropic says autonomous triage and patching are open problems and that partners name them as bottlenecks.
- Prompt injection: the patch agent reads target-derived text. Anthropic calls its tagging defense "a mitigation, not a guarantee" and says to review every diff.

## Practical takeaways

- Start small. Write a threat model on day 1 and run a static scan scoped by it.
- Run any agent that executes untrusted code inside gVisor, Kata Containers, or a Firecracker microVM. Do not use plain Docker.
- Split each run into a setup phase with network access and an attack phase with egress limited to the model API.
- Never mount `~/.aws`, `.env`, or similar paths into an agent environment. Scope cloud credentials to one action (for Bedrock, `bedrock:InvokeModel*`).
- Build the verifier first: a cheap programmatic gate, then a grader in a clean sandbox. Grade against a snapshot taken before the find agent ran.
- Rate severity by counting preconditions. Keep a human on findings rated high or above.
- Keep every fix paired with a regression test that fails before the fix and runs in CI.
- Before you report a bug to an open-source project, reproduce it on a named release, check that cited files and lines exist, send it privately, and say AI was involved.
- Budget engineering time for triage and patching. Anthropic says they remain manual in most teams.

## Entities

[[anthropic]], [[claude-code]], [[github]], [[openssf]]

## Concepts

[[ai-vulnerability-discovery]], [[ai-patching]], [[agent-sandboxing]], [[coding-agent-security]], [[prompt-injection]], [[threat-modeling]], [[static-analysis]], [[coordinated-vulnerability-disclosure]], [[vulnerability-management]], [[mcp-security]]

## Notable claims & data

- Anthropic reports "a near-100% true-positive rate (the team's own measure)" when a partner team added live traffic logs to source review. No method is shown (`vendor-claim`).
- Anthropic reports one team's first scan touched about 3% of API endpoints.
- The README says the repository "is not maintained and is not accepting contributions". Treat it as a design reference, not as a supported tool.
- The Vertex path is described as "currently untested", and Azure as not wired.
- The page names "Claude Mythos Preview" as the source of the field learnings. It prints no API model ID except an example Bedrock ID in a doc (`us.anthropic.claude-opus-4-6-v1`) that shows ID format only.
- The docs describe behavior of the harness, so the evidence label is `docs`. The best-practices claims are Anthropic's field experience.

## Connections

- Companion blog post in the manifest: [[anthropic-llms-secure-source-code]].
- Same sandboxing ideas as [[anthropic-contain-claude-across-products]] and [[anthropic-bash-sandboxing-overview]].
- Consistent with [[anthropic-finding-logic-bugs-without-general-purpose-bug]], where simple agentic review beats complex tool setups.
- Verifier-first design matches [[google-agentic-hacks-real-proofs-inside-google-s]].
- Reports in this style flow to services like [[anthropic-oss-scanner]].
