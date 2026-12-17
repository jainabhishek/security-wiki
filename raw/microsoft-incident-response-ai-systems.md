# Incident response for AI systems (Respond to incidents in AI systems) — Microsoft Learn (raw capture)

> Source: https://learn.microsoft.com/en-us/security/zero-trust/sfi/incident-response-ai-systems
> Publisher: Microsoft Learn (Secure Future Initiative, SFI, pattern guidance) · Date: 2026-11-09 (page metadata `ms.date`); the page footer says last updated 2026-11-15
> Captured: 2026-12-16 via `tools/fetch_text.py` (condensed paraphrase). Whole page read.

Header fields: Pillar "Accelerate response and remediation"; Pattern "Incident response readiness for AI systems".

## Context and problem

- Classic incident response assumes deterministic systems. AI outputs are probabilistic. A gap in a safety classifier can produce thousands of harmful outputs before a reviewer sees one.
- Four challenges:
  1. Taxonomy gaps: harms such as dangerous instructions, natural-language misuse, and targeting of groups do not fit confidentiality, integrity, and availability categories. Triage loses signal in generic buckets.
  2. Context-dependent severity: inaccurate medical guidance differs from inaccurate trivia. Severity depends on who is affected, how, and in which domain.
  3. Ambiguous root cause: behavior can come from training data, fine-tuning, retrieval inputs, and user context together. Investigation may narrow causes without finding one defect.
  4. Telemetry gaps: standard monitoring misses odd output patterns, classifier confidence shifts, and behavior after updates. Privacy-by-design defaults shrink the forensic record.

## Solution: five areas

1. Keep the fundamentals: clear ownership, contain before you investigate, safe escalation, plain communication of what is known.
2. Expand classification and severity: add harm categories (content safety violations, model manipulation, training data exposure, natural-language-enabled misuse). Weight severity by deployment domain, affected population, and content, not only record count.
3. Build AI observability: watch output anomalies, classifier confidence shifts, and user-report volume spikes. Settle the conflict between privacy-by-design logging and investigation needs before an incident.
4. Staged remediation: Stage 1, first hour: block known-bad inputs, turn on content filters, restrict access. Stage 2, first 24 hours: widen mitigations to related variants with automated pattern analysis. Stage 3, days to weeks: fix at the source (classifier updates, model changes, systemic fixes). Allow-lists and block-lists are triage tools, not durable fixes. Watch periods follow each stage because a single test pass cannot verify non-deterministic behavior.
5. Protect responders: rotation, structured breaks, peer mentoring, and practices from content-moderation teams.

## Guidance table (use case: action)

- Classification: add AI harm categories; weight severity by context (resource: Azure AI content safety).
- Playbooks: staged remediation with entry and exit criteria, owners, escalation triggers, decision trees (resource: Microsoft SDL).
- Telemetry: instrument output anomalies, confidence shifts, report spikes; document retention against privacy rules (Azure Monitor).
- AI-assisted detection: use AI tooling to find anomalous outputs and automate pattern analysis (Security Copilot).
- Post-remediation monitoring: watch periods with closure criteria; validate across varied inputs (Microsoft Sentinel).
- Severity adaptation: add domain, user population, content nature, misuse potential (OWASP Top 10 for LLMs).
- Cross-functional coordination: set up channels across security, engineering, legal, ethics, communications, support; test them in exercises.
- Responder well-being: rotation, breaks, mentoring.
- Tabletop exercises: at least one AI scenario per year (reference NIST SP 800-61 Rev. 2).

## Outcomes

- Benefits: harm reduced within the first hour; fewer incidents lost in generic buckets; earlier detection than outside reports; durable fixes built on first mitigations; sustained responder judgment.
- Trade-offs: forensic telemetry versus privacy defaults; bigger taxonomy means harder triage; staged remediation needs mature process; rotation lowers capacity; stakeholders must accept ambiguous root cause.

## Key success factors

- AI harm categories exist in the incident system.
- At least one containment action runs within 60 minutes of declaring an incident, without waiting for root cause.
- Playbooks define entry and exit criteria, owners, and escalation triggers per stage.
- Monitoring covers output anomalies, confidence changes, and report spikes; retention is documented.
- Watch periods after each stage are standard.
- Wellbeing protocols are in the plan and exercised.
- Coordination channels are tested before a live incident.
- At least one tabletop per year uses an AI-specific scenario (novel harm, ambiguous root cause).
