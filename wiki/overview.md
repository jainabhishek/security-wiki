---
title: Overview — securing a codebase in 2026
type: overview
created: 2026-12-16
updated: 2026-12-22
tags: [overview, thesis]
---

# Overview: securing a codebase in 2026

This wiki answers one question: how does a software company of 20 to 200 people
secure its codebase? The scope covers the code, its dependencies and build
pipeline, its secrets and access controls, the AI agents that read and change
the code, and the ways to find and prove bugs. Network and cloud
infrastructure, model training, and compliance certification are out of scope.

The wiki holds 429 source pages, 44 concept pages, and the entity pages
for organizations, standards, products, and proof tools. Start with the
concept pages below. Each concept page ends with a numbered "What to do" list
for a company of this size. Most steps cite a source, and a few are the wiki's
own advice.

## The thesis in six points

Each point names its evidence label (see `CLAUDE.md`).

1. **The basics still carry the most weight.** NIST's SSDF states outcomes
   for four practice groups: prepare, protect, produce, and respond
   ([[nist-sp-800-218-rev-1-ssdf-version]], `standard`). CISA asks makers to
   own customer security outcomes and to ship secure defaults
   ([[cisa-secure-design-shifting-balance-cybersecurity-risk-principles]],
   `standard`). Memory-safe languages remove a whole class of bugs in safe code
   ([[cisa-case-memory-safe-roadmaps]], `standard`). See
   [[secure-development-lifecycle]], [[secure-by-design]], and
   [[memory-safety]].

2. **The supply chain is the main path in.** Stolen publishing tokens, bad
   releases, and compromised CI actions reach a company through its
   dependencies and pipeline. The controls are pinning, a minimum package age,
   trusted publishing, provenance, and short-lived credentials. No source
   measures how much each control cuts attack counts. See
   [[software-supply-chain-security]], [[dependency-management]],
   [[ci-cd-security]], and [[secrets-management]].

3. **Coding agents turn text into commands.** A model has no built-in split
   between instructions and data. The UK NCSC says prompt injection may never
   be fully mitigated in the way SQL injection can be
   ([[ncsc-prompt-injection-not-sql-injection]], `standard`). An adaptive
   attack paper bypassed 12 published defenses, with attack success above 90%
   for most ([[arxiv-attacker-moves-second-stronger-adaptive-attacks-bypass]],
   `preprint`). In IssueTrojanBench, 2,776 of 4,176 agent runs (66.5%) carried
   out a malicious issue. The agent frameworks blocked 0 of the 1,400 resisted
   runs; the models refused instead
   ([[arxiv-issuetrojanbench-benchmarking-ai-coding-agents-against-malicious]],
   `preprint`). So the design must limit what a fooled agent can do. Meta's
   Rule of Two says one session should have at most two of three properties:
   untrusted input, access to sensitive data or systems, and the ability to
   change state or communicate out
   ([[meta-agents-rule-two-practical-approach-ai-agent]], `vendor-claim`). See
   [[prompt-injection]], [[prompt-injection-defenses]],
   [[coding-agent-security]], [[agent-sandboxing]],
   [[agent-permissions-and-approvals]], [[agent-configuration-attacks]], and
   [[mcp-security]].

4. **AI now finds and fixes bugs at scale, and disclosure clocks are
   shrinking.** Anthropic reports that six outside firms, or Anthropic in a
   few cases, assessed 1,752 Project
   Glasswing findings: 90.6% were true positives and 62.4% were high or
   critical ([[anthropic-project-glasswing-initial-update]],
   `vendor-measured`). Google Project Zero moves from a 90-day window to 60
   days on 2027-02-02 and to 30 days on 2028-01-03
   ([[project-zero-policy-disclosure-2026-edition]], `docs`). Anthropic moves
   to 30 days for high and critical bugs and 45 days for others, for reports
   from 2027-01-01
   ([[anthropic-updating-coordinated-vulnerability-disclosure-policy-timelin]],
   `docs`). A company must be ready to receive and patch reports faster. See
   [[ai-vulnerability-discovery]], [[ai-patching]],
   [[coordinated-vulnerability-disclosure]], and
   [[vulnerability-management]].

