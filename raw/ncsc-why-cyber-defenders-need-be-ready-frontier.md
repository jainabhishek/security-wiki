# Why cyber defenders need to be ready for frontier AI — UK NCSC (raw capture)

> Source: https://www.ncsc.gov.uk/blogs/why-cyber-defenders-need-to-be-ready-for-frontier-ai
> Publisher: UK National Cyber Security Centre (blog) · Date: 2026-03-30
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200, whole page read). Condensed paraphrase.

Authors: Paul J (Technical Director for Cyber AI Research, NCSC) and Alan Steer (cyber security researcher, AI Security Institute, DSIT). Subtitle: understanding the threats and staying ahead of the adversary.

## Introduction

- Frontier AI models already help with specific steps of cyber operations, such as finding zero-days in widely used software and solving cryptographic challenges. They change the cost, speed, and scale of operations for attackers and defenders.
- The AI Security Institute (AISI) reports a faster rise in model cyber skill than many expected. On some tasks, models already beat a skilled practitioner at lower cost.
- NCSC advice: assume some attackers already have capable AI tools. Defenders should use the same tools to gain advantage.
- Glossary: "frontier AI models" are the most capable models at a given time. Distillation can move their skills into smaller, cheaper, or open-weight models. "AI systems" are models combined with tools, workflows, and human oversight.

## How offensive cyber capability is evolving

- Safeguards from responsible developers can be bypassed. In open-weight models they can be removed or absent. The post cites threat reports from Anthropic (first reported AI-orchestrated espionage campaign), Google (adversarial misuse of generative AI), and OpenAI (disrupting malicious uses of AI, June 2025).
- AISI study (arXiv 2603.11214): 7 frontier models released before March 2026, tested in 2 simulated environments (an enterprise network and an industrial control system), run autonomously.
- 32-step enterprise network attack, estimated at about 14 hours for a human expert. Best model: Claude Opus 4.6 (released February 2026).
  - With extended processing time: average 15.6 steps, about 6 of the 14 expert hours.
  - Without extended processing time: average 9.8 steps, up from fewer than 2 steps 18 months earlier.
  - Best single run: 22 of 32 steps. As of March 2026 no public model finished the scenario end to end.
- Industrial control system scenario: results far lower. The newest models made the first consistent progress, and sometimes found paths the designers did not expect.
- NCSC summary: in 18 months the best models went from almost no progress to over half the enterprise scenario. A full attempt costs about 65 GBP at current prices.
- Drivers: the capability ceiling rises with each model generation (nearly 6 times more steps than 18 months before). Running attacks gets cheaper, because more processing time improves results with no extra attacker skill. The limit is increasingly funding, not expertise.
- Limits of models released before March 2026: they ran out of allotted processing time while still making progress; they have knowledge gaps in reverse engineering, cryptography, and malware development; they lose context over long operations; results vary between runs. NCSC says these are not permanent barriers and the tests used no specialist tools or human help, so they likely understate skill.
- Near-term defender advantage: activity of those models creates noticeable alerts and is fairly easy to detect, but only where monitoring and response exist.

## How frontier AI may strengthen defence (three "top bets")

1. Reduce the attack surface (hardening). AI-enabled testing tools can scan continuously, find vulnerabilities and misconfigurations, test exploitability, and map attack paths. Most tools find problems and do not fix them. Early systems patch automatically. Named examples: DARPA AIxCC, Google CodeMender, OpenAI Codex Security. Use in critical systems stays hard.
2. Improve detection and investigation. Alert triage, log pattern analysis, summary reports. Future systems may keep more context, raise logging, start investigations, and deploy deception such as honeypots. Risks: over-reliance on automated judgement and reduced transparency.
3. Automate mitigation and response. Examples: block traffic, quarantine processes, revoke access. This can cut time to containment. NCSC warns that wrong or aggressive responses can cause outages or data loss, in some cases worse than the attack.

## Retaining the defender advantage

- Defenders share insight across the globe and can shape their own environment. AI can use this at scale: correlate signals, learn intended behavior, separate threats from benign activity.
- The advantage is not guaranteed. Weak baseline security degrades defensive data.
- AI security tools add dependencies and failure modes. NCSC says to design and deploy them securely under the UK Government's Code of Practice for the security of AI, and to treat them as part of the attack surface.
- Baseline controls matter most, because AI speeds attacks on soft targets: accurate asset inventories, robust access controls, secure configuration, comprehensive logging. Cyber Essentials is the pointer. NCSC will update its "Intelligent security tools" guidance.
- Related NCSC items listed on the page (dates shown on the page): 2026-12-01 blog on a step change in AI offensive capability; 2026-11-24 blog on agentic cyber attacks; 2026-11-03 news that UK critical infrastructure faces AI-powered attacks within two years.
