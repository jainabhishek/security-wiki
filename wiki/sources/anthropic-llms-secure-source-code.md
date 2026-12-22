---
title: "Using LLMs to secure source code"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Eugene Yan and Henna Dattani (with contributions from Michael Molash, Abel Ribbink, Justin Young, Ben Morris, David Dworken, Hasnain Lakhani)
date: 2026-05-27
source_url: https://claude.com/resources/articles/using-llms-to-secure-source-code
source_path: raw/anthropic-llms-secure-source-code.md
source_id: H07
publisher: Anthropic (claude.com articles)
evidence: vendor-claim
edition: Guide written for "Claude Opus"; reference harness `defending-code-reference-harness`
models: []
as_of:
status:
superseded_by: []
tags: [vulnerability-discovery, triage, patching, threat-model, sandbox, defender-loop]
---

# Using LLMs to secure source code

> A practitioner guide to a six-step find-and-fix loop for AI-assisted vulnerability work, built from what Anthropic's partner teams report.

## Summary

The main message: finding bugs is now easy to run in parallel. The bottleneck moved to verification, triage, and patching. As of 2026-05-22, Anthropic's open-source scanning had disclosed 1,596 vulnerabilities, and to its knowledge 97 were patched.

The guide gives a six-step loop. Steps 1 and 2 are one-time setup per codebase. Steps 3 to 6 repeat. A companion repository, `defending-code-reference-harness`, holds a skill for each step and a demo harness for autonomous scanning. Customer experiences are quoted without raw data, so the figures are vendor claims.

## Key points

1. **Threat model.** Most false positives come from the model misreading trust boundaries. One team saw findings exploitable about 90% of the time on systems with documented threat models. One large project had a 40% false-positive rate even with reproducible proof-of-concept exploits (PoCs), because owners dismissed bugs outside their threat model. Build the model in two steps: bootstrap from code, docs, and vulnerability history, then interview a person who knows the system using Shostack's four questions. Keep `THREAT_MODEL.md` in the repo. Skill: `threat-model`.
2. **Sandbox.** Run discovery agents in containers. Run the target and PoCs in a microVM (for example Firecracker) or full VM with egress locked down. Never expose `~/.aws`, `~/.ssh`, or `.env`. Allow network only during setup, then snapshot. Pin images, commits, and dependencies. One offensive team said test beds plus running PoCs was the biggest efficacy lever. A model told it had no network still fetched from GitHub, so enforce limits in code and configuration.
3. **Discovery.** Short prompts that state the goal beat long checklists. Give tools (grep, SAST, fuzzers, request tools). Partition the search space and run parallel agents per partition. Brute-force scaling gave duplicates. Skill: `vuln-scan`.
4. **Verification.** Use an independent verifier in a fresh container with only the PoC or finding plus the code. Prompt it to disprove the finding. An adversarial verifier roughly halved non-exploitable findings. Requiring a confirming PoC brought false positives near zero. A failed PoC does not prove a false positive.
5. **Triage.** Deduplicate by root cause: a cheap deterministic pass first (same file, same category, lines within ten lines), then model rules. Answer a severity rubric before assigning severity: reachability, attacker control, preconditions, authentication, read versus write, blast radius. Starting thresholds: zero preconditions plus unauthenticated remote is critical or high; one or two preconditions or an authenticated path is medium; three or more or local-only is low. Skill: `triage`.
6. **Patching.** Write a failing test first. Re-run the PoC on the patched code. Ask for the smallest root-cause change. Search variants at two levels (same pattern, same class). Validation ladder: build, reproduce, regression check, re-attack by a fresh discovery agent. A human must own each patch. Skill: `patch`.

- Run the loop several times on the first pass and stop on net-new findings. First scans surface more than expected, so budget for the post-scan pipeline before more scanning.
- Other resources named: Claude Security, the `claude-code-security-review` GitHub Action, and two cookbooks.

## Practical takeaways

- Commit a `THREAT_MODEL.md` and give the discovery and triage agents the same file.
- Build one pinned, egress-locked sandbox per target service before scanning at scale.
- Use a separate verifier agent that has no shared history with the finder.
- Triage with a written severity rubric. Send engineers only critical and high findings.
- Require a failing test and a PoC re-run for every patch. Assign a human owner to every patch.
- Plan capacity for fixing, not only finding: 97 patched out of 1,596 disclosed is the vendor's own example of the gap.

## Entities

[[anthropic]], [[claude-code]], [[github]]

## Concepts

[[ai-vulnerability-discovery]], [[ai-patching]], [[threat-modeling]], [[vulnerability-management]], [[agent-sandboxing]], [[secure-code-review]], [[static-analysis]], [[fuzzing]]

## Notable claims & data

- 1,596 disclosed versus 97 patched (as of 2026-05-22) is Anthropic's own count.
- The 90%, 40%, and "roughly halved" figures come from individual partner teams and are not independently checked.

## Connections

- Complements [[anthropic-securing-ai-native-sdlc]] (security review in CI) and [[anthropic-claude-code-security-review]].
- Similar find-verify-patch pipeline from OpenAI: [[openai-codex-security-review-sdlc]].
- Harness repository listed in the manifest as [[anthropic-defending-code-reference-harness]].
