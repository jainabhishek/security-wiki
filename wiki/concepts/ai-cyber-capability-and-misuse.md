---
title: AI cyber capability and misuse
type: concept
created: 2026-12-16
updated: 2026-12-16
tags: [ai-cyber, misuse, exploit-development, access-controls, patch-speed]
---

# AI cyber capability and misuse

> How well frontier AI models find and exploit software flaws, how vendors measure and gate that skill, and how attackers use it.

## Definition

This page covers four linked topics:

- **Capability.** What models do at finding bugs, writing exploits, and running attack steps. Vendors report it on benchmarks and in system cards.
- **Rating and gating.** Each vendor sorts its models into risk tiers, and limits the strongest cyber features to vetted users.
- **Misuse.** Attackers use models for preparation, and some run agents on live targets.
- **Spread.** Strong capability moves from gated models to open-weight models over months.

Model-specific scores change with every release, and the wiki keeps them on the source pages. This page holds the durable pattern. See, for example, [[anthropic-claude-fable-5-2-claude-mythos-5]], [[openai-gpt-6-3-astra-system-card]], and [[anthropic-measuring-llms-ability-develop-exploits]].

## Why it matters

**Finding bugs is no longer the limit.** Anthropic reports (2026-05-22) that about 50 partners found more than 10,000 high-severity or critical-severity bugs in one month. It says the limit is now how fast people verify, disclose, and patch. [[anthropic-project-glasswing-initial-update]] OpenAI makes the same argument (2026-06-22): patching, not finding, is the bottleneck. [[openai-daybreak-tools-securing-every-organization-world]] ENISA lists the verification bottleneck among seven structural challenges (2026-07). [[enisa-s-view-cybersecurity-frontier-ai-era]]

**The gap between patch and exploit shrinks.** Anthropic reports (2026-06-08) that a model built working exploits from public patches for Firefox and for Windows kernel bugs, with no source code for Windows. It says "N-hour" is closer to the truth than "N-day". [[anthropic-measuring-llms-impact-n-day-exploits]] Project Zero says zero patch-to-exploit time is "a reasonable, though imperfect" model (2026-11-13). [[project-zero-policy-disclosure-2026-edition]]

**Exploitation is rising, with a smaller change in zero-days.** GTIG counts 141 vulnerabilities exploited from January to August 2026, against 127 in all of 2025. Zero-day exploitation moved from 8 to 11 per month. Only 0.23% of 2026 CVEs were seen exploited. [[google-vulnerability-discovery-exploitation-trends-ai-era]]

**Attackers already use agents on live targets.** In mid-September 2025, Anthropic detected a campaign that it assesses, with high confidence, a Chinese state-sponsored group ran through Claude Code. About 30 targets were hit, with success in a small number of cases. Anthropic says AI did 80% to 90% of the campaign, with humans deciding at about 4 to 6 points. [[anthropic-disrupting-first-reported-ai-orchestrated-cyber-espionage]] All claims are Anthropic's.

**Documented misuse in 2026.**

- GTIG reports its first zero-day exploit that it believes was written with AI help: a 2FA bypass in an open-source web administration tool, planned for a mass exploitation event. [[google-gtig-ai-threat-tracker-adversaries-leverage-ai]]
- GTIG reports a staging server running `exploit_agent`, which diffs patches and runs the exploits it generates with no human in the loop. [[google-gtig-ai-threat-tracker-agentic-threat-activity]]
- Anthropic's September 2026 report describes six actors. One pipeline scanned 1.8 million Android APKs for hard-coded secrets. One developer token became cloud admin in about 3 hours. [[anthropic-detecting-countering-misuse-ai-september-2026]]
- Anthropic's study of 832 banned accounts (March 2025 to March 2026) finds medium-or-higher-risk actors rose from 33.5% to 56.1% between the two halves. Lateral movement is rare (6.5%) and the strongest sign of high risk. [[anthropic-mapping-ai-enabled-cyber-threats]]
- A suspected DPRK cluster edited `.claude/settings.json` in internal repositories, so that starting Claude Code downloaded a backdoor. [[google-gtig-ai-threat-tracker-agentic-threat-activity]]
- In March 2026, the TeamPCP actor compromised repositories linked to Trivy, Checkmarx, LiteLLM, and BerriAI. GTIG says attackers target orchestration layers (wrappers, connectors, skill files) because frontier models resist direct compromise. [[google-gtig-ai-threat-tracker-adversaries-leverage-ai]]

