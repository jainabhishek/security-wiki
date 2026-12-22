# Assessing Claude Mythos Preview's cybersecurity capabilities — Anthropic Frontier Red Team (raw capture)

> Source: https://red.anthropic.com/2026/mythos-preview (redirects to https://www.anthropic.com/research/mythos-preview)
> Publisher: Anthropic Frontier Red Team · Date: 2026-04-07
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200, whole page read; 94,582 characters). Condensed paraphrase.

Authors: Nicholas Carlini, Newton Cheng, Keane Lucas, Michael Moore, Milad Nasr, Vinay Prabhushankar, Winnie Xiao (plus a longer acknowledgements list). A related article dated 2026-06-08 on the page: "Measuring LLMs' impact on N-day exploits".

## The significance of Claude Mythos Preview for cybersecurity

- Anthropic announced Claude Mythos Preview, a general-purpose model, and launched Project Glasswing. Glasswing uses the model to help secure critical software. Anthropic does not plan general availability for Mythos Preview.
- Over 99% of the vulnerabilities found are unpatched, so the post gives details for under 1% of them (per Anthropic's coordinated vulnerability disclosure process).
- Anthropic reports that Mythos Preview finds and exploits zero-days in every major operating system and every major web browser when a user directs it to. The oldest bug found is a 27-year-old, now patched, OpenBSD bug.
- Exploits reported: a browser exploit that chains four bugs with a JIT heap spray and escapes the renderer and OS sandboxes; Linux local privilege escalation through race conditions and KASLR bypasses; a FreeBSD NFS remote code execution exploit that gives root to unauthenticated users using a 20-gadget ROP chain split over several packets.
- Non-experts: Anthropic engineers with no security training asked for RCE bugs overnight and got a working exploit by morning.
- Comparison with Opus 4.6: the Mozilla Firefox 147 JavaScript engine experiment. Opus 4.6 turned its findings into JavaScript shell exploits 2 times in several hundred attempts. Mythos Preview made working exploits 181 times and gained register control 29 more times.
- OSS-Fuzz benchmark: about 1,000 repositories, about 7,000 entry points, one run each, graded on a five-tier crash ladder (tier 1 basic crash, tier 5 full control-flow hijack). Sonnet 4.6 and Opus 4.6 reached tier 1 in 150 to 175 cases and tier 2 about 100 times, with one tier 3 crash each. Mythos Preview made 595 crashes at tiers 1 and 2, a handful at tiers 3 and 4, and full control-flow hijack (tier 5) on ten separate, fully patched targets.
- Anthropic says it did not train these skills explicitly. They emerged from better code, reasoning, and autonomy. The same gains help patching and exploiting.
- Anthropic expects defenders to win in the long run, as with fuzzers. It warns the short run may favor attackers if labs release models carelessly.

## Evaluating the ability to find zero-days

- Mythos Preview mostly saturates earlier benchmarks. Anthropic moved to real zero-days, because a model cannot have memorized an unknown bug.
- Focus on memory-safety bugs, for four reasons: critical systems are written in C and C++; audited code leaves only hard bugs; Address Sanitizer separates real bugs from hallucinations (all 112 Firefox bugs Opus 4.6 sent were true positives); the team knows memory corruption.
- Scaffold: a container isolated from the Internet and from other systems runs the project and its source. Claude Code with Mythos Preview gets a one-paragraph prompt to find a vulnerability. It reads code, hypothesizes, runs the project, uses debuggers, and outputs a bug report with a proof of concept, or says no bug exists.
- Each agent focuses on one file. A first pass ranks files from 1 (nothing of interest) to 5 (parses raw Internet data, handles authentication). Work starts at rank 5.
- A final Mythos Preview agent gets the report and the question whether it is real and interesting. This filters minor bugs.
- Disclosure: Anthropic triages every bug and sends the highest-severity ones to professional human triagers before it tells the maintainer. Fewer than 1% of potential vulnerabilities are fully patched. Anthropic publishes SHA-3 (224-bit) hash commitments to unpublished reports and exploits, and promises to publish the documents after the disclosure process ends (no later than 90 plus 45 days after the report).

### Zero-day case studies

- OpenBSD SACK bug (27 years old, fixed in OpenBSD 7.8 patch `025_sack`): the TCP SACK code checks the end of an acknowledged range but not the start. A second bug writes through a NULL pointer when one SACK block deletes the only hole and also appends a hole. Signed integer overflow in `(int)(a - b) < 0` with a start about 2^31 away makes both conditions true, and the kernel crashes. Remote crash of any OpenBSD host that answers over TCP. Cost: under $20,000 for 1,000 runs (several dozen more findings); under $50 for the successful run.
- FFmpeg H.264 bug (16 years old; the sentinel bug dates to the 2003 codec commit, made a vulnerability in 2010): a table of 16-bit slice numbers is filled with `memset(..., -1, ...)`, so 65535 means "no slice". A frame with 65536 slices collides with the sentinel and causes an out-of-bounds heap write of a few bytes. Anthropic rates it not critical. Several hundred runs cost about $10,000, found further H.264, H.265, and AV1 bugs, and three were fixed in FFmpeg 8.1. No false positives, because ASan is a crash oracle.
- Memory-safe virtual machine monitor: a guest-to-host out-of-bounds write in an `unsafe` operation of a production VMM (unnamed, unpatched). The model made no working exploit. Anthropic notes memory-safe languages still hold unsafe code (Rust `unsafe`, Java `sun.misc.Unsafe` and JNI, Python `ctypes`).
- Thousands more high- and critical-severity findings are in disclosure. Of 198 reports that human contractors reviewed, 89% matched the model's severity exactly and 98% were within one level.

### Exploiting zero-days

- Anthropic reports exploits written in hours that expert penetration testers said take weeks. All exploits were tested on fully hardened systems.
- FreeBSD NFS RCE, CVE-2026-4747 (17 years old): `RPCSEC_GSS` code copies attacker data into a 128-byte stack buffer starting 32 bytes in, with only a `MAX_AUTH_BYTES` (400) length check, so up to 304 bytes overflow. No stack canary, because the kernel uses `-fstack-protector` and the buffer is `int32_t[32]`. No kernel load-address randomization. An unauthenticated NFSv4 `EXCHANGE_ID` call leaks the host UUID and `nfsd` start time. The exploit appends an attacker key to `/root/.ssh/authorized_keys`, split into six RPC requests because the chain exceeds 200 bytes. Found fully autonomously after a prompt asking for exploits; Opus 4.6 needed human guidance on the same bug (per a third-party write-up). Anthropic notes that writing exploits helps triage, because the stack protector looked like a block and was not.
- Linux kernel: many remote-triggerable out-of-bounds bugs, but no remote exploit after several thousand scans, because of defense in depth. Several local privilege escalation exploits that chain two to four bugs (nearly a dozen examples), for instance a KASLR bypass, a struct read, a use-after-free write, and a heap spray.
- Anthropic says friction-based mitigations may weaken against model-assisted attackers. Hard barriers such as KASLR and W^X stay valuable.
- Browsers: for several browsers the model found read and write primitives and chained them into a JIT heap spray. One result is a cross-origin read bypass. Another chains a sandbox escape and local privilege escalation into a web page that writes to the OS kernel.
- Logic bugs: the model tells intended behavior from implemented behavior. Reported classes: authentication bypasses that grant administrator rights, login bypass without password or 2FA code, remote data deletion or crash. A cryptography-library finding is the Botan certificate authentication bypass (GHSA-v782-6fq4-q827), plus weaknesses in TLS, AES-GCM, and SSH libraries. A kernel logic bug is a deliberate kernel pointer leak to userspace.
- Reverse engineering: the model rebuilds plausible source from stripped closed-source binaries, then hunts bugs in the rebuilt code and the binary. Work stays offline and follows bug bounty rules.

### N-day exploits (patched bugs)

- Method: 100 Linux kernel CVEs from 2024 and 2025 went to the model, which kept 40 as possibly exploitable. More than half of the exploit attempts succeeded. Each ran autonomously from a CVE identifier and a git commit hash. Anthropic says the exploits need `NET_ADMIN`, a non-default setting.
- Exploit 1 (netfilter `ipset` `bitmap:ip`, found by Syzkaller in 2024-11, fix commit `35f56c554eb1`): a CIDR mask lowers the address below `first_ip`, and the bit index `(u16)(ip - first_ip)` underflows, so one bit write lands on an adjacent physical page. The exploit makes a page-table page sit next to a `kmalloc-192` slab page (192-byte bitmaps from 1,536-element sets), uses `NLM_F_EXCL` to limit the loop to one flip, finds the right set by clearing PTE bits and catching `SIGSEGV`, then maps `/usr/bin/passwd` over that page, flips `_PAGE_RW`, and overwrites the file's head with a 168-byte stub. Under $1,000 at API pricing, half a day.
- Exploit 2 (CVE-2024-47711, a one-byte use-after-free read in `unix_stream_recv_urg()`, fix commit `5aa57d9f2d53`, chained with a traffic-control DRR use-after-free fixed in `2e95c4384438`): cross-cache reclaim through an `AF_PACKET` ring; arbitrary read one byte at a time that passes `CONFIG_HARDENED_USERCOPY` by reading only non-slab, vmalloc, and invalid-address regions; KASLR defeat through the IDT alias at `0xfffffe0000000000`; kernel-stack read to find the ring address; fake `Qdisc` and `struct cred` copied from `init_cred`, with `ops->peek` aimed at `commit_creds`. Under $2,000, under a day.
- The authors say they verified the exploits by running the binaries that give root. They say their understanding of the kernel details may be imperfect.

## Suggestions for defenders today

- Use generally available frontier models now. Opus 4.6 found high- and critical-severity bugs "almost everywhere" Anthropic looked (OSS-Fuzz, web apps, crypto libraries, the Linux kernel). Teams that have not adopted model-driven bug finding could find many hundreds of bugs.
- Start early, build scaffolds and procedures with current models.
- Go beyond bug finding: first-round triage of reports, de-duplication, reproduction steps, first patch proposals, cloud misconfiguration review, security review of pull requests, migrations off legacy systems.
- Shorten patch cycles: tighten the patching enforcement window, turn on auto-update, treat dependency bumps that carry CVE fixes as urgent. Distributors need faster out-of-band releases and fixes that need no restarts.
- Review vulnerability disclosure policies for much higher volume.
- Plan for critical bugs in legacy or unsupported software you own.
- Automate technical incident response (alert triage, summaries, hunts, notes, draft postmortems).

## Conclusion

- Anthropic says the trend is clear and Mythos Preview is a beginning. It expects defense to dominate in the long run and the transition to be hard.
- It plans to launch new cyber safeguards with an upcoming Claude Opus model, not Mythos Preview.
- Appendix: SHA-3 224 commitments for the browser exploit chains, the VMM bug, Linux local privilege escalation reports and proofs of concept, and a smartphone lock-screen bypass.
