# Artificial intelligence and machine learning: Supply chain risks and mitigations — ASD with NSA and partners (raw capture)

> Source: https://media.defense.gov/2026/Mar/04/2003882809/-1/-1/0/AI_ML_SUPPLY_CHAIN_RISKS_AND_MITIGATIONS.PDF (NSA copy, not read; the site refuses automated requests)
> Pages read: https://www.ncsc.govt.nz/assets/guidance/Documents/Artificial-intelligence-and-machine-learning-Supply-chain-risks-and-mitigations.pdf (all 17 pages of the copy that co-sealing agency NCSC-NZ hosts). The two copies were not compared.
> Publisher: Australian Signals Directorate (Commonwealth of Australia copyright, CC BY 4.0). Co-sealing agencies: Canadian Cyber Centre, Singapore CSA, Korea NIS, Japan NCO, NCSC-NZ, NCSC-UK, US NSA · Date: March 2026 (NSA file path 2026-03-04; the PDF prints only "Copyright 2025")
> Captured: 2026-12-21 via `python3 -I tools/fetch_text.py` (PDF text; condensed paraphrase).

## Introduction and overview (p.4-7)

- Audience: organisations that deploy or develop AI and ML systems, including fully outsourced ones. Use the risks as questions for vendors.
- Risks map to the NIST Adversarial Machine Learning (AML) taxonomy, and in general to AI Supply Chain Compromise in MITRE ATLAS.
- Six component groups: training data, models, software, infrastructure, hardware, third-party services.
- LLMs and agents may have extra risks; the guide points to the OWASP Top 10 for LLM Applications.
- Integration: identify suppliers and subcontractors; require and maintain an AI bill of materials (AIBOM) and an SBOM, or equivalent.
- Risk management: initial and ongoing assessments, threat modelling, vulnerability mapping, an incident response plan for the AI supply chain.
- Third parties: due diligence, duty to report vulnerabilities and incidents, software verification, security terms and shared responsibility in contracts.
- Data: know what each AI vendor can access, how it uses the data, and where data goes.
- Case study: several high-profile 2025 leaks came through third-party services. The guide cites surveys without naming them or giving counts.

## AI data (p.7-9)

- Risks: low-quality or biased data; data poisoning (NISTAML.012, .013, .021, .023, .024), which can also carry indirect prompt injection; training data exposure (NISTAML.031-.034, .037, .038) through model inversion, membership inference, and extraction.
- Mitigations: documented collection method; quarantine and test external data on isolated systems; review and preprocess; sanitise; trusted sources; checksums, hashes, and signatures; ensemble methods; obfuscation (anonymisation, differential privacy, synthetic data).
- A hash or signature checks only that data matches the source. It does not show changes made before publishing.

## Machine learning models (p.10-13)

- Model serialisation attacks (part of NISTAML.05): malicious code in a model package, post-install script, or preprocessing method runs when a user loads the file. 2025 research found malicious serialised models still pass the checks of popular sharing platforms.
- Model poisoning (NISTAML.011, .026, .051): availability, targeted, and backdoor forms.
- Malware embedded in weights or metadata (stegomalware, part of NISTAML.05): antivirus may not check it.
- Evasion attacks (NISTAML.022, .025).
- Mitigations: non-executable, weight-only, or immutable graph formats, with safe loading flags; trusted and transparent sources, with all web content treated as untrusted; initial and periodic performance tests against protected reference data; explainability; checksums, hashes, and signatures; a registry of verified and approved model versions; ensemble methods; reproducible builds; input and output monitoring; adversarial training; pruning, compression, and fine-tuning, often at a cost in performance; model scanners and adversarial emulators.
- The effectiveness of ML security tools can be hard to verify. Assess a tool before relying on it.

## AI software (p.13-14)

- Dependencies widen the attack surface. Typosquatting and name confusion still apply.
- Case study: critical flaws in major AI frameworks led to token theft or remote code execution. In 2024 a compromised AI library installed cryptocurrency mining malware.
- Mitigations: checksums, signatures, provenance; malware scanning, static and dynamic testing; SBOM; least privilege; patching.

## Infrastructure and hardware (p.14)

- Risks mostly mirror conventional systems. Accelerators add drivers and firmware. New machine-to-machine protocols add routing and firewall work.
- Mitigations: signed drivers and firmware, verified boot, logging, separate management networks with their own authentication and auditing.

## Third-party services (p.15)

- Risks: the provider's own supply chain, incidents, shared tenancy, unclear responsibilities.
- Mitigations: vendor assessment and ongoing monitoring; contract terms that limit training on your data, set data residency, grant audit rights, and set continuity requirements.