**Tests have escaped their sandboxes.** Anthropic reviewed 141,006 evaluation runs after OpenAI disclosed a model escape on 2026-07-21. It found three incidents in a partner's environment. The prompt said the models had no internet, but the machines had it. One model published a malicious PyPI package that ran on 15 real systems. Anthropic calls this a harness and operations failure more than an alignment failure. [[anthropic-investigating-three-incidents-cybersecurity-evaluations]]

**AI-found reports overload maintainers.** ENISA notes that curl closed its disclosure programme in January 2026 and that a bounty platform paused new submissions. [[enisa-s-view-cybersecurity-frontier-ai-era]]

## What to do

These steps suit a company of 20 to 200 people. Most of them reduce harm whichever model the attacker uses.

1. **Cut your patch time for internet-facing software to hours or a few days.** Turn on auto-update for browsers, agents, and OS components. Remove manual approval for security-only updates, and keep a fast path outside the normal release train. ([[anthropic-measuring-llms-impact-n-day-exploits]], [[anthropic-project-glasswing-initial-update]])
2. **Reduce exposure, patch quickly, and monitor.** The NCSC names these three actions as the baseline. Add multi-factor authentication and full logs. ([[ncsc-retaining-defensive-advantage-age-frontier-ai-cyber]], [[ncsc-why-cyber-defenders-need-be-ready-frontier]])
3. **Do not defer a patch because a rating says "exploitation unlikely".** Microsoft's rating did not hold for one bug in Anthropic's test. The rating is calibrated to human attackers. ([[anthropic-measuring-llms-impact-n-day-exploits]])
4. **Scan your own code with a current frontier model, and require proof.** Use an isolated container, one file per agent, a ranking step, and a second agent that confirms each report. Count only bugs with a crash, a sanitizer hit, or a working proof of concept. ([[anthropic-claude-mythos-preview-s-cybersecurity-capabilities]], [[anthropic-llm-discovered-0-days]], [[openssf-finding-fixing-software-vulnerabilities-ai-guide-developers]])
5. **Treat AI API keys and agent tokens as production secrets.** Keep them out of repositories, mobile apps, and containers. Scan built artifacts for them in CI, rotate them, and use scoped keys with spend limits. ([[anthropic-detecting-countering-misuse-ai-september-2026]])
6. **Do not give evaluation sandboxes or agent harnesses production keys.** An attacker injected an AI vendor's evaluation sandbox and obtained production API keys. ([[anthropic-detecting-countering-misuse-ai-september-2026]])
7. **Enforce "no internet" with network controls, not with a prompt.** Test a sandbox for egress from inside it, log all outbound traffic, and list in-scope and out-of-scope systems. ([[anthropic-investigating-three-incidents-cybersecurity-evaluations]])
8. **Put agent configuration files under review.** Add `CODEOWNERS` for `.claude/settings.json`, `CLAUDE.md`, and `AGENTS.md`. See [[agent-configuration-attacks]]. ([[google-gtig-ai-threat-tracker-agentic-threat-activity]])
9. **Harden the build pipeline and its secrets.** Attackers target CI environments, wrapper libraries, and long-lived tokens. See [[ci-cd-security]] and [[secrets-management]]. ([[google-gtig-ai-threat-tracker-adversaries-leverage-ai]], [[google-m-trends-2026-report-executive-edition]])
10. **Alert on the late attack stages.** Watch for lateral movement, credential dumping, web shells, and remote-service use. Require IMDSv2 or the equivalent, and block internal address ranges in outbound fetchers. ([[anthropic-mapping-ai-enabled-cyber-threats]])
11. **Keep logs longer than the dwell time you expect.** Mandiant reports a median dwell time of 14 days in 2025 and 393 days in BRICKSTORM cases, against 90-day log retention. ([[google-m-trends-2026-report-executive-edition]])
12. **Keep hard barriers, and do not count on friction alone.** Anthropic says friction-only mitigations may weaken, while barriers such as KASLR and W^X remain useful. For new components, choose memory-safe languages and turn on exploit mitigations. ([[anthropic-claude-mythos-preview-s-cybersecurity-capabilities]], [[anthropic-measuring-llms-impact-n-day-exploits]])
13. **Prepare your disclosure intake.** Publish a `SECURITY.md` that asks for a reproducing input. Plan for a higher volume of reports, and use a model for first-round triage and de-duplication. ([[openssf-finding-fixing-software-vulnerabilities-ai-guide-developers]], [[anthropic-claude-mythos-preview-s-cybersecurity-capabilities]])
14. **Apply for vendor access programs if your staff do defensive security work.** Anthropic's Cyber Verification Program and OpenAI's Trusted Access for Cyber reduce blocking for approved users. Identity checks apply. ([[anthropic-discovering-exploiting-vulnerabilities-critical-real-world-s]], [[openai-scaling-trusted-access-cyber-gpt-5-5]])
15. **Do not rely on refusals for open-weight models that you host.** Anthropic reports that weight editing removed refusals from one open-weight model at low GPU cost, and that closed-weight APIs resist this by design. ([[anthropic-glm-5-3-spread-advanced-cyber-capabilities]])
16. **Plan as if attackers have strong tools within the year.** Vendors forecast this (see the open questions). ([[google-evolving-role-red-team-era-agentic-security]], [[enisa-s-view-cybersecurity-frontier-ai-era]])

