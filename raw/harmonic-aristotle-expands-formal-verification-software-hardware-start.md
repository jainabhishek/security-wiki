# Aristotle Expands Into Formal Verification for Software and Hardware, Starting With C and Verilog — Harmonic (raw capture)

> Source: https://www.harmonic.fun/news/aristotle-software-hardware-verification/
> Publisher: Harmonic (Company news) · Date: 2026-10-27
> Captured: 2026-12-16 via `tools/fetch_text.py` (condensed paraphrase).

## Announcement

- Harmonic brings Aristotle, first proved in research mathematics, to software and hardware. First languages: C and Verilog.
- Harmonic says AI-generated code makes code review a "critical point of failure", not only a bottleneck.
- Harmonic contrasts testing and review, which examine part of the behavior, with formal verification of stated properties across all inputs in a defined system.

## Workflow Harmonic describes

1. Aristotle proposes properties from your code.
2. It reports which properties it proved, which it did not, and the assumptions behind each proof.
3. Engineers review the properties and commit them to the repository.
4. Aristotle runs in CI on every commit, "so what's proven stays proven".

## Scope

- C: functional correctness against specified requirements and absence of certain classes of undefined behavior.
- Verilog: control-path properties (liveness and safety) and mathematical data-path properties.

## Results Harmonic reports

- Tensordyne: Aristotle found bugs up to 110,000 cycles deep in the block the team judged hardest to verify.
- LibTomMath (big-number library behind Tcl and Dropbear SSH): Aristotle fixed three bugs and made modular exponentiation 31 to 38 percent faster in Harmonic's benchmarks. Harmonic says the faster code is proved against the same spec.

## Availability

- Available at aristotle.harmonic.fun; self-serve consumption pricing; enterprise plans (volume pricing, dedicated support, on-prem or private cloud) via bd@harmonic.fun.
