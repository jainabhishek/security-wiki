# MITRE ATLAS (raw capture)

> Source: https://atlas.mitre.org/
> Pages read: https://atlas.mitre.org/ (JavaScript shell; fetch returned only the title "MITRE ATLAS"); https://raw.githubusercontent.com/mitre-atlas/atlas-data/main/README.md (the README of the official data repository); https://raw.githubusercontent.com/mitre-atlas/atlas-data/main/dist/v6/ATLAS-2026.11.yaml (the data file, counted by script, not read in full)
> Publisher: MITRE · Date: living knowledge base (data release 2026.11, last modified 2026-11-27 in the file)
> Captured: 2026-12-16 via `python3 -I tools/fetch_text.py`. WebFetch was not needed. Condensed paraphrase.

## What ATLAS is

- ATLAS (Adversarial Threat Landscape for AI Systems) is a public knowledge base of adversary tactics, techniques, and procedures (TTPs) that target AI systems. The `atlas-data` repository distributes the data and the tooling to parse, validate, and manage it. The YAML files there are the authoritative source. A database and REST API support authoring; edits must be exported to YAML to count.

## Release and format

- Monthly content releases. Content version in `collection.version` uses YYYY.MM.N (for example `2026.05`). Format version in `format-version` uses semantic versioning. The separation of the two began with 2026.05 / 6.0.0.
- The file read here is content version 2026.11 in format 6.2.0 (the 2026.10 file is format 6.1.0).
- Files: `dist/ATLAS-latest.yaml` (pointer to the newest content and format), `dist/v6/ATLAS-latest.yaml`, `dist/v6/ATLAS-{version}.yaml` (history in v6 format), `dist/legacy/ATLAS-{version}.yaml`; `dist/manifest.yaml` lists all. `dist/ATLAS.yaml` is deprecated.
- Counts in the 2026.11 file (my script counted unique IDs): 16 tactics, 137 techniques, 98 sub-techniques, 44 mitigations, 85 case studies, 50 entities, 39 software objects.

## Data model

- Objects: Collection, Matrix, Tactic (the "why", for example Reconnaissance), Technique and sub-technique (the "how"), Mitigation, Case Study, Entity, Software.
- Technique `platforms`: `Predictive AI`, `Generative AI`, `Agentic AI`, `Cyber`, `Hardware`. Technique `maturity`: `Feasible`, `Demonstrated`, `Realized`.
- Mitigation `categories`: `Policy`, `Technical - AI`, `Technical - Cyber`; each has lifecycle phases from business and data understanding through deployment, monitoring, and maintenance.
- Case Study `type`: `Incident` (real world), `Exercise` (deliberate demonstration), `Research`. Publication minimums for maturity: Exercise needs at least `Demonstrated`; Incident needs `Realized`; Research has no minimum; a parent technique must be at least as mature as each sub-technique.
- Entity `entity-type`: `Activity Cluster`, `Organization`, `Team`, `Individual`. Software `software-type`: `Tool` or `Malware`; categories include `program`, `library`, `model`, `service`, `ai-agent`, `ai-agent-framework`, `ai-agent-integration`, `prompt-package`.
- ID patterns: `AML.TA####` (tactic), `AML.T####` (technique), `AML.T####.###` (sub-technique), `AML.M####` (mitigation), `AML.CS####` (case study), `AML.E####` (entity), `AML.S####` (software).
- Relationships: `sequences`, `achieves`, `specializes`, `mitigates`, `employs`, `attributed-to`, `reported-by`, `uses`, `implements`.
- Export links to ATT&CK where applicable. Tooling can generate STIX 2.1 Attack Flow bundles per case study (`uv run generate-attack-flows`), Navigator layers, and Excel. Validate with `uv run pytest tests/test_data.py`.
