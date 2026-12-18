# ProVerif (site) — Inria, Bruno Blanchet (raw capture)

> Source: https://bblanche.gitlabpages.inria.fr/proverif/
> Publisher: Inria (Bruno Blanchet) · Date: undated
> Captured: 2026-12-16 via `python3 -I tools/fetch_text.py` (condensed paraphrase). Home page only; the manual was not read.

- ProVerif is an automated tool for symbolic protocol verification, in the Dolev-Yao model (a model where the attacker controls the network but cannot break crypto).
- It has been used to verify and improve Signal (proscript-messaging), TLS (reftls), avionic protocols (ARINC 823), and internet voting.
- It supports many protocols, for reachability and equivalence properties. It uses a fast resolution algorithm based on Horn clauses. The page says ProVerif is "proven sound, stable, and extensively documented".
- Participants: Bruno Blanchet and Vincent Cheval. Former: Xavier Allamigeon, Ben Smyth, Marc Sylvestre. A mailing list and an online demo exist.
- Example 1: publish a free name `Foo` on a public channel `c`, with `Foo` and `Bar` both `[private]`. Queries `attacker(Foo)` and `attacker(Bar)`. ProVerif finds that the attacker knows `Foo` and not `Bar`.
- Example 2: a client/server handshake with symmetric encryption (`senc`, `sdec`), asymmetric encryption (`aenc`, `adec`), and signatures (`sign`, `checksign`), modeled with `fun` and `reduc` (rewrite rules for equations). The secret `s` is `[private]`, the query is `attacker(s)`, and processes are `clientA` and `serverB`. ProVerif automatically finds a person-in-the-middle attack on this handshake.
