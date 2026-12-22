---
title: SP 800-204C, Implementation of DevSecOps for a Microservices-based Application with Service Mesh
type: source
created: 2026-12-16
updated: 2026-12-16
author: Ramaswamy Chandramouli (NIST)
date: 2022-03
source_url: https://csrc.nist.gov/pubs/sp/800/204/c/final
source_path: raw/nist-sp-800-204c-implementation-devsecops-microservices-based.md
source_id: S097
publisher: NIST
evidence: standard
edition: SP 800-204C (final, 2022-03-08)
tags: [nist, devsecops, ci-cd, gitops, infrastructure-as-code]
---

# SP 800-204C, Implementation of DevSecOps for a Microservices-based Application with Service Mesh

> NIST guidance on running DevSecOps pipelines for cloud-native microservices. This capture covers the abstract and metadata only.

## Summary

The publication divides the code of a cloud-native system into five types: application code, application services code, infrastructure as code, policy as code, and observability as code. It says DevSecOps with CI/CD pipelines suits this architecture. It also describes how the approach supports high assurance and continuous authority to operate (C-ATO). The body of the document was not read.

## Key points

- Five code types, each of which needs its own pipeline checks.
- Keywords include GitOps, static, dynamic, and interactive application security testing (AST), and software composition analysis (SCA).
- Final 2022-03-08; draft 2021-09-29.

## Practical takeaways

- Treat infrastructure, policy, and observability definitions as code that goes through the same review and scanning as application code. This follows from the abstract's five code types. Read the full document for specific controls.

## Entities

[[nist]]

## Concepts

[[ci-cd-security]], [[secure-development-lifecycle]], [[static-analysis]], [[software-supply-chain-security]]

## Notable claims & data

None in the captured text.

## Connections

Extends [[nist-sp-800-204-security-strategies-microservices-based]].
