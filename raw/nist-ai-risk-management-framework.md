# AI Risk Management Framework (project page; NIST AI RMF 1.0 and the 2.0 draft) — NIST (raw capture)

> Source: https://www.nist.gov/itl/ai-risk-management-framework
> Pages read: https://www.nist.gov/itl/ai-risk-management-framework (project page); https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.2400-101.ipd.pdf (44-page initial public draft; front matter, introduction, Part 1, security characteristic, and the Govern and Map tables read; Measure, Manage, and appendices skimmed); https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf (AI RMF 1.0, fetched but only skimmed because the draft supersedes it)
> Publisher: NIST (Information Technology Laboratory) · Date: living page; the draft is dated 2026-12-09
> Captured: 2026-12-16 via `python3 -I tools/fetch_text.py` (condensed).
> Note on wording: the fetched page and the draft say "SI" (Super Intelligence) wherever the 2023 framework said "AI". The draft's page 3 says that a 2026-09-29 Executive Order directed agencies to change "artificial intelligence" to "super intelligence". This capture keeps the source's wording and calls the documents "AI RMF 1.0" and "SI RMF 2.0 draft".

## Project page

- On 2026-12-09 NIST released the draft "Super Intelligence Risk Management Framework" 2.0 (SI RMF 2.0, NIST SP 2400-101 initial public draft). It is the first update to the 2023 AI RMF 1.0. It responds to the White House's July 2025 AI Action Plan and to community feedback. Public comment closes 2027-02-08 (send to siframework at nist.gov, subject "Public Comment on SI RMF 2.0 IPD"). NIST held a webinar on 2026-12-15.
- AI RMF 1.0 (NIST AI 100-1) was published in early 2023 under the National AI Initiative Act of 2020. It is voluntary. A Playbook, Roadmap, Crosswalk, and Perspectives accompany it; a resource center hosts them. NIST plans to revise these once the final version appears. A generative AI profile and a concept note for a critical-infrastructure profile exist.

## SI RMF 2.0 initial public draft (key content)

- Voluntary and flexible, adoptable in whole or in part. Updates to core functions, categories, and subcategories are meant to be backward compatible with mappings and profiles. The document says it was drafted with help from Google Gemini and reviewed by the authors.
- Part 1: framing risk (impacts and risks, risk tolerance, prioritization, integration with enterprise risk management, challenges); lifecycle and roles of actors (plan and design; collect and process data; build or use; deploy; operate and monitor); characteristics of trustworthy systems (valid and reliable; safe; secure and resilient; accountable and transparent; explainable and interpretable; privacy-enhanced; fair; accurate with systematic error managed).
- Risk definition: a function of the magnitude of harm and its likelihood. Terms: imminent risk, critical risk (low probability, irreversible harm), residual risk.
- Secure and resilient (3.3): a system is secure if it keeps confidentiality, integrity, and availability against unauthorized access and use (examples: data poisoning, theft of intellectual property through endpoints). Related guidance: NIST Cybersecurity Framework 2.0, NIST Risk Management Framework, NIST AI 100-2e2025 Adversarial Machine Learning Taxonomy, NIST SP 800-218A (secure software development for generative AI and dual-use foundation models). Resilience includes graceful degradation and resistance to adversarial use. The draft says agentic systems may use clear scope constraints, traceable logging, and permission controls (identity management, least privilege).
- Part 2, Core: four functions. GOVERN is cross-cutting. MAP, MEASURE, MANAGE follow.
  - GOVERN categories: 1 policies and processes (1.1 legal and regulatory; 1.2 trustworthy policies; 1.3 risk processes; 1.4 transparency and documentation; 1.5 monitoring and review; 1.6 inventory of systems; 1.7 decommissioning); 2 roles and responsibilities (including training and executive accountability); 3 workforce.
  - MAP 1: understand and document operating context (1.1 purpose, legal context, user expectations; 1.5 documented risk tolerances; 1.6 user requirements).
  - Draft Table 4 and 5 cover MEASURE and MANAGE (not read in detail).
- Appendices: actor tasks; how risks differ from traditional software risks; human interaction; attributes; profiles.
