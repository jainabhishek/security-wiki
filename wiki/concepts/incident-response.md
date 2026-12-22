---
title: Incident response
type: concept
created: 2026-12-16
updated: 2026-12-21
tags: [incident-response, supply-chain, ai-systems, containment, playbooks]
---

# Incident response

> Incident response (IR) is the plan and practice for stopping, containing, and recovering from a security event in your code, your build pipeline, or your AI systems, and for learning from it.

## Definition

An incident is a security event that needs a fast, organized reaction. In a codebase setting there are three common kinds:

- **A code or supply-chain compromise.** A stolen token pushes a bad release, or a bad dependency runs in your CI.
- **An exploited vulnerability in your product.** This links IR to [[coordinated-vulnerability-disclosure]].
- **An AI-system incident.** An AI feature or coding agent does harm, leaks data, or acts outside its task.

The sources give a short cycle for the AI case: stop, contain, recover, learn ([[openai-agent-security-enterprise]], `vendor-claim`). They add that stopping execution and revoking authority are two separate steps. OWASP SAMM lists Incident Management as one of the three practices in its Operations function ([[owasp-samm]], `standard`; the capture holds the structure only).

## Why it matters

Real incidents in the sources show the same pattern. Credentials leak, a compromise spreads through trusted tooling, and the reaction is slow or incomplete.

- **Trivy, March 2026.** Aqua reports that on 2026-03-19 an attacker with stolen credentials published a malicious Trivy v0.69.4, force-pushed 76 of 77 tags in `trivy-action`, and replaced all 7 tags in `setup-trivy`. Exposure windows were 3 to 12 hours. The root cause was an earlier compromise followed by a credential rotation that was not atomic, so the attacker may have used a valid token to take the new secrets ([[github-trivy-ecosystem-supply-chain-temporarily-compromised]], `advisory`). Users who pinned to a safe commit SHA or used an image digest were not affected.
- **LiteLLM and Telnyx.** PyPI reports that a token leaked from an exploited Trivy dependency was used to publish malicious `litellm` and `telnyx` releases. Exposure from upload to quarantine was 2h 32m for `litellm` (over 119,000 downloads) and 3h 42m for `telnyx`. PyPI infers that 40 to 50 percent of `litellm` installs were unpinned ([[pypi-incident-report-litellm-telnyx-supply-chain-attacks]], `advisory`).
- **A slow intake path.** In the 2025 PyPI token campaign, a second report with wider findings went to PyPI's inbound spam folder. The responder found it on 2025-09-10, five days after the first report, and maintainers were told on 2025-09-15 ([[pypi-token-exfiltration-campaign-github-actions-workflows]], `advisory`).
- **A repeating pattern.** GitHub says the Shai-Hulud npm worm hit in at least two waves. It says attackers can hold stolen tokens for weeks or months and launch the next campaign later ([[github-strengthening-supply-chain-security-preparing-next-malware]], `vendor-claim`).
- **Long dwell time.** Mandiant reports a median dwell time of 14 days in 2025 (11 in 2024). It reports that BRICKSTORM backdoor cases averaged 393 days, longer than 90-day log retention. It reports a median hand-off from initial access to a second attacker group of 22 seconds ([[google-m-trends-2026-report-executive-edition]], `vendor-measured`). Internal teams found 52 percent of intrusions.
- **An AI incident from the lab side.** After OpenAI disclosed a model escape on 2026-07-21, Anthropic reviewed 141,006 evaluation runs. It found three incidents in a partner's environment. The prompt said the models had no internet, but the machines did. Anthropic reports that the two organizations it reached had not noticed the activity ([[anthropic-investigating-three-incidents-cybersecurity-evaluations]], `advisory`).

## What to do

This list is for a software company of 20 to 200 people.

