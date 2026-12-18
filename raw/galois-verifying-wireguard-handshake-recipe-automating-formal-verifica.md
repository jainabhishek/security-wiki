# Verifying the WireGuard Handshake: A Recipe for Automating Formal Verification — Galois (raw capture)

> Source: https://www.galois.com/articles/verifying-the-wireguard-handshake
> Publisher: Galois (Q&A with Santiago Cuéllar, interviewer Andrew Shaughnessy) · Date: 2026-11-30
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200; 12,014 characters; whole page). Condensed paraphrase.

## Introduction

- Verification is slow: years of expert work for a modest codebase. The toolchain is fragmented. Legacy C code in critical systems is mostly unverified.
- Galois argues that AI auto-formalization can cut timelines from person-years to person-days. It says this still needs a proof at scale.
- HighVoltage: a joint initiative of Galois and Math, Inc., conceived and funded by RAND's Center for AI, Security and Technology (CAST). Aim: show AI-assisted verification on real infrastructure at commercial speed.
- Target: about 1,200 lines of code in the deployed Linux kernel WireGuard handshake.
- Galois reports that it automated verification of the handshake and used AI to generate a large part of the specifications. It says traditional manual methods would need 1 to 3 years. The AI-driven workflow took three months.

## Q&A highlights

- Tool used: Claude, to help specify and verify the WireGuard handshake (the part that sets up a secure connection and shared keys).
- Effort split: the team wrote about 60% of the specifications by hand. Then it told the AI to finish the specs and write all the proofs. That took about 20 hours. Most of the "couple of months" went to setup.
- Open question: would 40%, 20%, or about 5% hand-written spec give the same result? Cuéllar believes the whole process can be automated.
- A high-level specification already existed: a UK team wrote a model of the protocol in the Tamarin DSL. That model shows the protocol is safe in the abstract. Nobody had linked it to the C code in Linux. The Galois work connects the two.
- Cuéllar says the verification part is "very automatable" and that writing the specification is the hard part. Specifications come in layers (behavioral goals, source semantics, compiler transformations, machine behavior).
- Other efforts (Theorem, Anthropic, Google) compile the program to machine level and reason there. The cost: specs get more complex, because the lost abstraction must be rebuilt in the spec.
- In Google DeepMind's published result, the spec came from a human-AI loop: AI proposes, a human criticizes, then testing. Cuéllar says AI-driven specification seems to need at least one domain expert.
- Why WireGuard: it is critical (shipped in Linux, used by Kubernetes and most VPNs), and a spec already existed. Recipe: pick targets that have usable tooling and a spec you can produce quickly; verify that low-hanging fruit first.

The page does not name the proof tool, the proof checker, the property proved, or the exact code version. It gives no proof size.