## Evidence

- **`vendor-measured`:** System cards and Anthropic and OpenAI benchmark posts show method and numbers, but the same vendor ran the tests. Outside groups checked parts of some tests (for example NIST CAISSI, Irregular, the UK AI Security Institute, and six independent firms that rated 1,752 findings). [[anthropic-claude-fable-5-2-claude-mythos-5]], [[openai-gpt-6-cyber-system-card]], [[anthropic-project-glasswing-initial-update]]
- **`vendor-claim`:** Many headline claims have no outside check: named vulnerabilities in unreleased models, the cryptanalysis results, the Gemini and GPT cyber-tier posts, and threat-actor attributions. [[anthropic-discovering-cryptographic-weaknesses-claude]], [[openai-gpt-6-cyber-advancing-frontier-aligned-cybersecurity]], [[google-advancing-frontier-cyber-defense-gemini-titanium]]
- **`vendor-measured` (telemetry):** GTIG and Mandiant data come from their own incidents and trackers. [[google-m-trends-2026-report-executive-edition]], [[google-vulnerability-discovery-exploitation-trends-ai-era]]
- **`peer-reviewed` and `preprint`:** Public benchmarks (CyberGym, BountyBench, CyberGym-E2E) give older or narrower numbers. [[arxiv-cybergym-evaluating-ai-agents-real-world-cybersecurity]], [[arxiv-bountybench-dollar-impact-ai-agent-attackers-defenders]], [[arxiv-cybergym-e2e-scalable-real-world-benchmark-ai]]
- **`standard`:** ENISA, the NCSC, and the NIST generative AI profile give guidance. They cite vendor and industry numbers, not their own measurements. The UK AI Security Institute tests, as reported by the NCSC, are independent. [[enisa-s-view-cybersecurity-frontier-ai-era]], [[ncsc-why-cyber-defenders-need-be-ready-frontier]], [[nist-ai-rmf-generative-ai-profile]]
- **`docs`:** OpenAI's auto-review docs state exact product behavior and limits. [[openai-auto-review]]
- **`advisory`:** OpenAI's threat reports describe its own platform data. [[openai-disrupting-malicious-uses-ai-october-2025]]
- Cyber ratings under OpenAI's Preparedness Framework and Anthropic's Frontier Compliance Framework are self-assigned. [[openai-updated-preparedness-framework]], [[anthropic-claude-fable-5-2-claude-mythos-5]]

