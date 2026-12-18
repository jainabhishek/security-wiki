# Charon: An Analysis Framework for Rust — Ho et al. (raw capture)

> Source: https://arxiv.org/abs/2410.18042
> Publisher: arXiv 2410.18042 (v3, 2025-05-30), cs.PL; authors Son Ho (Microsoft Azure Research), Guillaume Boisseau, Lucas Franceschino (Cryspen), Yoann Prak, Aymeric Fromherz (Inria), Jonathan Protzenko (Microsoft) · Date: 2024-10-23 (v1)
> Pages read: https://arxiv.org/abs/2410.18042 · https://arxiv.org/pdf/2410.18042
> Captured: 2026-12-16 via `tools/fetch_text.py` (abstract page, then the 15-page PDF; read abstract, introduction, sections 2.2, 2.3, 2.8, 3). Skimmed: sections 2.4 to 2.7 and related work. The PDF is marked DRAFT. Condensed paraphrase.

## Problem

- Many tools analyze, verify, or test Rust. Each re-implements the same plumbing: hooking into `rustc` and Cargo, reading the compiler's internal representations, and getting an AST fit for analysis. `rustc` exposes queries and tables optimized for speed, not a decorated AST.
- Rust is safer than C and C++, but not bug free. The paper counts 137 security advisories against Rust crates filed on RUSTSEC between 2024-01-01 and 2025-01-01. Causes: panics, design flaws, and memory bugs in `unsafe`.

## What Charon is

- A framework that gives analysis tools a clean, stable view of Rust programs. It works on MIR, where moves, copies, reborrows, and drops are explicit.
- Two views: ULLBC (Unstructured Low-Level Borrow Calculus), a control-flow graph with context and type information attached, and LLBC (Low-Level Borrow Calculus), a structured AST with loops and branches rebuilt by a Relooper-like control-flow reconstruction.
- Cleanup passes include ML-style pattern matches, one unified `panic` statement, and packing overflow checks with arithmetic. A consumer can choose which passes to use.
- Size: Charon is 18 kLoC. The `hax-frontend-exporter` crate (shared with the hax project) is 9 kLoC. Total effort: 2 person-years.
- Limits (section 2.3): no `dyn Trait`, generic associated types, trait aliases, `async`, or `impl` in return types. An untranslatable declaration is marked missing and the rest of the crate is still translated.

## Case studies (section 3)

- Rudra port: Rudra is a static analyzer for memory-safety bugs in `unsafe` Rust. The port took one day. On 6 popular crates from the original paper it re-found previously known vulnerabilities. Several original crates no longer compile because they lacked lock files.
- Constant-time taint analysis: a flow-, field-, and context-sensitive taint analysis on LLBC. Run on 88k lines of crypto code, including RustCrypto, a safe-Rust port of HACL*, and the libcrux ML-KEM implementation. It found no constant-time violations in those and re-found the KyberSlash timing attack in an earlier unverified ML-KEM version.
- Aeneas: the verification framework for safe Rust, and the original reason for Charon. Aeneas exports to several theorem provers.
- Eurydice: a Rust-to-C transpiler (about 5,000 lines of OCaml) that consumes LLBC.
- Charon is run on itself to generate its OCaml type definitions and readers.
- Third-party use: the Kani model checker added a ULLBC backend; RaRust (resource-bound analysis) used an earlier Charon.
