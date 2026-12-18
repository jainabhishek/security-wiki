# Aristotle Expands Into Rust — Harmonic (raw capture)

> Source: https://www.harmonic.fun/news/aristotle-rust-verification/
> Publisher: Harmonic (Company news) · Date: 2026-11-16
> Captured: 2026-12-16 via `tools/fetch_text.py` (condensed paraphrase).

## Announcement

- Harmonic adds Rust support to Aristotle, its AI prover. It builds on earlier support for C and Verilog.
- Harmonic states the goal: prove that Rust code has no undefined behavior and does what its spec says, including inside `unsafe` blocks.
- For a C-to-Rust rewrite, Aristotle can prove that the new code behaves the same as the original.
- CEO Tudor Achim says Rust is where much critical new code is written, and AI increasingly writes it.

## Why Harmonic targets Solana programs

- Rust runs cloud, security, automotive, aerospace, and finance software. It is the base of Solana smart contracts.
- Smart-contract transactions cannot be undone, so one missed bug can lose hundreds of millions of dollars.
- Harmonic contrasts manual audits, which go out of date at once, with Aristotle running on every new line of code across all possible inputs.

## Results Harmonic reports

- Manifest (open-source order book on Solana): Aristotle proved 28 results about the whole order book, including that a valid swap goes through. It also found a rounding bug that the team has since fixed.
- Project 0 (prime broker): Aristotle proved the books stay consistent through deposits, withdrawals, borrows, repayments, and liquidations, in any order.
- Harmonic partners with the Solana Foundation to support established Solana programs and new builders. Ludo Galabru of the Solana Foundation is quoted.

## Availability

- "Aristotle for Rust is available today" at aristotle.harmonic.fun, with self-serve consumption-based pricing. Volume pricing, dedicated support, and custom deployment go through bd@harmonic.fun.
- The post gives no spec language, no proof-assistant name, and no list of Rust features that Aristotle supports.