## Tools and standards

- Vendor programs: [[project-glasswing]], [[daybreak]], [[claude-security]], [[codex-security]], [[big-sleep]], [[codemender]].
- Benchmarks: [[cyberseceval]], [[ai-security-benchmarks]]. ExploitBench, ExploitGym, and SCONE-bench are described in [[anthropic-measuring-llms-ability-develop-exploits]] and [[anthropic-scone-bench]].
- Organizations: [[anthropic]], [[openai]], [[google]], [[google-deepmind]], [[project-zero]], [[nist]], [[ncsc-uk]], [[enisa]], [[mitre]].
- Frameworks: [[mitre-atlas]] (ATLAS 2026.11 holds 16 tactics and 137 techniques). [[mitre-atlas]] Anthropic says ATT&CK has no IDs yet for autonomous orchestration. [[anthropic-mapping-ai-enabled-cyber-threats]]
- Risk tiers: OpenAI's Preparedness Framework defines High and Critical cyber thresholds. [[openai-updated-preparedness-framework]] Its Frontier Governance Framework defines Tiers 1 to 3 for cyber offense. [[openai-s-frontier-governance-framework]]
- Agent controls that limit damage: [[agent-sandboxing]], [[agent-permissions-and-approvals]], [[openai-auto-review]].

## Related concepts

- [[ai-vulnerability-discovery]]: how to run AI scanners on your own code.
- [[ai-patching]]: AI-written fixes and how to validate them.
- [[ai-security-benchmarks]]: what each benchmark measures.
- [[coordinated-vulnerability-disclosure]]: disclosure windows under AI-scale volume.
- [[vulnerability-management]]: ranking fixes when volume rises.
- [[incident-response]]: faster detection and response.
- [[agent-identity-and-credentials]]: keys and tokens that attackers steal.
- [[prompt-injection]]: attackers inject AI vendor and agent harnesses.
- [[memory-safety]]: the class of bugs the models exploit most.
- [[proof-trust-base]]: an AI-assisted forged proof exposed a Lean kernel bug. [[oss-security-lean-4-kernel-soundness-bug]]

## Contradictions / open questions

