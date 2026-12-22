# Deploying AI Systems Securely — NSA, CISA, FBI and partners (raw capture)

> Source: https://www.cisa.gov/news-events/alerts/2024/04/15/joint-guidance-deploying-ai-systems-securely
> Pages read: https://www.ic3.gov/CSA/2024/240415.pdf (all 11 pages of the copy that co-author FBI hosts on IC3)
> Publisher: NSA AISC, CISA, FBI, ASD's ACSC, CCCS, NCSC-NZ, NCSC-UK · Date: 2024-04-15, Ver. 1.0 (U/OO/143395-24, PP-24-1538, TLP:CLEAR)
> Captured: 2026-12-21 via `python3 -I tools/fetch_text.py` (PDF text; condensed paraphrase).

## Scope (p.1-3)

- For organizations that deploy and run AI systems built by someone else, on premises or in a private cloud, above all in high-threat, high-value settings. Not for organizations that only use AI systems that others deploy.
- "AI systems" means machine-learning systems. Practices align with the CISA and NIST Cybersecurity Performance Goals (CPGs).

## Secure the deployment environment (p.3-5)

- Governance: the person accountable for cybersecurity in general also owns AI cybersecurity. Require a threat model from the primary developer. Put security requirements in contracts.
- Architecture: protect the boundary between the IT environment and the AI system; limit access to model weights to privileged users with two-person control and integrity; keep a catalog of trusted data sources; apply Zero Trust.
- Configuration: run models in hardened containers or VMs; monitor the network; firewall allow lists; patch GPU, CPU, and memory components; encrypt weights, outputs, and logs at rest with keys in an HSM; TLS in transit; phishing-resistant MFA.
- Networks: detection and response, with a way to block suspected users at once or cut all inbound connections in a major incident.

## Continuously protect the AI system (p.5-7)

- Models are software and may hold vulnerabilities or malicious code.
- Validate: signatures and checksums for each artifact; hashes and encrypted copies of each release in tamper-proof storage; version control for code, models, parameters, configurations, data, and tests; adversarial tests after a change; automated rollback with a human in the loop.
- Do not run a new model at once in the enterprise environment. Inspect it, above all an imported pre-trained model, in a secure development zone with approved AI scanners.
- APIs: authentication, authorization, HTTPS, and validation and sanitization of all input (the guide names prompt injection).
- Monitor: log inputs, outputs, intermediate states, and errors; alert on unauthorized configuration changes and on attempts to extract data.
- Weights: return minimal data from APIs; isolate weight storage in a vault, restricted zone, or HSM.

## Operate and maintain (p.7-9)

- RBAC, or ABAC where feasible; separate users from administrators; MFA and privileged access workstations for administrators.
- Training; external audits and penetration tests; logging with alerts; watch for drift and repetitive inputs.
- After a model version change, run a full evaluation of accuracy, performance, and security before redeploying.
- Immutable backups, above all for logs; irretrievable deletion of models, data, and keys when a process ends.

## Conclusion (p.9-10)

- Priorities: compromise assessments on privileged devices, hardened IT, model source and supply chain review, validation before deployment, strict access and API security, logging with UEBA, protected weights.