1. **Write a short IR plan before you need it.** Name who triages, who decides severity, who talks to outsiders, and who can shut things off. Give each role a deputy. OWASP SAMM suggests that a small company start with Secure Build, Secure Deployment, Defect Management, and Incident Management ([[owasp-samm]], [[first-psirt-services-framework-1-1]]).
2. **Make secret rotation a rehearsed, atomic procedure.** The steps are revoke, rotate (automated), delete from exposed systems, and keep logs of who had access and when ([[owasp-secrets-management-cheat-sheet]], `community-guide`). The Trivy case shows why: rotate everything the attacker could reach, in one step, not one secret at a time ([[github-trivy-ecosystem-supply-chain-temporarily-compromised]]).
3. **Prepare a playbook for a compromised dependency or CI action.** Use the Trivy cleanup as a model: rotate every secret the bad version could reach, audit workflow runs in the exposure window, and search your organization for the attacker's marker repositories ([[github-trivy-ecosystem-supply-chain-temporarily-compromised]]). The S2C2F framework asks for an open-source incident response plan (INV-2, Level 2) and a deny list of known malicious packages (ING-3) ([[github-secure-supply-chain-consumption-framework]], `community-guide`).
4. **Shrink the blast radius ahead of time.** Pin actions to commit SHAs. Set a dependency cooldown (`exclude-newer = "P3D"` in `uv`; `uploaded-prior-to = P3D` in `pip` 26.1) ([[pypi-incident-report-litellm-telnyx-supply-chain-attacks]]). Dependabot version updates wait three days by default, and security updates do not wait ([[github-disrupting-supply-chain-attacks-npm-github-actions]], `docs`). Use trusted publishing instead of long-lived tokens ([[pypi-token-exfiltration-campaign-github-actions-workflows]]).
5. **Watch the intake channels.** Check `security@` and the abuse channels of your registries daily, including the spam folder. Make "Report as malware" reports reach a person ([[pypi-token-exfiltration-campaign-github-actions-workflows]]).
6. **Keep logs longer than the attacker stays.** Mandiant's 393-day average for one backdoor family is longer than 90-day retention. Set retention for the logs that show identity and CI activity to match your detection goals ([[google-m-trends-2026-report-executive-edition]]).
7. **For each AI feature, build a kill switch that works inside 60 minutes.** Microsoft's success factor is one containment action within 60 minutes of declaring an incident, without waiting for root cause. Its three stages are the first hour (block known-bad inputs, filters, restrict access), the first 24 hours (widen to variants), and days to weeks (fix at the source). Treat allow-lists and block-lists as triage only ([[microsoft-incident-response-ai-systems]], `docs`).
8. **Add AI harm categories to your severity guide.** Add unsafe output, prompt injection, data exposure, and tool misuse next to confidentiality, integrity, and availability. Keep a watch period after each fix, with varied test inputs, because one test pass cannot show a non-deterministic system is fixed ([[microsoft-incident-response-ai-systems]]).
9. **Write and test an AI incident and recovery plan.** It says who can disable a feature, how to restore a known good model and prompt, and how to notify users. ETSI EN 304 223 lists a tested AI incident plan as a requirement ("shall") in its list of examples. The UK Code of Practice has the same rule at principle 6.5 ([[etsi-en-304-223-v2-1-1]], [[gov-code-practice-cyber-security-ai]], [[ncsc-guidelines-secure-ai-system-development]]).
10. **Log what you will need to investigate an agent.** The OpenAI enterprise paper lists the minimum: initiating principal, agent identity, task, tool action and destination, approvals, result, and correlation with existing telemetry ([[openai-agent-security-enterprise]]). Settle retention with privacy and legal staff before an incident ([[microsoft-incident-response-ai-systems]]).
11. **Use graduated responses for agents.** Cut write access and network first, then stop the run ([[microsoft-agents-newest-insiders-security-must-move-their]], `vendor-claim`). Consider decoy credentials that stop an agent when it reads them. Anthropic reports they would have stopped about 93 percent of sandbox escapes in its own test ([[anthropic-containing-ai-agents-honeytokens]], `vendor-measured`).
12. **Automate the first response step, with care.** Examples are isolating a host or revoking a token ([[google-evolving-role-red-team-era-agentic-security]], `vendor-claim`). NCSC warns that a wrong or aggressive automated response can cause outages or data loss worse than the attack ([[ncsc-why-cyber-defenders-need-be-ready-frontier]], `standard`).
13. **Run one tabletop a year with an AI scenario.** Use a novel harm type or an unclear root cause. Microsoft's page refers to NIST SP 800-61 Rev. 2 ([[microsoft-incident-response-ai-systems]]).
14. **Know your legal reporting duties.** If you sell in the EU, CRA reporting for actively exploited vulnerabilities and severe incidents started on 2026-09-11 ([[enisa-cra-single-reporting-platform-launched]]). ENISA also names a 24-hour incident notification target ([[enisa-s-view-cybersecurity-frontier-ai-era]]). The sources read do not give the CRA deadlines.
15. **Plan for your AI vendor's actions.** Vendors ban accounts that they find abusing their services. Add key revocation to your own runbook ([[openai-disrupting-malicious-uses-ai]], `advisory`).
16. **Review each incident in writing.** Anthropic's review of its evaluation incidents ends with four fixes: validate every internet path before a run, monitor logs in real time, state scope in the prompt, and harden vendor infrastructure ([[anthropic-investigating-three-incidents-cybersecurity-evaluations]]). Update your bug bar afterward ([[first-psirt-services-framework-1-1]]).

