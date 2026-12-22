# SP 800-204, Security Strategies for Microservices-based Application Systems — NIST (raw capture)

> Source: https://csrc.nist.gov/pubs/sp/800/204/final
> Publisher: NIST · Date: 2019-08 (draft 2019-03-25; final 2019-08-07). Author: Ramaswamy Chandramouli.
> Captured: 2026-12-16 via `tools/fetch_text.py` (condensed paraphrase). Only the landing page (abstract and metadata) was captured. The PDF at https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-204.pdf was not read.

## Abstract (paraphrased)
- Microservices give small codebases, faster development, testing, and deployment, independent teams, and independent scaling. Services talk through APIs, which needs core features: authentication and access management, service discovery, secure communication protocols, security monitoring, availability and resiliency techniques such as circuit breakers, load balancing and throttling, integrity assurance when new services are added, and session persistence handling.
- The core features can be bundled into architectural frameworks such as API gateways and service meshes.
- The document analyzes the implementation options for each core feature and the configuration options in those frameworks. It develops security strategies against threats specific to microservices.

## Metadata
- Keywords: microservices; load balancing; circuit breaker; API; API gateway; service mesh; proxy.
- Control families: Access Control; Configuration Management; Identification and Authentication; System and Communications Protection; System and Information Integrity.
- Parts of the series: SP 800-204A, 204B, 204C, 204D.
