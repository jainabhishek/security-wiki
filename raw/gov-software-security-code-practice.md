# Software Security Code of Practice — UK DSIT and DCMS, with the NCSC (raw capture)

> Source: https://www.gov.uk/government/publications/software-security-code-of-practice (full text: https://www.gov.uk/government/publications/software-security-code-of-practice/software-security-code-of-practice)
> Publisher: UK Department for Science, Innovation and Technology (DSIT) and DCMS, designed with the NCSC; co-sealed by the Canadian Centre for Cyber Security · Date: 2025-05-07 (page updated 2026-01-15)
> Captured: 2026-12-16 via `tools/fetch_text.py` (publication page and the HTML code text; condensed). Read in full. The separate NCSC implementation guidance (https://www.ncsc.gov.uk/collection/software-security-code-of-practice-implementation-guidance) was not captured.

## Status and background

- A voluntary code with 14 principles in 4 themes. Launched at CyberUK 2025 on 7 May 2025.
- Aim: cut the likelihood and impact of software supply chain attacks and software resilience incidents, which often come from avoidable weaknesses in development and maintenance, and from poor communication between vendors and customers.
- Built with the NCSC and industry and academic experts; public call for views May to August 2024; government response March 2025.
- Update log: 2025-11-28 added a link to a monitoring survey; 2026-01-15 added the Software Security Ambassadors Scheme (Cisco, Palo Alto Networks, Sage, Santander, NCC Group named).
- The Code says it reflects the US SSDF, the EU Cyber Resilience Act, and existing standards. The government plans a certification scheme and provides a self-assessment form based on NCSC "Principles Based Assurance" (Assurance Principles and Claims).

## Who it covers

- Software developers and distributors (ISVs, SaaS providers, vendors of goods with software): all principles.
- Resellers: principles 3 and 4 only (the text says "principles 3 to 4").
- Developers only (in-house software): principles 1 and 2, and 3 where in their remit.
- Open-source developers and maintainers are not the primary audience. The text says they carry no formal duty to their onward supply chain; risks in open-source code are for the end users and proprietary developers who use it.
- Primary audience: senior leaders. Each vendor appoints a Senior Responsible Owner (SRO) at top leadership level, accountable that the principles are met and that teams have resources.
- Customers can use the Code in procurement and contracts.

## The 14 principles (the SRO "shall gain assurance" that the organization achieves each)

**1. Secure design and development**
- 1.1 Follow an established secure development framework.
- 1.2 Understand the composition of the software and assess risks from taking in and maintaining third-party components through the lifecycle.
- 1.3 Have a clear process for testing software and updates before distribution.
- 1.4 Follow secure by design and secure by default principles throughout the lifecycle.

**2. Build environment security**
- 2.1 Protect the build environment against unauthorised access.
- 2.2 Control and log changes to the build environment.

**3. Secure deployment and maintenance**
- 3.1 Distribute software securely to customers.
- 3.2 Implement and publish an effective vulnerability disclosure process.
- 3.3 Have processes and documents to detect, prioritise, and manage vulnerabilities in software components proactively.
- 3.4 Report vulnerabilities to relevant parties where appropriate.
- 3.5 Provide timely security updates, patches, and notifications to customers.

**4. Communication with customers**
- 4.1 Tell customers the level of support and maintenance for the software.
- 4.2 Give customers at least 1 year's notice before the software is no longer supported or maintained.
- 4.3 Make information on notable incidents that may significantly affect customers available to them.

## Glossary points worth keeping

- "Secure development framework" must at minimum cover: threat modelling, secure coding practices, requirements capture, governance and roles, test strategy, data management, configuration management.
- "Build environment": where software is compiled, built, and packaged; should be logically or physically separate from areas where code is written and tested.
- "Shall" marks a requirement.
- "Vulnerability disclosure process": a way for people to report vulnerabilities safely and accessibly, backed by a policy for internal handling.
- "Incident" covers malicious attacks and accidental disruption from vulnerabilities in software or updates.
- Skills: senior leaders must make sure staff have skills and resources, including secure coding standards training.
