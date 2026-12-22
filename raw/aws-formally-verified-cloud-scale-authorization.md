# Formally verified cloud-scale authorization — Chakarov et al., ICSE 2025 (raw capture)

> Source: https://www.amazon.science/publications/formally-verified-cloud-scale-authorization (PDF read: cdn.amazon.science copy of the paper)
> Publisher: Amazon Science; ICSE 2025 (Aleks Chakarov, Jaco Geldenhuys, Matthew Heck, Mike Hicks, Rustan Leino, Emina Torlak, Neha Rungta, and about 30 more authors, mostly Amazon) · Date: 2025
> Captured: 2026-12-16 via `tools/fetch_text.py` on the landing page and on the PDF (pages 1-14 of 14; abstract, sections I-V, VII-IX read; section VI skimmed) (condensed).

## Abstract (paraphrase)

Over four years AWS built a new authorization engine, AuthV2, that behaves the same as its predecessor AuthV1 (both names are pseudonyms). The engine is invoked 1 billion times per second. AuthV2 is written in Dafny and compiled to Java. It was deployed in 2024 without incident and gave a threefold performance gain. Three insights: (1) write a new engine in Dafny instead of proving the existing Java; (2) generate readable, idiomatic Java, a transliteration of the Dafny, to earn the trust of stakeholders; (3) do extensive differential and shadow testing to check that the specification matches real behavior.

## I Introduction

- The engine secures access to over 200 AWS services. Before this work, changes went through unit and integration tests, code review, central security-team review, and third-party penetration tests. In 2019 AWS decided more assurance was needed.
- Two extra benefits of a formal specification: understanding (it is easier to read than the optimized code) and agility (a change is proved against the spec).
- Effort split evenly in three: (i) specification, proofs, and implementation; (ii) compilation; (iii) testing and validation.
- The authors believe AuthV2 is the first formal-verification replacement of a highly scaled legacy system that matches it in behavior and runs faster.
- Why rewrite: AuthV1 Java uses exceptions, mutable state, and heap manipulation, which OpenJML and KeY handled poorly at the time.

## II-III Background and overview

- Policy statement is a 5-tuple (Effect, Principal, Action, Resource, Condition). `evaluate(List<Policy>, Request)` returns `ExplicitDeny`, `Allow`, or `ImplicitDeny`. Documented rule: an explicit deny in any policy overrides any allow ("Deny Trumps Allow").
- Dafny: Java-like language with a static verifier that calls SMT solvers. Spec example: `Evaluate` returns `ExplicitDeny` if `MatchesDeny`, else `Allow` if `MatchesAllow`, else `ImplicitDeny`.
- Four phases: formal specification, proved-correct implementation, idiomatic Java generation, validation under deployment conditions.
- Size (Table 1): Dafny specification and proofs 11,570 lines; library axiomatization 1,557; implementation 2,751; total Dafny 15,878. Generated Java 3,303 lines. Spec-and-proof to implementation ratio 5 : 1 (the paper cites 5 : 1 for Ironclad Apps and 20 : 1 for the first seL4).

## IV Specification

- The spec is simple, formal, and executable. Early 2020: a temporary Scala model (about 1.1k lines, two months) was tested against AuthV1 with its unit tests and with junit-quickcheck differential tests, because Dafny had no Java compiler yet.
- After about 3 person-months: 83% instruction coverage, 72% branch coverage. 13 differences found and fixed.
- 52 lemmas proved about the spec (for example Deny Trumps Allow, wildcard `CollapseStar`).

## V Verified implementation

- One imperative Dafny method per spec function, each with a postcondition that it equals the spec function. Ghost code (invariants, assertions) is erased at compile time. Example: the imperative `wildcardMatch` is quadratic; the spec version is exponential in the worst case. The method needs 220 lines of Dafny, 111 of them ghost code.
- About 1,500 lines of Dafny model the Java libraries (`List`, `ArrayList`, strings) with `{:axiom}` methods. These axioms are trusted, not proved.
- Proof brittleness: apparently unrelated changes break proofs. Most code or environment changes broke at least one proof and delayed deployment by up to 14 days. Fixes: (1) a central cloud verification setup cut wall-clock time from 30 to under 10 minutes; (2) brittleness checks in CI/CD, measured as the coefficient of variation of resource counts across solver seeds (at the maximum, 41 verification conditions were flagged); a proof report is reviewed in pull requests; (3) refactor brittle proofs with opaque functions and `reveal`.

## VI Idiomatic compilation (skimmed)

- The team wrote its own compiler for a Dafny subset called DafnyLite, because Dafny's built-in Java compiler gives unpredictable, non-idiomatic code. Principles: restrict the source language, apply small idiomatic transformations, model the target language (Java) in Dafny.

## VII Validation

- Shadow testing: AuthV2 ran next to AuthV1 on production data (trillions of comparisons per day). Throughout 2023 the sampling rate rose from 0.1% to 100%.
- 8 shadow iterations. Shadow testing exposed 7 mismatches, all from spec inaccuracies; none from tools or proofs. Example: AuthV2 dropped millisecond resolution in Date and Time values to simplify proofs, but AuthV1 kept it, and results differed. Other mismatches: wildcard corner cases and unicode strings.
- The final iteration agreed with AuthV1 on "1015" production samples. The extracted PDF text shows "1015" in the abstract and in section VII; the superscript was probably lost, so the figure is probably 10^15. After launch, AuthV1 ran as a shadow for a month, found no differences, and was turned off.
- Performance on four high-traffic services: average latency down 69%, P99 down 83%, P99.9 down 85%. Across all services the average latency gain was 65%. AuthV2 P95 is always below AuthV1 P50. Absolute numbers are not shared.

## VIII-IX Discussion and conclusion

- Comparison with Cedar: Cedar's Rust code is written by hand and tested against a Lean spec. AuthV2 gives higher assurance that the implementation matches the spec, but it relies on the assumption that the DafnyLite compiler is correct. The authors gain confidence in the compiler from shadow testing, the Checker framework, and manual review of the generated code (which resembles the Dafny source).
- Conclusion: a three-part approach of formal verification, human code review, and large-scale testing; three handwritten implementations (Scala spec, Dafny, and the Java engine path); the result is one of the most thoroughly analyzed pieces of software at Amazon.
