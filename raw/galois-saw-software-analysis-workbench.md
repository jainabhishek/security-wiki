# SAW: The Software Analysis Workbench (Galois docs) — Galois (raw capture)

> Source: https://tools.galois.com/saw
> Publisher: Galois · Date: 2024-12-09 (page metadata; page footer says "Last updated 1 year ago")
> Captured: 2026-12-16 via `tools/fetch_text.py` (landing page, full text). Condensed paraphrase. The tutorials and manual pages were not read.

- SAW formally verifies properties of code written in C, Java, Rust, and Cryptol. It uses SAT and SMT solvers for automation. It has a scripting language, SAWScript, plus an RPC API and a Python client library (`saw-client` on PyPI).
- Claims: SAW can show a program works on all inputs, not only tested ones, and finds counterexamples when code disagrees with its spec. Cryptol and SAW automate the most time-consuming parts of verification.
- How it works: symbolic execution turns code into formal models. It runs code on symbolic inputs, unrolls loops, and builds a circuit representation. Galois says this suits code with bounded loops, such as cryptographic code.
- Cryptol is Galois's domain-specific language for high-level specs of cryptographic algorithms. The most common use is proving that a production implementation in C or Java is equivalent to a Cryptol spec.
- Galois reports using SAW on AES, SHA, and ECDSA implementations, and on libgcrypt and Bouncy Castle. With Amazon, Galois used SAW to prove the HMAC implementation in s2n.
- SAW is open source from the start (repository `GaloisInc/saw-script`). Galois argues open tools can be verified independently by a broad user base.
