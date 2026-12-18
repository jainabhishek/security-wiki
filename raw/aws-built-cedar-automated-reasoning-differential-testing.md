# How we built Cedar with automated reasoning and differential testing — Amazon Science (raw capture)

> Source: https://www.amazon.science/blog/how-we-built-cedar-with-automated-reasoning-and-differential-testing
> Publisher: Amazon Science (author Mike Hicks, AWS) · Date: 2023-05-10
> Captured: 2026-12-16 via `tools/fetch_text.py` (condensed paraphrase). Whole post read.

## Introduction

- Cedar is an authorization-policy language used by Amazon Verified Permissions and AWS Verified Access, released publicly (github.com/cedar-policy). Policies live apart from application code.
- AWS calls its method "verification-guided development": (1) prove properties of formal models of Cedar components with automated reasoning; (2) use differential random testing (DRT) to show the models match the production code.

## A primer on Cedar

- A policy says who (principal) can do what (action) on which target (resource) under which conditions (`when`).
- Example app TinyTodo. Policy 1 permits an action when `resource.owner == principal`. Policy 2 permits `Action::"GetList"` when the principal is in the resource's `editors` or `readers`. Policy 3 forbids members of `Team::"interns"` from `Action::"CreateList"`.
- The app asks the Cedar engine; the engine returns Allow or Deny.

## How Cedar is built to be trustworthy

- The authorization engine and validator are modeled in Dafny. Dafny proves properties over all inputs.
- The Rust production code is checked against the Dafny model by DRT.

## Proving properties of authorization

- Two properties by design: explicit permit (access comes only from a permit policy, never by error or default) and forbid overrides permit.
- Worked bug: a draft `isAuthorized` returned Allow whenever no forbid policy applied, even with no permit policy. The lemma `AllowedIfExplicitlyPermitted` fails in Dafny ("A postcondition might not hold on this return path"). The fix: return Allow only if `f == {} && p != {}`; Dafny then proves it, and also proves forbid-overrides-permit.
- Largest proof: the Cedar validator is sound. If it accepts a policy, evaluation never causes certain classes of error. Doing this proof found several subtle design bugs in the validator.
- The authorizer's Dafny model has about one-sixth the lines of the production code, so it also serves as readable documentation.

## Differential random testing

- With `cargo fuzz`, millions of inputs (requests, data, policies) go to both the Dafny model and the Rust engine. A disagreement is a bug.
- Pure random input misses core logic, so the team wrote generators that make policies, data, and requests consistent with each other.
- DRT runs six hours nightly, about 100 million tests in total at the time of writing.
- DRT found: a bug in the external Rust package `ipnet` (IP parsing, issue krisprice/ipnet#50, worked around in Cedar code); bugs in the Cedar policy parser; missing-data handling in the authorizer; namespace prefix interpretation (for example `TinyTodo::List::"AliceList"`).

## Learn more

- Dafny models and DRT code: github.com/cedar-policy/cedar-spec.
