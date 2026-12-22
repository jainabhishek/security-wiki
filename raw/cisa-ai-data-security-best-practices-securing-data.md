# AI Data Security: Best Practices for Securing Data Used to Train & Operate AI Systems — NSA, CISA, FBI and partners (raw capture)

> Source: https://www.cisa.gov/news-events/alerts/2025/05/22/new-best-practices-guide-securing-ai-data-released
> Pages read: https://www.ic3.gov/CSA/2025/250522.pdf (all 22 pages of the copy that co-author FBI hosts on IC3)
> Publisher: NSA AISC, CISA, FBI, ASD's ACSC, NCSC-NZ, NCSC-UK · Date: 2025-05-22, Ver. 1.0 (U/OO/157249-25, PP-25-2301, TLP:CLEAR)
> Captured: 2026-12-21 via `python3 -I tools/fetch_text.py` (PDF text; condensed paraphrase).

## Scope (p.1-5)

- For organizations that use AI systems in operations. Builds on "Deploying AI Systems Securely" (2024).
- Three risk areas: data supply chain, maliciously modified (poisoned) data, data drift. Mapped to the six lifecycle stages of the NIST AI RMF.
- An attacker who can change the data can change the logic of the system. New data and user feedback need the same protection as training data.

## Ten general practices (p.6-8)

1. Use reliable sources and track provenance in a signed, append-only ledger.
2. Check integrity in storage and transport with checksums and hashes.
3. Sign original data and each revision; adopt quantum-resistant signature standards.
4. Use trusted infrastructure: Zero Trust and secure enclaves.
5. Classify data and control access. In general, classify AI output at the same level as its input.
6. Encrypt at rest, in transit, and in processing: AES-256, and TLS with AES-256 or post-quantum encryption.
7. Store data on devices that meet FIPS 140-3.
8. Use privacy-preserving methods: masking, differential privacy, federated learning, secure multi-party computation. Compute cost can limit them.
9. Delete securely (NIST SP 800-88).
10. Run ongoing risk assessments.

## Data supply chain (p.8-13)

- Consumers: verify and sign a dataset at ingest; use content credentials; ask model providers for assurances or certification about training data; store in an append-only signed database; stop a training run if the database certificate check fails.
- Split-view poisoning: an attacker buys expired domains that a curated dataset still lists. Enough control costs roughly $1,000, and as little as $60 for COYO-700M. Mitigation: publish hashes of raw data, check them at download, and discard mismatches.
- Frontrunning poisoning: an attacker edits crowd-sourced content just before a snapshot. Cited analysis: up to 6.5% of Wikipedia could be poisoned. Mitigation: randomize or lengthen snapshots; use snapshots that a trusted party verified.
- Web-crawled data: no trusted curator. Use consensus across many sites. Without resources for due diligence, the guide does not recommend web-crawled data.
- Filtering foundation-model training data is best effort; the guide says precise methods are impractical to prescribe.

## Maliciously modified data (p.14-17)

- Risks: adversarial ML (poisoning, adversarial examples, model inversion), bad data statements (missing or altered metadata), statistical bias, inaccurate information, duplicates.
- Mitigations: anomaly detection, regular sanitization before each training or fine-tuning run, secured pipelines, ensembles, anonymization, metadata validation, data audits, separate training/development/evaluation sets, provenance checks, deduplication.

## Data drift (p.17-19)

- Slow, gradual change suggests drift. Abrupt, large change suggests an attack.
- Mitigations: monitor inputs and outputs, compare distributions, test data quality, retrain with current data.
- The document states that its authors used generative AI in developing it (p.22).
