# CAPEC, Common Attack Pattern Enumeration and Classification — MITRE (raw capture)

> Source: https://capec.mitre.org/
> Publisher: MITRE · Date: home page last reviewed 2023-07-06; catalog shown is List Version 3.9
> Captured: 2026-12-16 via `tools/fetch_text.py` (condensed paraphrase).
> Pages read: https://capec.mitre.org/ ; https://capec.mitre.org/about/index.html ; https://capec.mitre.org/about/new_to_capec.html ; https://capec.mitre.org/data/definitions/1000.html (the "Mechanisms of Attack" view; only the category structure was read, the page is very large)

## Purpose
- CAPEC is a public catalog of attack patterns. An attack pattern describes the common attributes and approaches an adversary uses to exploit known weaknesses. Patterns come from analysis of real exploits and borrow the idea of design patterns, used destructively.
- Each pattern records how part of an attack is designed and run, and how to reduce its effect. Users: analysts, developers, testers, educators.
- Home page: "Total Attack Patterns: 559". Latest list named: Version 3.9.
- Well-known entries: HTTP Response Splitting (CAPEC-34), Session Fixation (CAPEC-61), Cross Site Request Forgery (CAPEC-62), SQL Injection (CAPEC-66), Cross-Site Scripting (CAPEC-63).

## Relation to other MITRE corpora
- A CAPEC pattern is typically a way to exploit a CWE weakness. Entries relate to CWE and CVE. ATT&CK is a separate corpus (a guide page explains the difference).
- Most entries have an "execution flow": explore, experiment, exploit steps for the adversary.

## Structure of the "Mechanisms of Attack" view (ID 1000)
- Levels: category (groups by effect or intent, not an actionable attack) > meta attack pattern (abstract technique, useful for architecture-level threat modeling) > standard > detailed patterns.
- Nine top-level categories:
  - 118 Collect and Analyze Information
  - 152 Inject Unexpected Items
  - 156 Engage in Deceptive Interactions
  - 172 Manipulate Timing and State
  - 210 Abuse Existing Functionality
  - 223 Employ Probabilistic Techniques
  - 225 Subvert Access Control
  - 255 Manipulate Data Structures
  - 262 Manipulate System Resources
- Other views: Domains of Attack and other criteria. Downloads: Booklet, CSV, XML.
