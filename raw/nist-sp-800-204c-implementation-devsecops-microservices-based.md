# SP 800-204C, Implementation of DevSecOps for a Microservices-based Application with Service Mesh — NIST (raw capture)

> Source: https://csrc.nist.gov/pubs/sp/800/204/c/final
> Publisher: NIST · Date: 2022-03 (draft 2021-09-29; final 2022-03-08). Author: Ramaswamy Chandramouli.
> Captured: 2026-12-16 via `tools/fetch_text.py` (condensed paraphrase). Only the landing page (abstract and metadata) was captured. The full publication was not read.

## Abstract (paraphrased)
- Cloud-native applications are microservices (often containers) plus infrastructure such as a service mesh, hosted on a container orchestration platform.
- The source code of such an environment splits into five code types: (1) application code, (2) application services code (session setup, network connection), (3) infrastructure as code, (4) policy as code (runtime policies such as zero trust, written declaratively), (5) observability as code (continuous monitoring of runtime state).
- DevSecOps with CI/CD pipelines suits these applications. Pipelines take source code through build, test, package, deploy, and operate with automated tools and feedback.
- The document guides how to implement DevSecOps primitives for this architecture and discusses benefits for high security assurance and continuous authority to operate (C-ATO).

## Metadata
- Keywords: container orchestration, DevSecOps, CI/CD pipelines, infrastructure as code, policy as code, observability as code, GitOps, workflow models, static AST, dynamic AST, interactive AST, SCA.
- Series: SP 800-204, 204A, 204B, 204D.