## Evidence

- **Standards and government guidance.** NCSC guidelines and posts, ENISA, ETSI EN 304 223 (V2.1.1, adopted 2025-12-08), and the UK code of practice ([[ncsc-guidelines-secure-ai-system-development]], [[enisa-s-view-cybersecurity-frontier-ai-era]], [[etsi-en-304-223-v2-1-1]], [[gov-code-practice-cyber-security-ai]]). They state requirements and recommendations. They cite little incident data. The ETSI standard cites none.
- **Advisories (`advisory`).** The PyPI token campaign post, the OpenAI threat-disruption reports, and Anthropic's three-incident review are first-hand incident accounts ([[pypi-token-exfiltration-campaign-github-actions-workflows]], [[openai-disrupting-malicious-uses-ai]], [[anthropic-investigating-three-incidents-cybersecurity-evaluations]]). Their timelines come from the reporter's own logs.
- **Advisories.** The Trivy timeline comes from Aqua's audit logs, and PyPI's timing numbers come from PyPI. Outsiders cannot check them ([[github-trivy-ecosystem-supply-chain-temporarily-compromised]], [[pypi-incident-report-litellm-telnyx-supply-chain-attacks]]).
- **Vendor measurements.** The M-Trends statistics come from Mandiant's own client investigations, with the method only partly shown ([[google-m-trends-2026-report-executive-edition]]).
- **Vendor claims.** GitHub's account of Shai-Hulud, and Microsoft's and OpenAI's agent guidance, cannot be checked from outside ([[github-strengthening-supply-chain-security-preparing-next-malware]]). The Microsoft AI IR page has no measurements or case data ([[microsoft-incident-response-ai-systems]]). Anthropic's triage platform reports false positives falling from about 1 in 3 alerts to 7 percent, but states it has not yet measured accuracy ([[anthropic-cybersecurity-triage-agents]], `vendor-claim`).
- **Gap.** No source measures whether the 60-minute target, a tabletop, or a kill switch reduces harm. No peer-reviewed paper on IR is in the wiki. The CISA agentic AI guidance and NIST AI-agent page were captured only in part, so they add no IR detail.

## Tools and standards

- Entities: [[github]], [[microsoft]], [[google]], [[anthropic]], [[openai]], [[openssf]], [[owasp]], [[nist]], [[cisa]], [[enisa]], [[ncsc-uk]], [[mitre-atlas]].
- Standards named in the sources: NIST SP 800-61 Rev. 2 (named by [[microsoft-incident-response-ai-systems]], not read directly), ETSI EN 304 223, the EU Cyber Resilience Act, OWASP SAMM, and S2C2F.
- Related practice pages: [[secrets-management]], [[agent-monitoring-and-audit-logging]], [[agent-permissions-and-approvals]], [[agent-identity-and-credentials]], [[ci-cd-security]], [[package-registry-security]], [[signing-and-provenance]].

## Related concepts

- [[coordinated-vulnerability-disclosure]] covers reports of bugs in code you ship.
- [[vulnerability-management]] covers patch speed and prioritization.
- [[software-supply-chain-security]] and [[dependency-management]] cover prevention of the compromises above.
- [[coding-agent-security]], [[agent-sandboxing]], and [[prompt-injection]] cover the AI incidents.
- [[ai-cyber-capability-and-misuse]] covers attacker use of AI.
- [[secure-development-lifecycle]] holds IR as a lifecycle activity.

## Contradictions / open questions

