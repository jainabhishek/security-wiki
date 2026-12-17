# OWASP SAMM (Software Assurance Maturity Model) — OWASP (raw capture)

> Source: https://owaspsamm.org/
> Publisher: OWASP · Date: living site, read 2026-12-16
> Pages read: https://owaspsamm.org/ ; https://owaspsamm.org/model/ ; .../model/governance/ ; .../model/design/ ; .../model/implementation/ ; .../model/verification/ ; .../model/operations/ ; https://owaspsamm.org/blog/owasp-samm-in-the-age-of-ai-and-software-development/ . The practice and activity pages (levels, streams, questions) did not load as text, so this capture holds only the structure.
> Captured: 2026-12-16 via `tools/fetch_text.py` (condensed paraphrase).

## Structure of the model

- SAMM defines five business functions and fifteen security practices (three per function) to assess and improve an organization's software security posture.
  - Governance: Strategy and Metrics; Policy and Compliance; Education and Guidance. Covers how the organization manages software development overall, across groups and at business level.
  - Design: Threat Assessment; Security Requirements; Secure Architecture. Covers requirements, high-level architecture, and detailed design.
  - Implementation: Secure Build; Secure Deployment; Defect Management. Has the most effect on developers' daily work. Joint goal: ship reliably working software with few defects.
  - Verification: Architecture Assessment; Requirements-driven Testing; Security Testing. Covers how artifacts are checked: testing, review, and evaluation.
  - Operations: Incident Management; Environment Management; Operational Management. Keeps confidentiality, integrity, and availability over the application's operating life.
- History: Pravir Chandra wrote the original model in 2009. Version 2.0 (2020) addressed limits of the original, using input from summits in Europe and the US. It added the Implementation function for DevOps and Agile work. A PDF of SAMM v2 exists.
- Site tools: Getting Started, Assessment (measure current posture across all functions), Benchmark (compare with peers and track progress), and a free SAMM Fundamentals course. Blog posts include "CRA Compliance with OWASP SAMM" (2026-02-27) and a January 2026 post on the SAMM podcast about AI.

## Blog: OWASP SAMM in the Age of AI and Software Development (2026-10-14, SAMM Project Team)

- The team says AI integration in software development ranges from none to almost fully automated, and no consensus exists on an "AI-native SDLC".
- SAMM is an abstract model meant to apply to waterfall, agile, and other methods and to many software types. The team says teams stay "responsible and liable" for AI-written results.
- The team says many new AI development models cover a narrower space than SAMM, reduce design work, and ignore governance and operations. It warns against measuring progress by lines of code.
- Plans: update some SAMM questions and quality criteria so they read correctly when AI does the work, and publish AI guidance, a "translation layer" from SAMM's abstract language to AI-centric development.
- Stance: stable is not stale. A maturity model should not change weekly. The team compares this with the OWASP Top 10 updating every 3 to 4 years.
