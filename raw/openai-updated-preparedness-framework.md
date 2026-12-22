# Our updated Preparedness Framework (Version 2) — OpenAI (raw capture)

> Source: https://openai.com/index/updating-our-preparedness-framework/
> Pages read: https://openai.com/index/updating-our-preparedness-framework/ (announcement); https://cdn.openai.com/pdf/18a02b5d-6b67-4cec-ab64-68cdfbddebcd/preparedness-framework-v2.pdf (22 pages; sections 1 to 5 and Appendix C.1 to C.2 read in full, Appendix B and C.3 skimmed)
> Publisher: OpenAI · Date: 2025-04-15 (Version 2, last updated 15 April 2025)
> Captured: 2026-12-16 via `python3 -I tools/fetch_text.py` (page and PDF, condensed).

## Announcement

- OpenAI updates the Preparedness Framework, its process for tracking and preparing for capabilities that could cause severe harm. Changes: sharper focus on key risks, stronger meaning for "sufficiently minimize", clearer rules for evaluating, governing, and disclosing safeguards.
- Five criteria for a Tracked Category: the risk is plausible, measurable, severe, net new, and instantaneous or irremediable.
- Tracked Categories: Biological and Chemical, Cybersecurity, AI Self-improvement.
- Research Categories: Long-range Autonomy, Sandbagging, Autonomous Replication and Adaptation, Undermining Safeguards, Nuclear and Radiological.
- Persuasion handled outside the framework (Model Spec, usage restrictions, misuse investigations).
- Two capability levels: High (amplifies existing pathways to severe harm) and Critical (new, unprecedented pathways). High needs safeguards before deployment. Critical needs safeguards during development too.
- Safety Advisory Group (SAG): cross-functional internal group that reviews safeguards and makes recommendations to OpenAI Leadership.
- Scalable automated evaluations support faster release cadence; expert "deep dives" check them.
- Capabilities Reports (formerly "Preparedness Scorecard") and new Safeguards Reports.
- Marginal-risk clause: OpenAI may adjust requirements if another developer releases a high-risk system without comparable safeguards, but only after confirming, acknowledging publicly, and keeping safeguards more protective.

## Framework (PDF) key content

- "Severe harm" means death or grave injury of thousands of people or hundreds of billions of dollars of economic damage.
- Process: decide where to focus; measure capabilities; safeguard against severe harm; build trust. The board's Safety and Security Committee oversees SAG decisions.
- Why update: stronger models need planning; frequent deployments need scalable evaluations; many labs; more field experience. The framework notes its Capabilities and Safeguards Reports parallel Anthropic's updated RSP, and that its criteria drew in part on Meta's Frontier AI Framework.
- Cybersecurity category (Table 1):
  - High: the model removes bottlenecks to scaling cyber operations, by automating end-to-end operations against reasonably hardened targets, or by automating discovery and exploitation of operationally relevant vulnerabilities. Risk: upsets the offense-defense balance by automating and scaling existing attacks. Safeguards: High-standard security controls (Appendix C.3); misuse safeguards for external deployment (C.1); misalignment safeguards for large-scale internal deployment (C.2); help build cyberdefense policies and tools.
  - Critical: a tool-augmented model finds and develops functional zero-day exploits of all severity levels in many hardened real-world critical systems without human intervention, or devises and runs novel end-to-end attack strategies from a high-level goal. Response: halt further development until Critical-standard safeguards and security controls exist.
  - Linked risk: with Long-range Autonomy, models that bypass technical safeguards such as sandboxing or monitoring could undermine OpenAI's ability to track other risks.
- AI Self-improvement: High = impact like giving every researcher a mid-career research engineer assistant (2024 baseline). Critical = recursive self-improvement (superhuman research agent, or a generational improvement in one fifth of the 2024 wall-clock time, sustained for months).
- Biological and Chemical: High = meaningful counterfactual help to novices (baseline: 2021 tools) to make known threats. Critical = enable experts to make a novel threat (like a CDC Class A agent) or run the full cycle without humans.
- Evaluation approach: approximate the full capability a threat actor could extract: top system settings, a model variant with negligible safety refusals, best scaffolds. Any one-time elicitation is a lower bound. Scalable Evaluations have "indicative thresholds"; Deep Dives add human red-teaming, expert consultation, third-party evaluation.
- Scope: every frontier model deployed externally; significant internal agentic systems; significant deployment changes (fine-tuning, releasing weights).
- Safeguard selection: identify plausible ways the harm occurs; pick safeguards; define efficacy measures and thresholds. Two threat sources: a malicious user, and a misaligned model.
- Safeguards Report contents: ways harm can occur mapped to security controls and safeguards; efficacy details; residual risk; limitations. SAG outcomes: recommend deployment; request more evaluation; or find safeguards insufficient and recommend alternatives.
- Safeguard claims against malicious users: Robustness (refusal training, unlearning or data filtering, activation steering, jailbreak robustness; assessed by red-teaming, jailbreak bounties, jailbreak prevalence); Usage Monitoring (auxiliary classifiers, automatic blocking, human review, account bans, law-enforcement channels; assessed by red-teaming of monitors, enforcement SLAs, time to patch a known jailbreak); Trust-based Access (iterated deployment, KYC and identity verification, bespoke usage policies, rate limits, fine-tuning and weight access rules).
- Safeguard claims against a misaligned model: Lack of Autonomous Capability; Value Alignment; Instruction Alignment; Reliable and Robust System Oversight; System Architecture (no output channels or persistence, through containerization and restricted permissions).
- At the time of writing OpenAI states it has no model at Critical capability.
