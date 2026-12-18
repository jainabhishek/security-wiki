# From Specs to Apps: Verifying and Monitoring Models of Signal and WhatsApp — CISPA (raw capture)

> Source: https://arxiv.org/abs/2609.11882 (arXiv 2609.11882, v2)
> Pages read: https://arxiv.org/abs/2609.11882 (abstract page); https://arxiv.org/pdf/2609.11882v2 (16 pages; abstract, introduction, methodology outline, findings, evaluation, verification summary, limitations, lessons, and conclusion read; related work and appendices skimmed)
> Publisher: arXiv (CISPA Helmholtz Center for Information Security) · Date: 2026-09-10 (v1); v2 revised 2026-09-12
> Captured: 2026-12-16 via `python3 -I tools/fetch_text.py` (abstract page and PDF, condensed).

Authors: Moustafa Said, Aurora Naska, Kevin Morio, Robert Künnemann. The arXiv comment says: 16 pages; the full version of the corresponding ACM CCS '26 paper.

## Problem

- The Signal protocol secures billions of users and underlies WhatsApp, Signal, Facebook Messenger, and Google Messages. Formal analyses (Tamarin, ProVerif) cover the protocol specification.
- Verification gap: guarantees proved on a model do not carry over to the real app. The app can skip steps, use other primitives, or have bugs. WhatsApp is closed source.
- Static options (code verification, verified compilers, type checking, model extraction, theorem proving, refinement) need large proof effort or fit only limited code. This paper uses dynamic verification: runtime monitoring.

## Method

- SpecMon: a runtime monitoring engine that checks whether observed executions conform to a formal model, within the Dolev-Yao model and the monitored scope.
- The authors instrument the apps to expose network traffic and cryptographic inputs and outputs, and write multiset-rewrite (MSR) models compatible with Tamarin.
- Targets: WhatsApp Web 2.3000.1029798056 (November 2025) and Signal Desktop 8.4.0-alpha.1 (April 2026, with libsignal v0.88.1).
- Signal Desktop (open source): annotated libraries; the model covers session handling, X3DH, Double Ratchet, post-quantum key exchange PQXDH, Sealed Sender, and cipher-key derivation. Claimed the most detailed Signal model to date.
- WhatsApp Web (closed source): Chrome DevTools instrumentation of WhatsApp's modified libsignal. The model was built from traces, with no prior model. Claimed first formal model of WhatsApp's Signal variant. Chokepoint functions (WebCrypto encrypt, decrypt, sign) expose much behavior.
- Each model has a monitorable variant and a tractable verification variant, linked by documented (not yet mechanized) transformations.
- Effort: initial WhatsApp Web model and instrumentation took two person-weeks; revisions, fuzzing, and out-of-order support took one more (three in total).

## Results

- Model validation: three mixed workloads (Signal Desktop 995 send/receive observations; WhatsApp Web 418; WhatsApp Web out-of-order 499). All replays succeed. Replays of 7,007 (Signal) and 3,009 (WhatsApp) consecutive sends also succeed. Randomized fuzzers drive UI and network actions; a combination found by fuzzing (a lost session followed by a send) triggered fail-safe behavior.
- Findings: WhatsApp Web sends read receipts outside the Double Ratchet, unlike Signal Desktop. WhatsApp therefore performs Diffie-Hellman ratchets less often, so a compromised session may heal later than in Signal. The authors do not conclude a weakening, show no attack, and note that healing also depends on how long old keys stay in memory (not observed). The tested WhatsApp Web version lacks PQXDH and Sealed Sender.
- Fault injection: SpecMon detects a secret leaked in an extra message or in a new protocol field; a reused DH private key (Signal) or omitted key-generation event (WhatsApp); and a skipped signature check in `process_prekey_bundle` (similar to goto-fail, CVE-2014-1266). It cannot detect a secret hidden inside chat message content, because payload is opaque to the model. It does not establish random-number-generator security.
- Overhead (replay on a Linux ARM64 VM with 16 vCPUs and 16 GiB): Signal 0.277-0.336 ms per event and 31.29-53.54 MiB peak RSS; WhatsApp 0.082-0.257 ms and 22.00-37.44 MiB; WhatsApp out-of-order 0.099-0.271 ms and 26.22-43.30 MiB. Instrumentation added 0.30 ms to a 2.76 ms send path at m = 50.
- Verification with Tamarin 1.11.0 (develop branch): authentication, initiator secrecy, and responder secrecy of the initial root key proved for both models; the known conversation post-compromise-security counterexample reproduced; 12 sanity traces proved (4 minutes WhatsApp, 6 minutes Signal). Secrecy covers the initial root key only. Double Ratchet message-key forward secrecy is outside the proved properties. Sealed Sender is monitored, not verified.

## Limitations

- Monitoring trusts the event extraction and the symbolic abstraction. It does not protect against a malicious app that encodes secrets in message payloads. Hiding keys behind APIs such as PKCS#11 is suggested.
- Behavior coverage has no guarantee; a missed behavior makes the monitor reject a trace, which on an end-user device means termination.
- Group messages and Signal linked devices are not covered.

## Lessons

- One model for verification and monitoring is harder to keep but gives a shared validation point.
- Scope rules by inputs; avoid accidental nondeterminism; scope facts for pruning; separate protocol messages from modeling artifacts (Tamarin `Out` facts); instrument chokepoints.
