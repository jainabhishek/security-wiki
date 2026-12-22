# Threat Modeling Cheat Sheet — OWASP Cheat Sheet Series (raw capture)

> Source: https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html
> Publisher: OWASP Cheat Sheet Series · Date: living page
> Captured: 2026-12-16 via `tools/fetch_text.py` (condensed paraphrase). Read in full.

## Introduction and overview
- Threat modeling is a structured, repeatable process that models a system from a security view, finds threats, and decides responses. It takes an adversarial view.
- Do it early (design phase), keep the model updated with the system, and make it a normal SDLC step.
- Four questions from the Threat Modeling Manifesto: What are we working on? What can go wrong? What are we going to do about it? Did we do a good enough job?
- Benefits: find risks early (built in, not bolted on); more security awareness; better visibility of the target of evaluation (data flows, trust boundaries).
- No universal standard exists. The sheet uses four steps: application decomposition, threat identification and ranking, mitigations, review and validation. PASTA and OCTAVE align less well.

## System modeling
- Data flow diagrams (DFDs) are the most common model. Show trust boundaries, data flows, data stores, processes, and external entities. Keep them where the team can update them. Use a high-level view plus detail diagrams for complex systems.
- Brainstorming is an alternative or addition: engages all participants, unifies terms, finds key processes fast, suits non-technical participants. Combine with formal models.
- Cloud threat modeling: STRIDE and DFDs need adaptation. Account for shared responsibility, managed services and APIs, multi-tenancy and identity federation, dynamic infrastructure (IaC, serverless, containers), virtual networks, IAM roles, storage buckets, and data residency.

## Threat identification (STRIDE)
| Threat | Violates | Example |
|---|---|---|
| Spoofing | Authentication | stolen auth token used to impersonate a user |
| Tampering | Integrity | unintended database updates through the app |
| Repudiation | Accounting | attacker edits logs to hide actions |
| Information Disclosure | Confidentiality | extracting user account data from a database |
| Denial of Service | Availability | lock a user out with many failed logins |
| Elevation of Privileges | Authorization | tamper with a JWT to change role |
- Rank threats by likelihood times impact, but both are hard to estimate, and the product ignores fix effort.

## Choosing a technique
- Start with STRIDE for a technical design. Methods focus on different concerns and can combine (SEI summary).
- Security threats in a design: STRIDE. High-value attacker goal or multi-step attack: attack trees. Abuse of a workflow or business rule: misuse or abuse cases. Privacy: LINDDUN (Linking, Identifying, Non-repudiation, Detecting, Data disclosure, Unawareness and Unintervenability, Non-compliance). Business-impact application threats: PASTA. Organization-wide risk to critical assets: OCTAVE. Many teams: VAST.
- Do not add techniques only to look thorough. State why each fits and record gaps.

## Responses (Adam Shostack)
- Mitigate, Eliminate (remove the feature), Transfer (contractual or financial; does not reduce likelihood or harm, so record who owns residual risk), Accept.
- Document each response, turn mitigations into security requirements, record why residual risk is accepted, and keep decisions current. Cites NIST SP 800-218 practice PW.1.2.

## Review and validation
- All stakeholders review, not only developers or security. Check: DFD accuracy, threats complete, response agreed per threat, mitigations reduce risk enough, model documented with access for those who need it, mitigations testable and measurable.

## Team challenges
- Challenges: low security knowledge, complexity and time cost, weak communication between teams.
- Fixes: invite security staff to sessions, regular training, tools that simplify and automate, treat it as part of the SDLC, regular review sessions and cross-team workshops.