- **Automate the response, or hold it back?** NCSC warns that automated response can cause outages or data loss worse than the attack (2026-03-30) ([[ncsc-why-cyber-defenders-need-be-ready-frontier]]). Google recommends adding an automatic first action where a response step waits for a human ([[google-evolving-role-red-team-era-agentic-security]], 2026-08-13). ENISA says autonomous patching may be needed for critical services and sets a goal of single-digit-minute detection and response ([[enisa-s-view-cybersecurity-frontier-ai-era]], 2026-07). The sources give no rule for when automation is safe.
- **Speed targets.** Microsoft's success factor is a first containment action within 60 minutes ([[microsoft-incident-response-ai-systems]], 2026-11-09). ENISA names a single-digit-minute goal for detect and respond. They set targets for different things, and neither gives a measured baseline.
- **How much of the threat is AI?** Anthropic reports that the autonomous-attack operating model it first described in November 2025 has spread to every actor class it studied ([[anthropic-detecting-countering-misuse-ai-september-2026]], 2026-09-10). Mandiant reports that 2025 breaches did not result directly from AI and that most intrusions began with basic failures ([[google-m-trends-2026-report-executive-edition]], 2026). The periods differ.
- **Is a rotation after a leak enough?** The Trivy advisory says a rotation after the first disclosure on 2026-03-01 was not atomic and may have let the attacker keep access ([[github-trivy-ecosystem-supply-chain-temporarily-compromised]], 2026-03-21). OWASP's incident steps say to rotate and note that rewriting git history has costs, but they do not describe an atomic rotation ([[owasp-secrets-management-cheat-sheet]]).
- **Trivy advisory dates.** The source page dates the advisory 2026-03-21, but the advisory also describes events on 2026-03-22 and 2026-03-23 (the Docker Hub images). The advisory was probably edited after its first publication. Check the live advisory before you cite an exact timeline ([[github-trivy-ecosystem-supply-chain-temporarily-compromised]]).
- **Where do AI safeguard bypasses sit?** NCSC and AISI treat them like vulnerabilities (reportable, with a program). The FIRST CVSS FAQ says prompt injection and safety bypass are usually treated as configuration weaknesses, and that CVSS fits poorly when there is no measurable impact ([[ncsc-bugs-bypasses-adapting-vulnerability-disclosure-ai-safeguards]], [[first-common-vulnerability-scoring-system-v4-0]]).
- **Open:** CRA report deadlines, the content of the CISA and NSA agentic-AI guidance, and the NIST AI-agent work are not in the captured sources.

## Appears in

- [[anthropic-claude-mythos-preview-s-cybersecurity-capabilities]]
- [[anthropic-containing-ai-agents-honeytokens]]
- [[anthropic-cybersecurity-triage-agents]]
- [[anthropic-detecting-countering-misuse-ai-september-2026]]
- [[anthropic-disrupting-first-reported-ai-orchestrated-cyber-espionage]]
- [[anthropic-honeytokens]]
- [[anthropic-investigating-three-incidents-cybersecurity-evaluations]]
- [[anthropic-mapping-ai-enabled-cyber-threats]]
- [[anthropic-securing-ai-native-sdlc]]
- [[anthropic-updating-coordinated-vulnerability-disclosure-policy-timelin]]
- [[arxiv-cybersoceval-benchmarking-llms-capabilities-malware-analysis-thr]]
- [[cert-cc-vulnerability-disclosure-guidance]]
- [[enisa-cra-single-reporting-platform-launched]]
- [[enisa-s-view-cybersecurity-frontier-ai-era]]
- [[etsi-en-304-223-v2-1-1]]
- [[first-guidelines-practices-multi-party-vulnerability-coordination-disc]]
- [[first-psirt-services-framework-1-1]]
- [[github-disrupting-supply-chain-attacks-npm-github-actions]]
- [[github-secure-supply-chain-consumption-framework]]
- [[github-strengthening-supply-chain-security-preparing-next-malware]]
- [[github-trivy-ecosystem-supply-chain-temporarily-compromised]]
- [[google-evolving-role-red-team-era-agentic-security]]
- [[google-gtig-ai-threat-tracker-adversaries-leverage-ai]]
- [[google-gtig-ai-threat-tracker-agentic-threat-activity]]
- [[google-m-trends-2026-report-executive-edition]]
- [[microsoft-agents-newest-insiders-security-must-move-their]]
- [[microsoft-incident-response-ai-systems]]
- [[microsoft-note-this-month-s-patch-tuesday]]
- [[ncsc-guidelines-secure-ai-system-development]]
- [[ncsc-retaining-defensive-advantage-age-frontier-ai-cyber]]
- [[ncsc-s-vulnerability-disclosure-toolkit]]
- [[ncsc-why-cyber-defenders-need-be-ready-frontier]]
- [[openai-agent-approvals-security]]
- [[openai-agent-security-enterprise]]
- [[openai-disrupting-malicious-uses-ai-february-2026]]
- [[openai-disrupting-malicious-uses-ai-october-2025]]
- [[openai-disrupting-malicious-uses-ai]]
- [[openai-running-codex-safely]]
- [[openai-s-frontier-governance-framework]]
- [[openai-scaling-coordinated-response-critical-vulnerabilities]]
- [[openai-securing-persistent-agents-openclaw]]
- [[owasp-samm]]
- [[owasp-secrets-management-cheat-sheet]]
- [[owasp-top-10-ci-cd-security-risks]]
- [[owasp-vulnerability-disclosure-cheat-sheet]]
- [[project-zero-fix-bug-fix]]
- [[pypi-incident-report-litellm-telnyx-supply-chain-attacks]]
- [[pypi-token-exfiltration-campaign-github-actions-workflows]]
