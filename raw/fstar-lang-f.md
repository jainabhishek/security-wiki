# F* (site) — F* project (raw capture)

> Source: https://www.fstar-lang.org/ (redirects to https://fstar-lang.org/)
> Publisher: F* project (FStarLang) · Date: undated
> Captured: 2026-12-16 via `python3 -I tools/fetch_text.py` (condensed paraphrase). Home page only; code samples summarized, not copied.

## Pitch

- F* is "a proof-oriented language & verification framework". It combines functional programming, precise specifications, and machine-checked proofs. Features: dependent types, refinement types, automated proofs.
- Example shown: `list_append` with the return type refined so that the length of the result equals the sum of the input lengths. F* proves it for every input. The same source extracts to OCaml, F#, and C. Proofs and types erase, leaving ordinary code. The C output is reference-counted and specialized to `UInt32`.

## Agent workflow ("Proof Copilot")

- The site promotes "F* Proof Copilot", an agent plugin with F* and Pulse skills. Install in Copilot CLI: `copilot plugin install FStarLang/proof-copilot`. Install in Claude Code: `/plugin marketplace add FStarLang/proof-copilot`, then `/plugin install proof-copilot@proof-copilot`. The F* toolchain is installed separately.
- The page says: you choose the goal and review the specification; the agent proposes code and proofs; F* checks them.
- Three starting points: start small (list append), model existing code, build a system in F*. Warning on the page: "A proof about the model does not automatically verify the original implementation." Also: review the specification, "not just the green check"; F* proves the stated contract, while intent and assumptions need human review.
- Loop: review the specification, implement, verify, repair, extract.

## Pulse, Kuiper, PAL, PAL-CS

- Pulse: imperative and concurrent code with concurrent separation logic. Example: `multiply` by repeated addition with fractional permissions, a loop invariant, and a `decreases` clause. Pulse extracts to raw standalone C with no reference counting.
- Kuiper: builds on Pulse to reason about GPU memory and parallel execution; extracts to CUDA (example `vector_add`).
- PAL: verify existing C in place. Add `_requires`, `_ensures`, `_invariant` annotations; PAL translates the C to Pulse. Annotations vanish in a normal C build. The example proves product correctness and overflow freedom; the page says termination is not claimed.
- PAL-CS: the same for C#, with `[Ensures]` attributes and `Pal.Invariant` calls (example: insertion sort proved sorted and a permutation of the input).

## Agent-built projects, checked by F*

- Atlas: a verified TLS 1.3 client and server (FStarLang/atlas).
- HACL-Pulse: a verified classical and post-quantum crypto provider.
- Pulse Verified GC: a verified garbage collector for the OCaml runtime.
- AlgoStar: verified algorithms and data structures from CLRS.
- KuiperBench: verified GPU kernels for KernelBench.
- The page labels this section "Agent-written. Proof-checked." and "Human-guided agents".

## F* in production (as the page lists it)

- Project Everest.
- Windows and Azure: EverParse-generated parsers validate messages in the Hyper-V virtual networking stack.
- Firefox: HACL* supplies verified crypto to NSS.
- Python: HACL* supplies verified hash fallbacks for `hashlib` in Python 3.12 and later.
- Linux: HACL* Curve25519 code used by WireGuard.
- eBPF for Windows: EverParse-generated validators check IOCTL messages and ELF inputs.
- ElectionGuard C++ SDK: HACL* verified big-integer arithmetic.
- Tezos (Octez): HACL* and EverCrypt primitives.
- Mbed TLS: HACL* verified Curve25519.
