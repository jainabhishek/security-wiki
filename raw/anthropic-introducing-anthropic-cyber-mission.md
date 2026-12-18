# Introducing the Anthropic Cyber Mission — Anthropic (raw capture)

> Source: https://www.anthropic.com/news/anthropic-cyber-mission
> Publisher: Anthropic · Date: 2026-10-08
> Captured: 2026-12-16 via `python3 -I tools/fetch_text.py` (condensed). Partner quotes are summarized.

Category: Security. Topics: cybersecurity, open source, partnerships, national security.

## What it is

- The Anthropic Cyber Mission is a long-term effort to support defenders with tools, research, and resources. It starts in two areas: critical infrastructure and open-source software.
- Critical Infrastructure Defense Program (CIDP): brings frontier Claude models, on-site engineers, and threat research to the providers that defend operational technology (OT).
- OSS Scanner: gives open-source projects regular security scans from Anthropic's strongest models, for free. (README captured separately as S233.)
- Reason given: models can be misused to exploit vulnerabilities, and state-sponsored adversaries hold footholds in critical systems. Defenders of critical infrastructure and open source have security experience but face severe resource shortages.
- Lesson from Project Glasswing: partners found many vulnerabilities, but Anthropic says it has not yet achieved a sufficient reduction in cyber risk. Finding bugs is easier than ever. Verifying, prioritizing, and fixing them stays hard.
- Earlier that week, Anthropic merged Project Glasswing into an expanded Cyber Verification Program, which gives more defenders access to its most capable models.

## Critical infrastructure

- OT (power grids, water utilities, factories, transport) uses controllers and software built to last decades. It often cannot be taken offline to patch, so known vulnerabilities stay open for years. The equipment is proprietary and a mistake can stop a plant. Operators rely on a small set of trusted providers.
- CIDP founding partners: Accenture, Booz Allen, CrowdStrike, Deloitte, Dragos, Hitachi, Insane Cyber, Nozomi Networks, Palo Alto Networks, PwC, Rockwell Automation.
- Several partners already work with Claude to fix vulnerabilities and help customers do the same. The first step is a small cohort, to learn which strategies work.
- In June 2026 Anthropic launched a $15M cyber defense program for state, local, tribal, and territorial governments. Since then it has offered models and technical support to more than half of all US states and some large public critical-infrastructure operators, for code scanning and patching, incident response, and red teaming.
- Security vendors, integrators, and equipment makers can register interest in CIDP.

## Open-source software

- Under Project Glasswing, Anthropic scanned hundreds of widely used open-source projects, had humans triage many findings, and reported privately through its coordinated vulnerability disclosure process.
- Some maintainers who can triage at scale asked for everything the models found, reviewed or not. Anthropic answered with OSS Scanner, an opt-in service inspired by Google's OSS-Fuzz.
- Each report has a proof of concept, an explanation, and a suggested fix where available. Reports are model-generated and sent without human review, so some will hold errors such as a wrong severity rating. Anthropic says it expects a true-positive rate above 90% and will work to improve it and fix quality.
- OSS Scanner suits projects that can keep up with findings. For others, Anthropic keeps sharing human-verified disclosures under its CVD policy.
- Planned next steps: get findings to maintainers faster; automate triage and patching for projects that want it; research secure architectures and coding practices, including hardening or rewriting code.
- Funding: Anthropic funded the Python Software Foundation, Alpha-Omega and OpenSSF (through the Linux Foundation), and the Apache Software Foundation. It supports Akrites and Gold Eagle, which collect and coordinate vulnerability reports from many sources so maintainers are not overwhelmed. The Defender Advantage Fund (0xDAF), launched in August 2026, funds pilots and keeps OSS Scanner free.
- Maintainers can apply for Claude for Open Source (free Claude Max subscriptions) and the Cyber Verification Program.

## Why now

- Anthropic says highly cyber-capable models are available to attackers now, while defensive tools have not reached enough defenders. It names OSS Scanner, the Cyber Verification Program, partner products, and Claude Security.
- Forecast: in two years AI will favor defense (catch bugs before they ship, write secure software from scratch, defend systems with models). The near term may differ. The cost of exploiting vulnerabilities has dropped, while verifying, disclosing, and fixing is slow and relies on people. In Glasswing, months often passed between find and fix. For OT, a fix may wait until it is safe to apply to running machinery, in rare cases for decades.
- Success means critical infrastructure keeps running under capable attack, with fewer exploitable paths and faster recovery.

## Next steps

- Bring CIDP to more partners and sectors, and share what did not work. Expand open-source and supply chain work. Share research, tools, and resources.
- Core maintainers can enroll in OSS Scanner. Security teams of any size can apply to the Cyber Verification Program.
