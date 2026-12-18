# CBMC: Bounded Model Checking for Software — cprover.org (raw capture)

> Source: https://www.cprover.org/cbmc/
> Publisher: cprover.org / Diffblue (Daniel Kroening is the named contact) · Date: undated (live page; lists CBMC 6.8.0)
> Captured: 2026-12-16 via `tools/fetch_text.py` (condensed). Whole page read.

## About CBMC

- A bounded model checker for C and C++. Supports C89, C99, most of C11/C17, and most compiler extensions from gcc, clang, and Visual Studio. JBMC analyzes Java bytecode. For Rust the page says to use Kani.
- Checks memory safety (array bounds, safe pointer use), other forms of undefined behavior, and user assertions. Can also check C and C++ for I/O equivalence with other languages such as Verilog.
- Method: unwind the loops of the program and pass the resulting equation to a decision procedure.
- Platforms: most Linux flavors (packaged for Debian and Ubuntu), Windows, macOS. License: BSD 4-clause.
- Solvers: a built-in bit-vector solver based on MiniSat. External SMT solvers supported since version 3.3. Recommended (no order): Boolector, CVC5, Z3; they need separate installation and have their own licenses.

## News: CBMC version 6

- Checks for undefined behavior are on by default; use `--no-standard-checks` for the old default.
- `malloc` may return `NULL` by default; use `--no-malloc-may-fail` for the old default.
- A call to a function without a body now causes a verification error.
- Default verbosity is now 6; use `--verbosity 8` for the old default.

## Documentation and download

- The CPROVER Manual (tutorial and list of checked properties); CBMC slides; primary reference "A Tool for Checking ANSI-C Programs" (about 2000 citations); a list of applications.
- Downloads: Windows `cbmc-6.8.0-win64.msi`; Ubuntu 22.04 and 24.04 `.deb` packages for 6.8.0; `apt-get install cbmc` gives 6.6.0 on Debian trixie and Ubuntu 26.04, 6.4.1 on Ubuntu 25.04 (Ubuntu 20/22.04 repository package is 5.12, "more than a decade old"); Fedora `dnf install cbmc` gives 6.8.0 on Fedora 44, 6.7.1 on 43, 6.4.1 on 42; macOS `brew install cbmc` (command line only; needs Xcode Command Line Tools). For Verilog or SystemVerilog use EBMC.
- Research funding acknowledged (SRC, NSF, ONR, NRL, DARPA, ARO, GM Collaborative Research Lab at CMU).
