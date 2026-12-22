# Formally verifying authorization decisions with Verus — Amazon Science (raw capture)

> Source: https://www.amazon.science/blog/formally-verifying-authorization-decisions-with-verus
> Publisher: Amazon Science · Date: 2026-12-10 (author: Bryan Parno, Amazon Scholar and CMU professor; 6 min read)
> Captured: 2026-12-16 via `python3 -I tools/fetch_text.py` (condensed paraphrase).

## Key takeaways (as the post lists them)

- AWS uses Verus, a Rust verifier, to prove that key parts of its IAM authorization system make correct decisions for every possible input, against a spec written in Verus's specification language.
- The team optimized the authorization engine to run three times as efficiently. The move from Java to Rust doubled that again. The new version matched the old one on "trillions of production requests, with zero discrepancies".

## Background

- IAM decides who a requester is and whether the requester may do the requested action. It makes these decisions over a billion times per second. A wrong answer is a possible vulnerability.
- Correct means: allow exactly what the customer's policies permit and nothing else. Customers attach fine-grained policies to resources and principals.
- AWS applied formal verification to its authorization stack starting in 2019 (earlier paper: "Formally verified cloud-scale authorization"). The post covers three components that now use Verus.

## Verified authorization engine

- The engine takes an IAM policy and a service-specific request context. It returns allow or deny, "trillions of times a day".
- Example: Alice tries to delete Bob's access key. The policy allows access-key actions only on resources tagged `access=public`. Bob is tagged `access=private`. No explicit Allow means default Deny.
- Verification needs a formal model of the intended behavior in Verus's specification language. Machine-checked Verus proofs connect the Rust code to the model. "Dozens" of extra proofs state properties of the model.
- Example property: an explicit Deny always beats any Allow. If a policy from a trusted issuer has a statement with effect Deny that matches the request, the decision is Deny.
- The model was matched to the previous version's policy. Checks: fuzzing on billions of samples, differential testing of old and new versions, human and AI review, and a final comparison on trillions of production requests with zero discrepancies. These build confidence in the assumptions about unverified dependencies and in the integration.
- With verification as a safety net, engineers optimized the code: 3 times as efficient, then about 2 times more from Java to Rust.

## Verified authorization context

- The engine needs a request context built from API parameters. Writing that code is tedious and security-critical.
- AWS built an IAM component that generates the context from a declarative Smithy description of the service API. It is written in Rust and proved correct in Verus: every behavior of the Rust code is captured by a simple abstract model, and security lemmas show the model builds the intended contexts.
- Fewer than two lines of proof code per line of executable code. Verification runs faster than compilation, so it fits normal CI.
- Verus's project-specific proof automation reduced proof effort.

## Verified authorization analysis

- Customers ask questions such as which S3 buckets developers can access. A new abstract interpreter service takes partial requests with wildcards (for example `arn:aws:s3:::*`) and reports whether any matching complete request would be allowed.
- Its answers must agree with the engine. Because both share the formal specification, the service proves this for all partial requests. A change to the engine that breaks agreement shows up as a proof failure.

## Closing

- Verus is free, open source, and built by academic and industrial researchers. The post links to a related Amazon Science post on Verus (2026-08-31) and to two others (2026-08-11, 2026-11-16).
