# Lean Into Verified Software Development — AWS Open Source Blog (raw capture)

> Source: https://aws.amazon.com/blogs/opensource/lean-into-verified-software-development/
> Publisher: AWS Open Source Blog · Date: 2024-04-08 (date from page metadata; the post mentions Open Source Summit on April 16-18)
> Captured: 2026-12-16 via `tools/fetch_text.py` (full text read). Condensed paraphrase.

- The post describes how the Cedar team used Lean to verify Cedar, an open source authorization policy language. The team says they spent about 6 months building a formal model in Lean and proving safety and security properties.

## Cedar in brief

- Policies have `permit` and `forbid` rules over principal, action, resource. A `forbid` always overrides a `permit`.
- The SDK has three parts: the evaluator, the authorizer, and the validator (type-checks policies at creation and rules out classes of evaluation errors).

## Verification-guided development

1. Build an executable formal model of each core component in Lean. Prove key properties with Lean's proof assistant.
2. Write the production code in Rust. Check it against the model with differential random testing: millions of random inputs, and both must give the same output.
- A release does not ship unless the model, proofs, and differential tests are current.
- Why Lean (per AWS): fast runtime, extensive libraries, small trusted computing base.
- Example theorem: `forbid_trumps_permit`. If a satisfied `forbid` policy exists, `isAuthorized` returns `deny`.

## Numbers

| Component | Lean model (LOC) | Lean proofs (LOC) | Rust production (LOC) |
|---|---|---|---|
| Custom sets and maps | 244 | 681 | N/A |
| Evaluator and authorizer | 897 | 347 | 13,664 |
| Validator | 532 | 4,686 | 11,251 |
| Total | 1,673 | 5,714 | 24,915 |

- Hardest proof: validator soundness (if the validator accepts a policy, evaluating it causes no type error). 4,686 lines, 18 person-days.
- The Lean validator model is described as 10x smaller than the Rust code.
- Execution: Lean evaluates a differential-testing input in 5 microseconds on average, Rust in 7. All proofs plus model compile take 185 seconds. Rust compile and test takes 45 seconds.
- Challenge: Lean's strict termination checking. The team built custom set and map types that move invariants into separate theorems.

## Tips

- Expect a steep learning curve. Start simple. Customize `simp` with auxiliary theorems. Stay flexible about how you define data and recursion. Known pain points: sparse documentation and slow termination checking for mutual induction.