5. **Proofs are getting cheaper, but a proof covers only its specification
   and its trust base.** AI agents now write machine-checked proofs about real
   code ([[anthropic-llms-making-formal-software-verification-feasible-much]],
   `vendor-measured`). The checker proves the stated theorem, not the intended one
   ([[genproof-proofs-cheap-now-specs-next]], `vendor-claim`). The checker itself can fail: a
   Lean 4 kernel soundness bug affected all versions up to and including
   v4.31.0 ([[oss-security-lean-4-kernel-soundness-bug]], `advisory`). The two
   accounts of that bug disagree on the role of the nanoda checker
   ([[lean-postmortem-kernel-soundness-bug-14576]]). See
   [[formal-verification]], [[ai-assisted-formal-verification]],
   [[specification-gap]], and [[proof-trust-base]].

6. **Most effect sizes are vendor numbers.** Few sources measure a control
   outside the vendor that sells it. Gaps the concept pages record include: no
   independent escape test of any agent sandbox, no independent false-negative
   rate for any AI reviewer, and no measure of whether a shorter embargo
   reduces harm. Read every `vendor-claim` as a claim, not a fact.

## Map of the concept pages

**Build software securely**
- [[secure-development-lifecycle]] · [[secure-by-design]] ·
  [[threat-modeling]] · [[secure-coding]] · [[secure-code-review]]

**Find and fix bugs**
- [[static-analysis]] · [[fuzzing]] · [[memory-safety]] ·
  [[vulnerability-management]]

**Supply chain and pipeline**
- [[software-supply-chain-security]] · [[dependency-management]] · [[sbom]]
  · [[signing-and-provenance]] · [[package-registry-security]]
- [[ci-cd-security]] · [[secrets-management]] ·
  [[repository-access-control]]

**AI coding agents**
- [[coding-agent-security]] · [[agent-sandboxing]] ·
  [[agent-permissions-and-approvals]] · [[agent-identity-and-credentials]]
- [[agent-configuration-attacks]] · [[mcp-security]] ·
  [[agent-monitoring-and-audit-logging]]

**Prompt injection and LLM applications**
- [[prompt-injection]] · [[prompt-injection-defenses]] ·
  [[llm-application-security]] · [[ai-red-teaming]]

**Risks of AI-written code and AI capability**
- [[ai-generated-code-risks]] · [[package-hallucination]] ·
  [[ai-cyber-capability-and-misuse]]

**AI for defense**
- [[ai-vulnerability-discovery]] · [[ai-patching]] ·
  [[ai-security-benchmarks]]

**Formal verification**
- [[formal-verification]] · [[ai-assisted-formal-verification]] ·
  [[proof-trust-base]] · [[specification-gap]] · [[program-logics]]
- [[rust-verification]] · [[verified-cryptography]] ·
  [[protocol-verification]]

**Disclosure and response**
- [[coordinated-vulnerability-disclosure]] · [[incident-response]]

## Known gaps in the source set

These sources were approved but not captured, so no page cites them:

- S199, OpenSSF and CNCF "Securing Open Source in the Age of AI" (behind a
  form).
- S351, ACM paper "Formal Methods in Industry: A Critical Evaluation of Their
  Use at AWS" (optional; ACM returned HTTP 403).
- S407, Google AI Vulnerability Reward Program rules (optional; the page needs
  JavaScript).

Some sources were captured only in part:

- S111, CISA agentic AI guidance: captured from its landing page only.
- S040, S096, and S097, NIST special publications: captured from their
  abstracts only.
- S135, NIST AI 800-5 on AI agent security: abstract only, because the PDF
  returned HTTP 404 on 2026-12-21.
- Manuals and project sites, captured from the front page or one chapter only:
  [[lean-language-reference]] (S297),
  [[lean-functional-programming-lean]] (S300),
  [[lean-theorem-proving-lean-4]] (S299),
  [[verus-tutorial-reference]] (S303),
  [[hacl-evercrypt-manual]] (S306),
  [[frama-c-documentation]] (S345),
  [[fstar-lang-f]] (S341),
  [[proverif]] (S347),
  [[galois-saw-software-analysis-workbench]] (S319),
  [[scorecard-openssf-scorecard]] (S087).
- Other captures can also be partial. The `Captured:` or `Pages read:` line at
  the top of each `raw/` file says what the agent read.

`sources.md` lists every approved source.
