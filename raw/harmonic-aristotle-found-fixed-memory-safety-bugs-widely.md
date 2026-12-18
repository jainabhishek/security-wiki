# Aristotle found and fixed memory safety bugs in widely used C projects — Harmonic (raw capture)

> Source: https://www.harmonic.fun/aristotle/case-studies/c-memory-safety/
> Publisher: Harmonic · Date: 2026-11 per manifest (the page shows no date)
> Captured: 2026-12-16 via `tools/fetch_text.py` (condensed paraphrase). Whole page read. Linked commits and Aristotle runs were not opened.

## Claim

- Harmonic says Aristotle analyzed widely deployed C projects, found bugs in every one while trying to prove memory safety, suggested fixes, and proved that the fixed code hits no undefined behavior or failed assertions. Harmonic worked with maintainers to get each fix accepted upstream.

## What testing does not reach

- Each bug needs a special input. Examples: a sysstat data file that lists the same activity 44 times; two valid libmbus replies where the first says more data follows and the second is another type (for example an error); a cracklib account whose full name contains a 512-character word.
- Harmonic says fuzzers find only what they stumble on, sanitizers only report on code a test runs, and a proof covers every input in scope. When a proof fails, Aristotle returns a compiling C program that reproduces the bug.

## Findings (all listed as Fixed)

- sysstat 12.8.0 and `master`: out-of-bounds write (CWE-787) in `check_file_actlst()`, reached by `sar -f`. A crafted data file writes past a global array into adjacent globals. Bug commit 02167224; patch ea7744be.
- libmbus 0.10.4 and earlier: double free (CWE-415) with a use-after-free read (CWE-416) in `mbus_sendrecv_request()`. Bug commit 057ab631; patch 13a6f844.
- dtc / libfdt 1.7.1 through 1.8.1: out-of-bounds write (CWE-787) and read (CWE-125) in `overlay_update_local_node_references()` and `overlay_update_node_conflicting_references()`. A crafted overlay gives a four-byte read-modify-write at an attacker-chosen offset and still passes `fdt_check_full()`. libfdt is vendored into the Linux kernel, U-Boot, QEMU, Xen, and OpenSBI. Bug commit ce51dcbd; patch 42980898, with regression test `tests/overlay_bad_fixup_local_fixups_offset.dts`.
- cracklib 2.10.0 through 2.10.3: stack out-of-bounds write (CWE-787) in `Mangle()` (a 512-character word in an account's full name overflows a 1024-byte stack buffer when a password is checked); `Reverse()` out-of-bounds pointer arithmetic; `Pluralise()` out-of-bounds read (`string[-1]`, CWE-125); `MatchClass()`, `Char2Int()`, `CRACK_TOLOWER/CRACK_TOUPPER` pass a negative `char` to `<ctype.h>`. Bug commit 34a5d20b; patches are pull requests #129 to #132. cracklib is a default dependency on RHEL and Fedora.
- Each finding has a before run ("Initial run") and an after run ("Fix check") in Aristotle.

## Workflow offered

1. Give Aristotle your C code and the behavior it should satisfy.
2. Aristotle finds bugs and returns a compiling C program that reproduces each.
3. Aristotle suggests fixes and proves the fixed code has no undefined behavior or failed assertions.

The page does not name the proof system, the specification form, the tool versions, or the assumptions behind "does not hit any undefined behavior".
