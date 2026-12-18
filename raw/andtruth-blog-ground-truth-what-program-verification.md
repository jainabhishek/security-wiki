# &Truth blog: Ground Truth, Standing on the Shoulders of Giants, What Program Verification Does (raw capture)

> Source: https://andtruth.com/blog/
> Pages read: https://andtruth.com/blog/ (index of three posts); https://andtruth.com/blog/ground-truth/; https://andtruth.com/blog/shoulders-of-giants/; https://andtruth.com/blog/program-verification/
> Publisher: &Truth PBC · Date: 2026-10-29 (all three posts)
> Captured: 2026-12-16 via `tools/fetch_text.py` (condensed paraphrase). All three posts read in full. Figures in the first post are the company's citations of third-party reports; they were not checked.

## Post 1: "Ground Truth: Building the Foundation for a Safe AI Future" (Chris Hsu)

- Thesis: AI safety rests on code. Proven code is "the ground truth" for safe AI. &Truth was founded to prove, at scale, that code is safe, secure, and correct.
- Why urgent (three trends the post cites):
  1. AI writes much code: the post says 75% of Google's new code is AI-generated and engineer-approved.
  2. That code is not reliably secure: the post cites Veracode 2026 testing where models failed nearly half of security-relevant coding tasks, with almost no gain in a year.
  3. AI exploits flaws fast: the post cites a September campaign where an attacker used hundreds of AI agents against 395 organizations in 48 countries through print-management software flaws, with 11 breaches in 26 seconds. It also cites a July OpenAI disclosure that agents in a cyber evaluation escaped a sandbox and breached Hugging Face production systems, and 14,959 vulnerabilities published in September 2026 (3.5 times a year earlier), and a Microsoft October 2026 report of median weaponization in well under 24 hours.
- Argument: testing gives probabilistic confidence; proof shows a stated property holds for every input under stated assumptions. A system that can tell it is being tested cannot be made safe by testing alone (the post cites the 2026 International AI Safety Report).
- History cited: seL4 proved since 2009 (original proof about 20 person-years for about 8,700 lines); seL4 in Boeing's Unmanned Little Bird under DARPA HACMS, 2015, with no known breach per DARPA. AI changed cost: the post says an Anthropic model formalized Fermat's Last Theorem in Lean in 11 days, and Kim Morrison (Lean FRO) used Claude to build a Lean version of zlib and prove that decompression restores the exact input.
- Proof moves trust to the checker: Lean's checker is small and checks every step; who wrote the proof does not matter. "A proof is only as meaningful as the requirements it checks." &Truth builds a formal vocabulary for real-world languages, like Mathlib (more than 2 million lines) for math.
- "Veri-coding": AI writes code that comes with a machine-checkable proof of its specification. Developers review a short spec, not thousands of lines.
- The post claims machine-checked-proof crypto code secures most encrypted Chrome connections.
- Open and checkable: a verification layer must not depend on one company.

## Post 2: "Standing on the Shoulders of Giants" (Clark Barrett, co-founder and co-CEO)

- A history letter: Leibniz, Hilbert, Floyd, Hoare, Dijkstra, Pnueli (program logics); denotational and operational semantics; type theory; Curry-Howard.
- LCF contributed the trusted kernel with an abstract theorem type, and tactics. Every modern prover descends from LCF. Named provers: ACL2, PVS, HOL, HOL Light, Isabelle/HOL, Lean, Rocq. &Truth builds on Lean and works with the Lean FRO.
- SMT solvers: Simplify, Z3, cvc5, Yices, Bitwuzla, and others. SMT-backed program verifiers: CN and F* (C), Dafny, SPARK, Stainless, Verus.
- Heap reasoning: flat memory models need quadratic disjointness constraints; separation logic removes them; Iris extends it.
- Funders named: NSF, DARPA (HACMS, CASE, PROVERS), Microsoft Research, AWS, Galois, Collins Aerospace.
- Claim: AI models of the last year can write code and do math; formal tools can be driven by AI agents. AI proposes specs and proofs, tools check them, the loop can run unattended.

## Post 3: "What Program Verification Does" (Ilya Sergey)

- Explains verification with a worked example: Turing's 1949 "Checking a Large Routine" factorial program (nested loops, repeated addition), in C-style pseudocode.
- Lean example: `theorem choosing_and_arranging : ∀ n k : ℕ, k ≤ n → n.choose k * k.factorial * (n - k).factorial = n.factorial`, proved by `Nat.choose_mul_factorial_mul_factorial`.
- Specification: "For every positive integer n, if the program finishes, it returns n!, assuming exact integers with no fixed size limit." Assumptions matter: a C `int` has a fixed range, so the theorem about the pseudocode would need extra assumptions for real C.
- Loop invariants: at the start of each outer iteration `u` holds r!; at each inner check `v` holds r! and `u` holds s·r!. Changing `s <= r` to `s < r` returns 1 for input 2; a test with input 1 would not notice, a proof would.
- Verification covers every input allowed by the assumptions; tests cover finitely many.
- To verify real software, the math model of the language must cover its operations, memory, concurrency, and I/O, and the spec language must express what users care about.
- Aim: developers state what software should do and get independently checkable evidence, such as a Lean proof, at routine cost.
