# Secure by Design: Google's Perspective on Memory Safety — Alex Rebert and Christoph Kern, Google Security Engineering (raw capture)

> Source: https://research.google/pubs/secure-by-design-googles-perspective-on-memory-safety/ (PDF: https://storage.googleapis.com/gweb-research2023-media/pubtools/7665.pdf)
> Publisher: Google Research / Google Security Engineering · Date: 2024-03-04 (technical report date)
> Captured: 2026-12-16 via `tools/fetch_text.py` (research page plus the 13-page technical report PDF; condensed). Read: pages 1-11 in full. Pages 12-13 hold the conclusion and references and were read for the conclusion only.

## Executive summary

- 2022 was the 50th anniversary of the first report of memory safety vulnerabilities (Anderson, 1972). They still occur, despite large investment in memory-unsafe languages.
- Google's experience with other large classes of vulnerabilities leads it to expect that high-assurance memory safety needs a secure-by-design approach built on languages with rigorous memory safety guarantees. Google considers a gradual transition.
- Google has "hundreds of millions of lines of C++". The authors see no realistic path for C++ to gain rigorous guarantees including temporal safety, and a large-scale rewrite looks impractical. So Google plans a transition to memory-safe languages for new code and at-risk components, plus safety improvements to existing C++ (an incremental move toward a partly memory-safe C++ subset, helped by hardware features).

## Definitions

- Memory safety bug: a statement reads or writes memory in a program state where the access is undefined behavior. Reachable under adversary control, it is often an exploitable vulnerability.
- A language is "rigorously memory-safe" if it defaults to a well-delineated safe subset, and code in that subset cannot cause a spatial, temporal, type, or initialization safety violation (assuming all unsafe code is sound).
- Bug classes: spatial (out of bounds), temporal (use after free, use after return), type, initialization, data race. The paper leaves data-race safety out of "rigorous memory safety".

## Impact figures (as listed in the paper)

- About 70% of severe vulnerabilities in large C/C++ code bases are memory safety bugs.
- Chrome: 70% of high and critical vulnerabilities. Android: 70% of high and critical vulnerabilities (the share has fallen in recent years). Google servers: 16 to 29% (range reflects uncertainty in automated severity rating; counts all workloads, including Go and Java/Kotlin). Project Zero: 68% of in-the-wild zero days. Microsoft: 70% of vulnerabilities with CVEs.
- Within memory safety: Chrome 51% of high and critical memory safety vulnerabilities are temporal; Android 20% of high and critical memory safety CVEs in 2022; Project Zero 33% of in-the-wild memory safety exploits; Microsoft 32% of memory safety CVEs. GWP-ASan finds 4 times more use-after-free than out-of-bounds bugs across ecosystems.

## Why bugs persist

Programmers must ensure each statement's safety precondition in every reachable program state. Unsafe statements are very common in C and C++. Reasoning about them is hard (wrapping integer arithmetic, whole-program lifetime invariants). Education and reactive approaches (static and dynamic analysis, fuzzing) have not brought the rate low enough.

## Three-part approach

1. Prevent through Safe Coding (disallow unsafe constructs by default; use safe abstractions with expert-reviewed exceptions). Examples: compile-time lifetime analysis; runtime automatic initialization; runtime bounds checks; checked type casts.
2. Mitigate by making exploitation costlier (sandboxing, control-flow integrity, data execution prevention, hardware features such as pointer authentication, shadow call stack, landing pads, protection keys). Typical runtime cost: low single-digit percent. The paper says attackers bypass mitigations regularly, so a mitigation helps only if bypasses are rarer than vulnerabilities. Sandboxing is effective and used at Google for fragile libraries, but costs latency, policy effort, and reliability risk.
3. Detect as early as possible (static analysis, fuzzing, sanitizers). Bug finding alone does not give acceptable assurance: the 2023 libwebp 0-day (CVE-2023-4863) affected heavily fuzzed code (97.55% coverage in the relevant file). The paper says bug finding may be outpacing fixing capacity: Google's kernel fuzzer syzkaller has found over 5,000 upstream Linux kernel bugs and hundreds are open at any time. Shift left (fuzz in presubmit), suggest fixes automatically, and use sanitizers that give actionable reports.

## Evidence for Safe Coding

- Android 13 added 1.5 million lines of Rust with zero memory safety vulnerabilities, preventing an estimated hundreds of them. 2022 was the first year memory safety vulnerabilities were not a majority of Android's vulnerabilities (the paper notes correlation is not causation).
- Cloudflare reports its Rust HTTP proxy outperforms NGINX and has served "a few hundred trillion requests" with no crash from its own code.
- Web security parallel: before 2012, web front ends such as Gmail had a few dozen XSS bugs per year. After refactoring to Safe Coding, rates fell to near zero. The Google Photos web front end has had zero reported XSS bugs in its history.
- Chrome's MiraclePtr protects 50% of use-after-free issues against exploitation in the browser process.

## Design rules

- Safe abstractions need a three-way tradeoff: runtime cost, development cost, and expressiveness.
- Safe by default, unsafe by exception, enforced by the compiler: it must be possible at build time to tell if code has unsafe constructs; safe-only programs keep invariants; unsafe needs explicit opt-in (in Rust, `unsafe` blocks).
- Soundness: encapsulate unsafe code behind APIs that are safe for any well-typed caller. Calling into unsafe C++ from Rust or Go cannot give this assurance.
- Expert review of unsafe code, kept rare so reviews stay feasible.
- Whole-program safety: every transitive dependency should be safe-only or expert-reviewed. Some dependencies (for example an FFI wrapper over legacy code) will have lower assurance. Security-critical binaries should state constraints on the soundness level of all transitive dependencies, with exceptions that get extra scrutiny.
- Spatial safety is relatively cheap (bounds checks; cost small but unavoidable). Temporal safety has no "cheap lunch": either prove it at compile time (Rust borrow checker) or pay runtime cost (reference counting, garbage collection, quarantining, memory tagging). ARM MTE has 16 tags, so a dangling pointer escapes detection with a chance of 6.25%.

## Languages and transition

- Java, Kotlin, Go: unsafe code is delineated (JNI, package `unsafe`). Garbage-collected heaps give temporal safety. Neither extends safety to data races (in Go, races can break memory safety).
- Rust: unsafe code confined to `unsafe` blocks. Only mature production language with temporal safety without garbage collection or universal reference counting for large classes of code. The borrow checker excludes some structures such as cyclic graphs.
- Carbon: experimental successor to C++; a safe subset is planned.
- Safer C++: the transition may take decades. Define a safer C++ subset iteratively, aimed at top risks, and prefer steps that make a later move to Rust or safe Carbon easier (definite initialization, no pointer arithmetic, lifetimes). Interoperability tooling is key. Android and Apple follow an interoperability-centered transition with Rust and Swift. Replacing components one by one delivers security gains continuously.

## Conclusion

After 50 years, memory safety bugs remain among the most dangerous weaknesses. The authors expect the industry to speed up the shift to memory safety in the next decade. High assurance needs languages with rigorous guarantees, and existing C and C++ code must also be made safer.