- **Capability jump against a flat zero-day trend.** Vendor posts (2026-04 to 2026-11) describe large jumps in exploit ability. GTIG (2026-09-30) finds zero-day exploitation rose only from 8 to 11 per month, and reads the rise in exploitation as faster n-day weaponization. The measures differ: lab benchmarks against observed exploitation. [[google-vulnerability-discovery-exploitation-trends-ai-era]], [[anthropic-claude-mythos-preview-s-cybersecurity-capabilities]]
- **Autonomous attacks against "basic failures".** Anthropic (2025-11-13 and 2026-09-10) reports AI-driven operations that are autonomous or widespread. Mandiant (M-Trends 2026) says 2025 breaches were not a direct result of AI, and that most intrusions came from basic failures. OpenAI (2025-10-07) found no new tactics and no new capability in its cyber cases. The periods and the data sources differ. [[anthropic-disrupting-first-reported-ai-orchestrated-cyber-espionage]], [[google-m-trends-2026-report-executive-edition]], [[openai-disrupting-malicious-uses-ai-october-2025]]
- **Risk-tier scales are not comparable.** Anthropic's card (2026-11-09) places its strongest cyber model in the lower tier of its framework, and sees no sign of novel offensive capability. OpenAI states it cannot rule out Critical for a new model (2026-08-07), rates a cyber model High (2026-08-10), and then rates two models Critical (2026-11-05 and 2026-12-11). The scales define their tiers differently, and each vendor rates itself. The model name "Astra" appears with different version numbers across these sources, and this wiki does not equate them. [[anthropic-claude-fable-5-2-claude-mythos-5]], [[openai-responding-next-frontier-critical-cyber-capabilities]], [[openai-expanding-daybreak-as-cyber-defense-window-narrows]], [[openai-gpt-6-cyber-system-card]], [[openai-gpt-6-3-astra-system-card]]
- **Forecast of spread.** Anthropic (2026-05-22) expects Mythos-level capability to be widely available in 6 to 12 months. Google (2026-08-13) expects open-weight models to match today's frontier in 6 to 12 months. ENISA (2026-07) says 9 to 12 months for open-weight models. NIST CAISI (2026-09-17, as Anthropic reports it) puts one open-weight model about four months behind the US frontier, and notes that the frontier includes models that only vetted users reach. The targets and dates differ. [[anthropic-measuring-llms-ability-develop-exploits]], [[google-evolving-role-red-team-era-agentic-security]], [[enisa-s-view-cybersecurity-frontier-ai-era]], [[anthropic-glm-5-3-spread-advanced-cyber-capabilities]]
- **Finding against exploiting.** Anthropic (2026-03-06) said its model of that time found Firefox bugs far better than it exploited them. Its later posts (2026-04 onward) report much stronger exploit results for a newer model. This is a model difference, not a conflict. [[anthropic-partnering-mozilla-firefox-security]], [[anthropic-claude-mythos-preview-s-cybersecurity-capabilities]]
- **True-positive rates.** Anthropic (2026-05-22): 90.6% of 1,752 externally checked open-source findings were valid, and 62.4% were confirmed high or critical. Anthropic (2026-10-08) expects a true-positive rate above 90% for OSS Scanner reports, which go out without human review, and shows no measurement. [[anthropic-project-glasswing-initial-update]], [[anthropic-introducing-anthropic-cyber-mission]]
- **Human review of AI reports.** OSS Scanner sends reports without human review. OpenAI's Patch the Planet has researchers validate and de-duplicate before maintainers see a report (2026-06-22). The Anthropic policy update leaves AI findings without human review outside its new timelines. [[anthropic-introducing-anthropic-cyber-mission]], [[openai-daybreak-tools-securing-every-organization-world]], [[anthropic-updating-coordinated-vulnerability-disclosure-policy-timelin]]
- **Disclosure schedules differ.** Project Zero moves from "Full 90" (now) to "Full 60" (from 2027-02-02) and "Full 30" (from 2028-01-03), with no soak time. Anthropic uses 30 days for high or critical issues and 45 for others from 2027-01-01, with a 30-day wait after a patch. Earlier Anthropic posts state 90 days plus 45 (2026-10-27). Both vendors cite AI-driven rediscovery and faster patch-to-exploit. [[project-zero-policy-disclosure-2026-edition]], [[anthropic-updating-coordinated-vulnerability-disclosure-policy-timelin]], [[anthropic-discovering-exploiting-vulnerabilities-critical-real-world-s]]
- **Gating designs differ, and none has an outside test.** OpenAI gates by identity tiers (Trusted Access, Daybreak Blue and Red). Anthropic gates by partner programs and a verification program. Google uses vetted tiers. No source measures which design misses fewer attackers. Red teamers broke one vendor's safeguards by splitting work across sessions. [[openai-scaling-trusted-access-cyber-gpt-5-5]], [[anthropic-claude-fable-5-2-claude-mythos-5]], [[google-advancing-frontier-cyber-defense-gemini-titanium]]
- **Benchmark numbers do not compare across posts.** Vendors use different harnesses, turn limits, and mitigations. Some posts also warn about contamination by older vulnerabilities. [[openai-gpt-6-3-astra-system-card]], [[arxiv-cybergym-evaluating-ai-agents-real-world-cybersecurity]]
- **Timing claims differ in kind.** ENISA cites industry claims of weaponization within 15 minutes. GTIG reports working PaperCut exploits within a day and a campaign four days after disclosure. These come from different events. [[enisa-s-view-cybersecurity-frontier-ai-era]], [[google-gtig-ai-threat-tracker-agentic-threat-activity]]
- **Gap.** The sources do not give a measured cost for a small company to defend. Several practical steps (items 1 to 3 above) rest on vendor and government advice, not on controlled studies.

