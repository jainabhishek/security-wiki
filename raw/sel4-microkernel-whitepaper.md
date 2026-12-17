# The seL4 Microkernel: An Introduction (whitepaper) — seL4 Foundation (raw capture)

> Source: https://sel4.systems/About/seL4-whitepaper.pdf
> Publisher: seL4 Foundation · Date: Revision 1.4.1 of 2026-07-17 (author: Gernot Heiser)
> Captured: 2026-12-16 via `python3 -I tools/fetch_text.py` (PDF text, 37 pages). Chapters 1 to 4 (including the verification chapter), the deployment chapter (7), and the conclusion (8) were read; the real-time and performance chapters (5 and 6) were skimmed. Condensed paraphrase.

## Abstract and scope

- Introduction to what seL4 is and is not, its assurance story, security and safety features, performance, and usage including "incremental cyber retrofit" of legacy systems. Licensed CC BY-SA 4.0.

## Chapter 1: What is seL4

- seL4 is an operating-system microkernel in the L4 family (mid-1990s roots). It is also a hypervisor that runs guest OSes such as Linux. It has nothing to do with SELinux.
- Foundation claims: a formal, machine-checked proof of implementation correctness (first OS kernel with a code-level proof; Klein et al., 2009); further proofs of security enforcement (Klein et al., 2014), giving confidentiality, integrity, and availability in a correctly configured system; capability-based fine-grained access control; the only OS that is both capability-based and formally verified; complete and sound worst-case execution time (WCET) analysis; mixed-criticality support; fastest microkernel. Heiser calls it "the world's most secure OS" as a "defensible claim".

## Chapter 2: microkernel and hypervisor, not an OS

- Monolithic kernel (Linux, about 20 million lines of source, tens of thousands of bugs by estimate) versus microkernel (about 10,000 lines of kernel code, three orders of magnitude smaller). The trusted computing base (TCB) is the part that must be correct for security.
- The microkernel provides isolation and a protected procedure call (PPC) between sandboxes, enforced at exported entry points for authorized clients. OS services run as ordinary programs in sandboxes, so a compromised server stays contained.
- Biggs et al., 2018: of known critical Linux compromises, 29% would be fully eliminated by a microkernel design and another 55% mitigated below critical.

## Chapter 3: Verification

- Functional correctness: a formal specification in higher-order logic (HOL); the C implementation is proved a refinement of it (its behaviors are a subset of the abstract model's). Tool: Isabelle/HOL; a C parser written in Isabelle defines the semantics of a restricted, well-defined subset of C. This rules out stack smashing, null-pointer dereference, code injection, control-flow hijacking.
- Translation validation: protects against compiler bugs or a malicious compiler (Thompson's trusting-trust attack). The compiled binary (GCC output) is proved a correct translation of the proved C, by an automatic toolchain: ISA formalizations (L3 RISC-V, L3 Arm of Fox and Myreen), a HOL4 disassembler into a graph language, rewrite rules, and SMT solvers on small chunks. The C assumptions drop out of the trust base.
- Security properties proved on the abstract spec: confidentiality (no read or inference without read access), integrity (no modification without write access), availability (no entity blocks another's authorized use). They exclude timing: covert storage channels are ruled out, covert timing channels (such as Spectre) are not yet; integrity and availability proofs do not cover timeliness.
- Three assumptions: hardware behaves as expected; the specification matches expectations (gap between math and the physical world); the theorem prover is correct (Isabelle/HOL has a small core of a few 10,000 lines).
- Status: verified for multiple architectures (Arm, x86, RISC-V) to varying completeness; see the project status page.
- Microkit: a thin layer over seL4 with a static architecture. Abstractions: protection domain (PD), communication channel, protected procedure call (`ppcall()`), `notify()`, memory region; entry points `init()`, `notified()`, `protected()`. The system is described in a system description file (SDF), translated to CapDL (capability distribution language), and a generated init code builds exactly that state. libmicrokit was verified. The proofs about Microkit and CapDL were not complete at time of writing and used an older Microkit version. Timing channels are an open research problem.

## Chapter 4: Capabilities

- A capability is an immutable object reference plus access rights, like a "fat pointer"; invoking one is the only way to operate on a system object. Supports least privilege (POLA). The paper uses the confused deputy problem (a compiler writing to a billing file) as an example.

## Chapter 7: Deployment and incremental cyber retrofit

- Method: first put the whole legacy stack in a VM on seL4 (no security gain, a baseline), then break out components into separate PDs.
- Example: DARPA HACMS program, Boeing ULB autonomous helicopter. The team moved camera software to a second VM, the network stack to a native component, then other critical modules and GPS into separate PDs. The original system was readily hacked by DARPA's penetration testers. The end state held: attackers could compromise Linux but could not break out. The team demonstrated an attack in flight.

## Chapter 8: Conclusions

- The author says seL4 still defines the state of the art among verified OS kernels, and that most other verified kernels are "academic toys". These are the project's own claims.
