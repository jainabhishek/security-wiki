---
title: "From Specs to Apps: Verifying and Monitoring Models of Signal and WhatsApp"
type: source
created: 2026-12-16
updated: 2026-12-16
author: Moustafa Said, Aurora Naska, Kevin Morio, Robert Künnemann (CISPA)
date: 2026-09-10
source_url: https://arxiv.org/abs/2609.11882
source_path: raw/arxiv-specs-apps-verifying-monitoring-models-signal-whatsapp.md
source_id: S348
publisher: arXiv (CISPA Helmholtz Center for Information Security)
evidence: preprint
edition: arXiv 2609.11882 v2 (2026-09-12); full version of an ACM CCS '26 paper
tags: [protocol-verification, runtime-monitoring, tamarin, signal-protocol, whatsapp]
---

# From Specs to Apps: Verifying and Monitoring Models of Signal and WhatsApp

> CISPA researchers check, at runtime, that Signal Desktop and WhatsApp Web behave as their Tamarin models say, and prove key-agreement properties of both models.

## Summary

The Signal protocol has been proved secure in formal models, but the apps are separate code. The authors use SpecMon, a runtime monitor, to check that observed traffic from Signal Desktop 8.4.0-alpha.1 (libsignal v0.88.1) and WhatsApp Web 2.3000.1029798056 matches multiset-rewrite models that Tamarin can also verify. Monitoring accepts all validation traces. Tamarin 1.11.0 proves authentication and initial-root-key secrecy for both models. Scope of every claim: the monitored session and key-agreement behavior, under the Dolev-Yao model, relative to trusted event extraction and symbolic abstraction. Forward secrecy of Double Ratchet message keys and Sealed Sender privacy are not proved. The arXiv comment calls this the full version of an ACM CCS '26 paper; this capture read the arXiv version, so the label is `preprint`.

## Key points

- Monitoring found that WhatsApp Web sends read receipts outside the Double Ratchet. It therefore ratchets less often than Signal Desktop. The authors show no attack and draw no conclusion of weaker security.
- The tested WhatsApp Web version lacks PQXDH (post-quantum key exchange) and Sealed Sender.
- Fault injection: SpecMon detects a leaked secret in an extra message or protocol field, a reused DH key, and a skipped prekey-bundle signature check. It cannot detect a secret hidden in chat message content.
- Overhead: 0.082-0.336 ms per event and under 54 MiB mean peak memory in the replay tests (one Linux ARM64 VM).
- Effort: about three person-weeks for the WhatsApp Web model, instrumentation, fuzzing, and experiments.
- Limits: group messages and linked devices are not modeled; no coverage guarantee for the fuzzer; the monitor rejects behavior the model does not describe.

## Practical takeaways

- Where you ship a security protocol, keep a formal or executable model and check production traces against it. A model alone does not cover the implementation.
- Keep separate versions of the model for monitoring (detailed) and proof (abstract), and document how they relate.
- Add fault-injection tests: reuse a key, skip a signature check, leak a secret. Confirm your monitor or test suite catches each.
- Do not assume a monitor catches data hidden in free-form payload fields.

## Entities

[[tamarin-prover]], [[proverif]], [[meta]]

## Concepts

[[protocol-verification]], [[formal-verification]], [[verified-cryptography]], [[specification-gap]], [[proof-trust-base]]

## Notable claims & data

- Tamarin 1.11.0 (develop branch): authentication, initiator secrecy, and responder secrecy of the initial root key proved; conversation PCS counterexample reproduced; 12 sanity traces proved.
- Claimed first formal model of WhatsApp Web's Signal-protocol implementation and the most detailed Signal model to date (authors' claims).

## Connections

Applies the idea in [[sel4-microkernel-whitepaper]] from a different angle: both close the gap between a proved model and running code, seL4 by proof down to code, this paper by runtime monitoring.
