# NIST SP 800-218A: Secure Software Development Practices for Generative AI and Dual-Use Foundation Models — An SSDF Community Profile (raw capture)

> Source: https://csrc.nist.gov/pubs/sp/800/218/a/final (PDF: https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-218A.pdf)
> Publisher: NIST · Date: 2024-07 (draft 2024-04-29; final 2024-07-26)
> Captured: 2026-12-16 via `tools/fetch_text.py` (CSRC page plus the 30-page PDF through `tools/pdftext.swift`; condensed). Read in full: pages 1-15 (front matter, introduction, how to use the profile). The 12-page profile table (pages 16-30) was read in part: practices PO.1, PO.5, PS.1 to PS.3, and PW.3 in detail; the rest was skimmed.

Authors: Harold Booth, Murugiah Souppaya, Apostol Vassilev, Michael Ogata, Martin Stanley (CISA), Karen Scarfone.

## Purpose and scope

- Written because Executive Order 14110 (section 4.1.a) tasked NIST with a companion to the SSDF for generative AI and dual-use foundation models. The profile augments SSDF v1.1 (SP 800-218). It must be used with SP 800-218 and not alone.
- A "Community Profile" is a baseline of SSDF practices and tasks enhanced for one use case.
- Users: AI model producers, AI system producers, AI system acquirers.
- Scope: AI model development, meaning data sourcing, design, training, fine-tuning, evaluation, and integrating models into other software. Deployment and operation of AI systems are out of scope. Most data governance is out of scope, but cybersecurity practices for training data are in scope.
- It does not separate human-written code from AI-generated code. It assumes all source code is evaluated for vulnerabilities before use.
- Stated risk factors: blurred boundary between code and data; plain human language as the interface; training data from untrusted sources; model weights open to tampering; models too complex to inspect, so code execution may go unnoticed; crafted user queries that can cause injection-style attacks if not sanitized.
- Limits: it covers cybersecurity risk only. Privacy, intellectual property, and bias need other NIST resources (AI RMF 1.0, AI 600-1, and others).

## How the table works

- Columns: Practice, Task, Priority (High, Medium, Low; a starting point), Recommendations [R], Considerations [C], and Notes [N], Informative References.
- IDs like `PO.1.2.R1` name the first recommendation for task PO.1.2.
- Tags: "Modified from SSDF 1.1" and "Not part of SSDF 1.1". "No additions to SSDF 1.1" marks tasks with no AI-specific content.
- References: AI RMF 1.0, OWASP Top 10 for LLM Applications v1.1 (IDs such as LLM01 to LLM10), and NIST's Adversarial Machine Learning taxonomy.
- Model versioning is hard: source code for architecture and build is amenable to normal practice, but final weights depend on training and fine-tuning where lineage is hard to track. Organizations should document the parts not covered.
- The profile can be integrated into MLOps and CI/CD.

## Table content seen (selected)

- PO.1.1 (High): include AI model development in security requirements for development infrastructure; choose architectures and training techniques with security, privacy, and reproducibility in mind.
- PO.5 environment tasks: monitor activity in pipelines and model modifications in the model registry (R4); configure environments to recommended practice (R5); monitor for plaintext secrets (R6).
- PO.5.3 (High, not part of SSDF 1.1): continuously monitor development environment components that host an AI model or related resources (model APIs, weights, configuration parameters, training data), with alerts above a risk threshold.
- PS.1 and PS.3: secure code storage includes AI models, model weights, pipelines, reward models, and any element needing confidentiality, integrity, or availability. PS.3.2 (modified): track provenance of a model, its components, and derivatives (training libraries, frameworks, pipelines), for example in an SBOM or through SLSA.
- New practice PW.3 "Confirm the Integrity of Training, Testing, Fine-Tuning, and Aligning Data Before Use": PW.3.1 (High) analyze data for signs of poisoning, bias, homogeneity, and tampering, and verify provenance and integrity before use (methods: anomaly detection, data cleaning, filtering, sanitization, fact-checking; consider human-in-the-loop review); PW.3.2 (Medium) track provenance when known and record data with unknown provenance; PW.3.3 (Medium) include adversarial samples in training and test data.
- The profile notes that AI models may need to go into asset inventories.

## Document history

04/29/24: draft. 07/26/24: final. Publication DOI: 10.6028/NIST.SP.800-218A.
