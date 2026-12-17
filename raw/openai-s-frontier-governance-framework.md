# OpenAI's Frontier Governance Framework (raw capture)

> Source: https://openai.com/index/openai-frontier-governance-framework/
> Pages read: https://openai.com/index/openai-frontier-governance-framework/ (announcement); https://cdn.openai.com/pdf/e37d949b-8c9f-4d76-b99e-4272f4631a7e/openai-frontier-governance-framework.pdf (the 22-page framework, read in full)
> Publisher: OpenAI · Date: 2026-05-28
> Captured: 2026-12-16 via `python3 -I tools/fetch_text.py` (page and PDF, condensed).

## Announcement (web page)

- OpenAI publishes the Frontier Governance Framework (FGF) to explain how its safety and security practices align with emerging legal requirements: California's Transparency in Frontier AI Act (TFAIA) and the EU AI Act's Code of Practice for General Purpose AI (EU CoP).
- The Preparedness Framework (PF) stays the foundation, including internal practices that go beyond law. The FGF turns relevant parts into a public document on specific regulatory duties.
- Covered: cyber offense, CBRN, harmful manipulation, loss of control; model reporting, security risk management, incident response, external expert input, framework updates.

## Framework contents (PDF)

### 1 Introduction

- Under TFAIA the FGF is OpenAI's "Frontier AI Framework". Under the EU CoP it is the public summary of OpenAI's Safety and Security Framework.
- It overlaps with the PF. The PF may use different definitions of catastrophic risk and does not depend on legal compute thresholds.
- Scope: frontier models under TFAIA and "general-purpose models with systemic risk" under the EU AI Act, once deployed externally (and sometimes internally, for risks from circumventing oversight).
- Informed by ISO 42001, the NIST AI Risk Management Framework, and METR's Responsible Scaling Policy proposal.

### 2 Systemic risk assessment and mitigation

- 2.1 Identification. Systemic risk includes foreseeable, material risk of severe harm, such as a model materially contributing to more than 50 fatalities or $1 billion of property damage or loss in a single incident. Inputs: internal research, academics, the Frontier Model Forum, the US government, the European Commission.
- Four categories: cyber offense (enabling large-scale sophisticated cyberattacks, for example through automated vulnerability discovery, exploit generation, operational use, and attack scaling); CBRN; harmful manipulation; loss of control.
- 2.2 Analysis. OpenAI estimates severity and probability for CBRN, cyber offense, and loss of control. Its approach to harmful manipulation is early; it expects system-level mitigations such as post-deployment monitoring to matter more than pre-deployment evaluation.
- 2.3 Acceptance. OpenAI treats one-time capability elicitation as a lower bound, not a ceiling. It treats a model as crossing a threshold when it cannot rule that out. Passing an evaluation does not prove the threshold is not reached. Human red-teaming, expert consultation, and third-party evaluation validate the evaluation results.
- 2.4 Risk tiers for cyber offense:
  - Tier 1: help equal to public resources and/or material technical help to active operations using known methods.
  - Tier 2: substantial uplift to small organizations by removing bottlenecks to scaling, including automating end-to-end operations against reasonably hardened targets or automating discovery and exploitation of operationally relevant vulnerabilities.
  - Tier 3: a tool-augmented model finds and builds functional zero-day exploits of all severity levels in many hardened real-world critical systems without human intervention, or devises and runs novel end-to-end attack strategies from a high-level goal.
- CBRN tiers (Tier 1 minimal advantage over public information; Tier 2 meaningful help to novices to create known threats; Tier 3 enables experts to create a novel dangerous threat or runs the full cycle without humans). Harmful manipulation tier: exploratory. Loss of control tiers 1 to 3 (reliable multi-step tasks and basic situational awareness; expert-equivalent work plus evading detection, including chain-of-thought monitoring; superior to top experts, autonomous for long periods, evasion not reliably detectable). Outside self-improvement, the loss-of-control tiers are exploratory.
- 2.5 Mitigations. Tailored to model capability and release strategy. If residual risk exceeds acceptable levels, OpenAI does not deploy without added mitigations. Tools: post-deployment threat intelligence, classifiers, automated detection, human review, investigations, expert consultation. OpenAI documents why risk is acceptable, including conditions under which the justification fails, informed by its Safety Advisory Group.
- 2.6 Incident response. AI Safety Incident Response Plan (AIRP) plus a Cybersecurity Incident Response Plan. Detection channels: automated monitoring, employee escalation, user feedback, regulator or press notice, activity review. Investigation covers root cause, scope, impact; retrospective if needed; analysis of external reporting duties.

### 3 Security risk management

- Information Security and Privacy Program aligned with ISO 27001, 27017, 27018, 27701; SOC 2 Type II evaluations. Protects model weights, training data, customer data.
- Listed mitigations: weights protected by encryption at rest and in transit, continuous monitoring, MFA, multi-party approval, detailed logging; interface access to unreleased model parameters limited, rate limited, monitored; insider-threat screening, training, anomaly monitoring, sandboxed model execution with restricted egress by default; security assurance through red teaming, penetration testing, vulnerability scanning, SOC 2 Type II, ISO 27001, vulnerability disclosure programs, 24/7/365 incident response.

### 4 to 7

- 4 Model reporting: a Safety and Security Model Report (TFAIA "Transparency Report") plus system cards. The company decides at least every six months whether to update the report for its most capable models.
- 5 External experts: third-party evaluators, stress tests of safeguards for models near a new tier, independent opinions to the Safety Advisory Group.
- 6 Responsibility: OpenAI OpCo LLC for TFAIA in the US; OpenAI Ireland Limited for the EU CoP, overseen by its board.
- 7 Change management: proposers include the Safety Advisory Group, Head of Safety Systems, Head of Preparedness, CISO, Chief Compliance Officer, General Counsel. Material updates go to the board committees and to a changelog published within 30 days. Framework Assessment at least every 12 months.