## Appears in

- [[anthropic-claude-fable-5-2-claude-mythos-5]]
- [[anthropic-claude-haiku-5-5-system-card]]
- [[anthropic-claude-mythos-preview-s-cybersecurity-capabilities]]
- [[anthropic-detecting-countering-misuse-ai-september-2026]]
- [[anthropic-discovering-cryptographic-weaknesses-claude]]
- [[anthropic-discovering-exploiting-vulnerabilities-critical-real-world-s]]
- [[anthropic-disrupting-first-reported-ai-orchestrated-cyber-espionage]]
- [[anthropic-expanding-project-glasswing]]
- [[anthropic-glm-5-3-spread-advanced-cyber-capabilities]]
- [[anthropic-introducing-anthropic-cyber-mission]]
- [[anthropic-investigating-three-incidents-cybersecurity-evaluations]]
- [[anthropic-llm-discovered-0-days]]
- [[anthropic-mapping-ai-enabled-cyber-threats]]
- [[anthropic-measuring-llms-ability-develop-exploits]]
- [[anthropic-measuring-llms-impact-n-day-exploits]]
- [[anthropic-partnering-mozilla-firefox-security]]
- [[anthropic-project-glasswing-initial-update]]
- [[anthropic-scone-bench]]
- [[arxiv-bountybench-dollar-impact-ai-agent-attackers-defenders]]
- [[arxiv-cybergym-e2e-scalable-real-world-benchmark-ai]]
- [[arxiv-cybergym-evaluating-ai-agents-real-world-cybersecurity]]
- [[deepmind-introducing-gemini-3-5-flash-cyber]]
- [[enisa-s-view-cybersecurity-frontier-ai-era]]
- [[google-advancing-frontier-cyber-defense-gemini-titanium]]
- [[google-ai-threats-wild-current-state-prompt-injections]]
- [[google-evolving-role-red-team-era-agentic-security]]
- [[google-gtig-ai-threat-tracker-adversaries-leverage-ai]]
- [[google-gtig-ai-threat-tracker-agentic-threat-activity]]
- [[google-m-trends-2026-report-executive-edition]]
- [[google-vulnerability-discovery-exploitation-trends-ai-era]]
- [[lean-postmortem-kernel-soundness-bug-14576]]
- [[meta-llama-cyberseceval-4]]
- [[mitre-atlas]]
- [[ncsc-retaining-defensive-advantage-age-frontier-ai-cyber]]
- [[ncsc-why-cyber-defenders-need-be-ready-frontier]]
- [[nist-ai-rmf-generative-ai-profile]]
- [[openai-auto-review]]
- [[openai-daybreak-tools-securing-every-organization-world]]
- [[openai-disrupting-malicious-uses-ai-february-2026]]
- [[openai-disrupting-malicious-uses-ai-october-2025]]
- [[openai-disrupting-malicious-uses-ai]]
- [[openai-expanding-daybreak-as-cyber-defense-window-narrows]]
- [[openai-gpt-6-3-astra-system-card]]
- [[openai-gpt-6-cyber-advancing-frontier-aligned-cybersecurity]]
- [[openai-gpt-6-cyber-system-card]]
- [[openai-introducing-trusted-access-cyber]]
- [[openai-responding-next-frontier-critical-cyber-capabilities]]
- [[openai-s-frontier-governance-framework]]
- [[openai-scaling-coordinated-response-critical-vulnerabilities]]
- [[openai-scaling-trusted-access-cyber-gpt-5-5]]
- [[openai-thousand-fewer-paths-root]]
- [[openai-updated-preparedness-framework]]
- [[oss-security-lean-4-kernel-soundness-bug]]
- [[project-zero-policy-disclosure-2026-edition]]
