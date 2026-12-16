# seL4 Proofs — seL4 Foundation (raw capture)

> Source: https://sel4.systems/Verification/proofs.html
> Publisher: seL4 Foundation (sel4.systems) · Date: undated
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200; 8,695 characters; whole page). Condensed paraphrase.

## Introduction

- seL4 has machine-checked mathematical proofs for the Arm, RISC-V, and Intel architectures. The page describes the high-level proof statements and their strength.
- Not every property holds on every platform or configuration. The page points to the list of verified configurations at docs.sel4.systems for the current status.

## High-level proof statements

1. **Functional correctness.** The C code of all verified configurations behaves as the seL4 specification states and does nothing more. The page calls this the strongest assurance against unspecified behavior.
2. **Binary correctness.** In configurations that support it, the binary machine code correctly implements the C behavior that the functional correctness proof assumes. So the binary implements the specification and nothing more.
3. **Security.** In configurations that support it, the specification (and so the kernel code) stops an application from changing data without authorization (integrity), from interfering with other applications' resource access (availability), and from learning information without authorization (confidentiality). Together these enforce isolation of components above the kernel.
4. **System initialisation.** The security theorems set requirements on how a system is set up. Examples: for integrity, isolated components must not get write access to each other. Confidentiality holds between security domains of seL4's domain scheduler, not between arbitrary threads. Where supported, the proof stack includes the capDL specification language (a static description of access-control configuration) and a user-level system initialiser that sets up a system to provably match that description at boot.

Side effect: the proofs imply seL4 has no whole classes of common errors, such as buffer overflows, null pointer dereferences, memory leaks, arithmetic exceptions, and undefined behavior.

The page says proofs still have assumptions that must hold. It also says users may expect kernel behavior that the proved properties do not capture.

## How strong are the proofs? (the project's own claims)

The project claims "the world's highest level of assurance for an operating system kernel". It gives four arguments:

- Formal verification can show the absence of bugs; testing shows only their presence.
- The seL4 proof stack reaches down to the binary code. That removes many assumptions that verification at a more abstract level keeps.
- The proved properties are strong (functional correctness and explicit security theorems), where static analysis usually targets the absence of specific error classes.
- The proofs use Isabelle/HOL, which the page says is built to minimize the code that a reader must trust. The page points to its "assumptions" page.

Evidence cited: a PLDI 2011 paper on finding bugs in C compilers (Csmith testing). It found no wrong-code errors in the middle end of the verified CompCert compiler, after about six CPU-years of testing. The page offers this as an analogy for verified code.

## Tests still run on seL4

The project keeps test suites in addition to proofs: `sel4bench` (performance) and `sel4test` (functional). It lists what the tests cover:

- Code that the proof treats as an assumption, such as machine interfaces like caching.
- Unverified configurations (not yet verified, debug-only, or unverified platform and configuration combinations).
- Tests of verified code that check the specification itself against developer intent.
- Integration tests with user-level libraries and frameworks. Hundreds of tests run for every code change.

## Defect record (the project's own claim)

- No functional correctness defects in verified code since the proof finished in 2009: "more than 15 years" of tests, use, and deployment.
- No integrity defects in verified code since the integrity proofs finished.
- Unverified configurations of seL4 have a defect density lower than normal software but not zero. Examples: multicore SMP and x64 VT-x virtualisation.
- Even in verified configurations, the project found small defects in every class of unverified code: hardware assumptions, compiler assumptions, and unverified boot code.
- The page says the verified part is about 10,000 lines of code.
