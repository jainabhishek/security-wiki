---
title: SP 800-204, Security Strategies for Microservices-based Application Systems
type: source
created: 2026-12-16
updated: 2026-12-16
author: Ramaswamy Chandramouli (NIST)
date: 2019-08
source_url: https://csrc.nist.gov/pubs/sp/800/204/final
source_path: raw/nist-sp-800-204-security-strategies-microservices-based.md
source_id: S040
publisher: NIST
evidence: standard
edition: SP 800-204 (final, 2019-08-07)
tags: [nist, microservices, api-gateway, service-mesh]
---

# SP 800-204, Security Strategies for Microservices-based Application Systems

> NIST guidance on the security features a microservices system needs and the options for implementing them in API gateways and service meshes. This capture covers the abstract only.

## Summary

The publication lists core security features of a microservices system: authentication and access management, service discovery, secure communication, monitoring, resilience (circuit breakers), load balancing and throttling, integrity checks for new services, and session persistence. It compares implementation options and gives security strategies for threats specific to microservices. Only the landing page was read for this capture, not the full PDF.

## Key points

- Core features can sit in an API gateway or a service mesh.
- Control families named: Access Control, Configuration Management, Identification and Authentication, System and Communications Protection, System and Information Integrity.
- Part of a series with SP 800-204A, B, C, and D.

## Practical takeaways

None can be taken with confidence from the abstract alone. If you run microservices, read the PDF and the DevSecOps follow-up [[nist-sp-800-204c-implementation-devsecops-microservices-based]].

## Entities

[[nist]]

## Concepts

[[secure-by-design]], [[ci-cd-security]], [[secure-development-lifecycle]]

## Notable claims & data

None in the captured abstract.

## Connections

Extended by [[nist-sp-800-204c-implementation-devsecops-microservices-based]].
