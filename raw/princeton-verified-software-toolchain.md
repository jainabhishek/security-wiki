# Verified Software Toolchain (VST) — Princeton (raw capture)

> Source: https://github.com/PrincetonUniversity/VST
> Publisher: Princeton (GitHub) · Date: undated (project page says "Last overhaul of this page: April 2013")
> Captured: 2026-12-16 via `python3 -I tools/fetch_text.py` (condensed paraphrase).
> Pages read: https://github.com/PrincetonUniversity/VST · https://vst.cs.princeton.edu

## Repository README

- VST is a Rocq (Coq) library. Contributors named include Andrew W. Appel, Lennart Beringer, Robert Dockins, Josiah Dodds, Aquinas Hobor, Jean-Marie Madiot, Gordon Stewart, Qinxiang Cao, Qinshi Wang, and others.
- Docs: project web page vst.cs.princeton.edu; the Verifiable C manual; Software Foundations volume 5 (Verifiable C); the book "Program Logics for Certified Compilers" (Appel et al., Cambridge University Press, 2014).
- Repository folders include `floyd` (proof automation), `veric` (the program logic), `msl`, `sha`, `hmacdrbg`, `hmacfcf`, `aes`, `tweetnacl20140427`, `concurrency`, `atomics`, `mailbox`, `compcert`, `examples`. Opam packages: `coq-vst`, `coq-vst-32`, `coq-vst-iris`, `coq-vst-zlist`. 7,748 commits, 521 stars, 106 forks.

## Project page

- Goal: machine-checked proofs that assertions at the top of the toolchain (static analyzers) hold for the machine-language program in its operating-system context.
- Challenges named: software is built from components in different languages; some parts need full proofs and others only safety proofs; reasoning happens on source but machine code runs, so the compiler must be proved correct; proofs about different properties and languages must be combined end to end.
- Answer: Verifiable C, a program logic for C. It is proved sound against the operational semantics of CompCert C. CompCert is proved correct against the assembly semantics of PowerPC, ARM, and x86.
- Research results listed: Verifiable C tools, a technical overview paper, the Mechanized Software Library for separation logic, VeriStar (certified entailment checker), VeriSmall (verified shape analysis).
- Security-related publications on the page: "Verified Correctness and Security of OpenSSL HMAC" (USENIX Security 2015); "Verified Correctness and Security of mbedTLS HMAC-DRBG" (CCS 2017); "Verification of a Cryptographic Primitive: SHA-256" (ACM TOPLAS 2015); "Modular Verification for Computer Security" (CSF 2016); "A verified messaging system" (OOPSLA 2017); "VST-Floyd" (Journal of Automated Reasoning 2018).
- Funding named: DARPA, AFOSR, NSF.
