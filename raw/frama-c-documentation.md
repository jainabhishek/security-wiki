# Frama-C (site) and documentation — Frama-C / CEA List (raw capture)

> Source: https://frama-c.com/
> Publisher: Frama-C / CEA List · Date: undated (news list runs to 2026-12-14)
> Captured: 2026-12-16 via `python3 -I tools/fetch_text.py` (condensed paraphrase). Home page only; plug-in manuals were not read.

## Overview

- Frama-C is an open-source, extensible platform for source-code analysis of C software. It supports tasks from exploring unfamiliar code to certifying critical software. Source is on GitLab (git.frama-c.com/pub/frama-c).
- Latest news: Frama-C 34.0 (Selenium) released 2026-12-14; beta on 2026-11-13; plug-in updates (MetAcsl, Frama-Clang, LAnnotate, LUncov, Typestates) for 34.0 beta. Frama-C 33.0 is "Arsenic".
- The Frama-C book (Springer) covers the ACSL specification language, the analyses, writing plug-ins, and industrial case studies.
- Design: several analyses, as plug-ins, are combined. Most analyzers are "sound": they "never remain silent when a bug might happen".
- Goal: guarantee that no runtime error can happen, and (with ACSL) conformance to a functional specification. The page contrasts this with heuristic bug finders that can miss bugs.
- Used for teaching, research, and industry. The page says it has been used for certification toward DO-178, IEC 60880, and Common Criteria EAL 6-7.

## Plug-ins

- Eva: sound analysis by abstract interpretation. Proves absence of runtime errors from C undefined behavior: invalid memory access, uninitialized reads, integer overflow, division by zero, dangling pointers. It infers over-approximate value ranges at each program point and reports alarms. It is automatic and configurable (precision against time). It reports all errors "in the class of undefined behaviors supported by the analysis".
- WP: deductive verification of functional correctness with a weakest-precondition calculus. The user writes ACSL contracts (precondition, postcondition) plus loop invariants and assertions. WP produces a verification condition per annotation. SMT solvers (Alt-Ergo, CVC5, Z3) prove "up to 98%" of conditions on real case studies; the user can add proof strategies or scripts when solvers fail.
- E-ACSL: runtime assertion checking. It turns executable ACSL into C code that checks annotations during execution. It gives guarantees only for the monitored execution. It uses the RTE plug-in, GMP integers, and a shadow memory, and it skips annotations that a static analyzer has already proved. Quantifiers must be bounded to be executable.
