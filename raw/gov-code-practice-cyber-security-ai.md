# Code of Practice for the Cyber Security of AI — UK DSIT / NCSC (raw capture)

> Source: https://www.gov.uk/government/publications/ai-cyber-security-code-of-practice
> Pages read: https://www.gov.uk/government/publications/ai-cyber-security-code-of-practice (landing page); https://www.gov.uk/government/publications/ai-cyber-security-code-of-practice/code-of-practice-for-the-cyber-security-of-ai (full Code, HTML). The 50-page implementation guide PDF was not read.
> Publisher: UK Department for Science, Innovation and Technology (DSIT) with NCSC · Date: 2025-01-31 (Crown copyright 2025, Open Government Licence v3.0)
> Captured: 2026-12-16 via `python3 -I tools/fetch_text.py` (two pages, condensed).

## Landing page

- Voluntary baseline cyber security principles for AI systems and the organizations that build and deploy them. Updated after a call for views held 15 May to 9 August 2024 (80% of respondents backed the intervention; support for each principle ranged from 83% to 90%).
- DSIT commissioned an implementation guide from John Sotiropoulos (Kainos; co-lead of the OWASP Top 10 for LLM Applications), reviewed by DSIT and NCSC.
- DSIT, with NCSC, will submit the Code and guide to ETSI as the basis for a global standard (TS 104 223) and guide (TR 104 128). The UK will update both to match the ETSI documents.

## Introduction and scope

- The Code is the first part of a two-part intervention, and an addendum to the Software Code of Practice. It builds on NCSC's Guidelines for Secure AI Development (November 2023, endorsed by 19 international partners).
- It says AI differs from ordinary software: data poisoning, model obfuscation, indirect prompt injection, data-management differences.
- Scope: AI systems with deep neural networks, including generative AI. Not for research-only systems that will not be deployed. Five lifecycle phases: secure design, secure development, secure deployment, secure maintenance, secure end of life.
- Stakeholders: Developers (create or adapt a model or system, open source included); System Operators (embed or deploy it); Data Custodians (control data permissions and integrity); End-users; Affected entities. A company that only uses third-party AI is likely a System Operator.
- "Shall" means a requirement; "should" a recommendation; "may" a possibility.

## The 13 principles (key provisions)

Secure design
1. Raise awareness: AI security content in training, role-specific; developers trained in secure coding for AI.
2. Design for security as well as function: assess and document AI security risks before building (2.1); withstand adversarial attacks, unexpected inputs, failure (2.2); audit trail of models, datasets, prompts (2.3); due diligence on external components and providers (2.4, 2.7); least-privilege permissions for the AI system on other systems, risk assessed (2.6).
3. Evaluate threats and manage risks: threat modelling that covers data poisoning, model inversion, membership inference (3.1); review risks whenever a setting or configuration option changes (3.1.1); manage risk from unused functions such as an unneeded modality (3.1.2); pass unresolved threats to operators and end-users (3.2).
4. Enable human responsibility: keep human oversight capability (4.1); make outputs easy to assess (4.2); build and verify technical measures where oversight is a risk control (4.3).

Secure development
5. Identify, track, protect assets: inventory with interdependencies (5.1); track, authenticate, version-control assets (5.2); disaster recovery plans that cover AI attacks and a restorable known good state (5.3); protect training and test data from unauthorized access (5.4); sanitize data and inputs, again when models are revised from feedback (5.4.1).
6. Secure infrastructure: access control for APIs, models, data, pipelines (6.1); rate limits on model access to blunt reverse engineering and fast poisoning (6.2); dedicated development and tuning environments with separation and least privilege (6.3); publish a vulnerability disclosure policy (6.4); create, test, and maintain an AI incident management plan and a recovery plan (6.5).
7. Secure the supply chain: follow secure software supply chain processes (7.1); justify use of undocumented or unsecured models in writing and add mitigations (7.2); re-run evaluations on released models (7.3); tell end-users before models update (7.4). SBOM is cited.
8. Document data, models, prompts: audit trail of design and maintenance (8.1); training data sources, scope, limits, guardrails, retention (8.1.1); release cryptographic hashes for model components (8.1.2); for public training data record the source (for example the URL) and the date and time obtained, so a poisoning report can be traced (8.2); audit log of system prompt and configuration changes (8.3).
9. Testing and evaluation: security assessment before release (9.1); operator testing before deployment (9.2); independent security testers (9.2.1); share findings (9.3); evaluate outputs for leaks of non-public model or training data (9.4).

Secure deployment
10. Communicate with end-users and affected entities: tell users where and how their data is used, stored, and reviewed (10.1); give usage guidance, limits, and failure modes (10.2); inform of security updates (10.2.2); support users during incidents (10.3).

Secure maintenance
11. Updates, patches, mitigations: provide patches and notify operators (11.1); contingency plans when updates are not possible (11.1.1); treat major updates like a new model with new security testing (11.2); offer preview and versioned APIs (11.3).
12. Monitor behavior: log system and user actions (12.1); analyze logs for drift, poisoning, anomalies (12.2); monitor internal states and performance over time (12.3, 12.4).

Secure end of life
13. Disposal: when transferring or decommissioning training data or a model, involve Data Custodians and securely dispose of or delete data and configuration (13.1, 13.2).

An Annex A glossary defines terms such as adversarial attack, data poisoning, guardrails, inference attack.
