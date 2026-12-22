# A Comprehensive Symbolic Analysis of TLS 1.3 — Cremers et al., CCS 2017 (raw capture)

> Source: https://publications.cispa.saarland/2657/ (redirects to the CISPA homepage; not used for text)
> Text read from the authors' project site: https://tls13tamarin.github.io/TLS13Tamarin/docs/tls13tamarin-draft21.pdf (page https://tls13tamarin.github.io/TLS13Tamarin/, hosted by the paper's authors). Author page: https://people.cispa.io/cas.cremers/research/security-protocol-standards/
> Publisher: ACM CCS '17, Dallas, 30 Oct - 3 Nov 2017 (doi 10.1145/3133956.3134063) · Date: 2017-10-30
> Captured: 2026-12-16 via `tools/fetch_text.py` on the PDF, pages 1-16 of 16. Read: abstract, introduction, contributions, results (section 5 parts), the authentication finding. Model sections 2-4 skimmed. (condensed).
> Note: the same site also hosts `docs/tls13tamarin.pdf`, which is a different paper (the 2016 draft-10 analysis, "Automated Analysis and Verification of TLS 1.3: 0-RTT, Resumption and Delayed Authentication"). It was not used here.

Authors: Cas Cremers (Oxford), Marko Horvat (MPI-SWS), Jonathan Hoyland (Royal Holloway), Sam Scott (Royal Holloway), Thyla van der Merwe (Royal Holloway).

## Abstract (paraphrase)

The authors build what they call the most comprehensive, faithful, and modular symbolic model of the TLS 1.3 draft 21 release candidate. They use the Tamarin prover to verify the security requirements stated in draft 21. The model covers all handshake modes. The analysis finds an unexpected behavior that the authors expect to weaken authentication guarantees in some implementations. They also publish a fully annotated version of the specification that shows which protocol elements were modeled and how.

## Contributions (section 1.1)

1. A symbolic model of draft 21 that covers all interactions of the handshake modes, including PSK-based resumption and 0-RTT. It is modular, and 0-RTT can be removed from the model.
2. Proofs for most of the stated security requirements: secrecy of session keys, perfect forward secrecy where applicable, peer authentication, and key compromise impersonation resistance. The paper also covers post-handshake authentication behavior.
3. The annotated specification plus the Tamarin models, released publicly (models in the `tls13tamarin/TLS13Tamarin` repository, `src/rev21`).

## Modeling notes

- Handshake modes: Diffie-Hellman (DHE), pre-shared key (PSK), PSK with DHE, PSK binder, session resumption via PSK, and zero round trip time (0-RTT) early data. Three post-handshake mechanisms: key update, post-handshake client authentication, and session resumption via PSK.
- Assumption: perfect cryptography (the authors note future work to relax it). Logjam-style attacks are not covered.
- Properties are Tamarin lemmas. Helper lemmas (sub-lemmas, typing lemmas, inductive lemmas) break proofs into smaller parts. A "lemma map" (Figure 7) shows which lemmas Tamarin proved automatically and which needed manual guidance in the interactive prover.
- Resources: the model takes over 10 GB of RAM just to load and can use 100 GB during a proof.
- Table 1 lists proven properties against lemma names, for example `entity_authentication` and `mutual_entity_authentication` (peer authentication), and `secret_session_keys_pfs`.

## Finding on post-handshake client authentication

- With post-handshake client authentication, the client may keep using a session before the server has received its authentication message. So the server can complete the handshake without the client being authenticated as the peer in the way strong authentication needs. The authors say even in mutually authenticated runs, a server cannot assume the client is authenticated for earlier data. The text says this "will inhibit strong authentication guarantees in some implementations" (a paraphrase of the abstract). The result was reported to the TLS Working Group. The author page says the work contributed to the IETF TLS 1.3 standard (RFC 8446).
- The tool version of Tamarin is not stated in the portions read.
