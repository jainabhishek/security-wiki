# Proofs are cheap now. Specs are next — GenProof (raw capture)

> Source: https://www.genproof.com/blog/quickproof
> Publisher: GenProof (blog) · Date: 2026-11-02
> Captured: 2026-12-16 via `tools/fetch_text.py` (condensed paraphrase).

## Thesis

- Two old barriers to proving software correct: the spec had to be written in a proof assistant language (Lean, Rocq), and the proofs were very long. GenProof says AI agents now remove the second barrier, and a proof checker rejects wrong proofs.
- The first barrier stays and matters more. The checker proves the stated theorem, not the theorem you meant. An agent that cannot find a proof may weaken the statement or add an assumption.

## QuickProof (GenProof's tool for C)

- You write the spec as a small C program that calls your library, like a property-based test.
- Three special functions: `nondet_*` (arbitrary input), `qp_assume` (restricts inputs), `qp_assert` (checks a result).
- Example spec: any byte string up to 4 KiB, compress then decompress, assert the output equals the input (`nondet_size`, `nondet_bytes`, `compress`, `decompress`, `memcmp`).
- Commands:
  1. `qp assemble` turns spec plus library into a Rocq theorem. It states that every `qp_assert` holds for every allowed input and that the code has no undefined behavior. The theorem is fixed before proof work starts.
  2. AI agents prove it in VST (Verified Software Toolchain, a Rocq framework for C from Princeton). They write function specs, loop invariants, and proofs. They may change only proof files.
  3. `qp verify` rebuilds the proof from a fresh clone. It checks that the statement is unchanged and that the proof uses only standard axioms.
- If the proof gets stuck, the agent looks for the input that breaks the property. The user gets a bug with a reproducer instead of a theorem.

## How the spec becomes a theorem

- For the spec's `main`, the only VST claim is no undefined behavior (including memory safety).
- Three environment specs: `nondet_*` returns only a value of the right type; `qp_assert(c)` requires `c` before the call; `qp_assume(c)` promises `c` after the call.
- The theorem rules out out-of-bounds access, use-after-free, double free, null dereference, uninitialized reads, division by zero, bad shifts, and signed overflow, in the library and in the spec.

## Findings GenProof reports

- GenProof wrote specs for dozens of popular C projects. For some, an AI translated documentation promises into specs and the team reviewed them. Trying to prove them exposed more than 300 bugs (list at bugs.genproof.com).
- Linux kernel: GenProof says it found a two-decade-old flaw, remotely exploitable to switch a device off, in code that Anthropic and Theorem had verified and called "almost fully correct". GenProof reported it as a CVE (no CVE ID in the post).
- Redis 8.10 listpack (redis issue 16078): the format allows two encodings of the entry length field at three lengths (16,383; 2,097,151; 268,435,455 bytes). Redis up to 8.6 wrote the longer one. A fix in 8.8 switched to the shorter one, but the same function reads old entries. Redis 8.8 and later misread entries written by 8.6 and earlier. With default settings the first read of such an entry (for example a 16,378-byte stream field) fails an assertion and stops the server. With full payload sanitization the server refuses to load the RDB snapshot. Upgrades, replica upgrades before primary, and dump restores can trigger it.
- Why tests and fuzzing missed it: tests use Redis's own writer, so a version reads what it wrote. A fuzzer would have to produce the longer encoding at one of three specific lengths, and the smallest such entry is almost 16 KiB.
- Other projects with bugs found: zstd, OpenSSL, Mbed TLS, LZ4, nginx, c-ares, nghttp2, nanopb, protobuf-c, musl.

## Comparison with OSS-Verify (Anthropic and Theorem)

- Anthropic and Theorem announced that Claude verified 239 entry points in 123 open-source libraries. Their statements concern the compiled RISC-V binary, so the compiler is not trusted.
- GenProof wrote QuickProof specs for six libraries from the public OSS-Verify release (zstd, OpenSSL, libpcap, zlib, Mbed TLS, coturn) and found bugs in all six. GenProof says none of its bugs contradicts a proved statement.
- GenProof's reading: the OSS-Verify statements are derived automatically from fuzz targets, which check for crashes and not for results. Example: the zstd `zstd_frame_info` fuzz target calls ten frame functions and discards the results. The proof says none crashes. `ZSTD_getDictID_fromFrame` returns the wrong value for skippable frames (zstd issue 4881).
- Proof size: the OSS-Verify proof of `zstd_frame_info` is about 450,000 lines of Rocq. GenProof's zstd proof is about the same size and covers 19 decoder properties. GenProof found more than 20 bugs and undefined-behavior cases in zstd.
- Tool is public: github.com/genproof/quickproof-public.
