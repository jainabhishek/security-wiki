# Formal verification of the PQXDH Post-Quantum key agreement protocol for end-to-end secure messaging — Bhargavan et al. (raw capture)

> Source: https://www.usenix.org/conference/usenixsecurity24/presentation/bhargavan
> Publisher: USENIX Security 2024, pages 469-486 (Karthikeyan Bhargavan and Franziskus Kiefer of Cryspen; Charlie Jacomme of Inria Nancy; Rolfe Schmidt of Signal Messenger) · Date: 2024-08
> Pages read: https://www.usenix.org/conference/usenixsecurity24/presentation/bhargavan (abstract page) · https://www.usenix.org/system/files/usenixsecurity24-bhargavan.pdf (19 pages)
> Captured: 2026-12-16 via `tools/fetch_text.py` (abstract page, then PDF). Read in full: abstract, introduction, section 4, section 5.5, section 6, conclusion. Skimmed: sections 2, 3, 5.1 to 5.4, related work. Condensed paraphrase.

## What the paper does

- Signal added PQXDH (Post-Quantum Extended Diffie-Hellman) to give post-quantum forward secrecy on top of X3DH, to resist harvest-now-decrypt-later attacks. In Signal the KEM is Kyber (standardizing as ML-KEM). PQXDH runs alongside X3DH and serves tens of millions of users.
- The authors specify PQXDH and analyze it with two tools: ProVerif (symbolic model, finds attacks) and CryptoVerif (computational proofs). They ask whether PQXDH keeps X3DH's guarantees, gives post-quantum forward secrecy, and can run alongside X3DH.
- They report the first machine-checked analysis of a real-world post-quantum protocol, to their knowledge. Properties: mutual authentication and forward secrecy. Deniability is not analyzed.
- Findings: flaws in the version 1 spec. None is exploitable in the Signal app because of implementation choices. The team then worked with Signal to produce version 2, and each change was verified.

## Flaws in version 1 (section 4)

- Public key confusion attack: nothing in the spec distinguishes a KEM public key from an X25519 key. An attacker who swaps the two signatures can make Alex run KEM operations with a DH key, and the other way. Found when the CryptoVerif proof failed under standard assumptions; ProVerif then produced a concrete attack trace after the confusion was modeled. In Signal this is blocked because Kyber1024 and X25519 key sizes differ and each key has a one-byte algorithm prefix. The fix is a spec rule that requires disjoint formats. The paper notes that adding a secure component can downgrade a protocol.
- KEM re-encapsulation attack: IND-CCA security allows an attacker who compromised one KEM key to make a valid ciphertext for the same shared secret under another key of the same user. Fixing it needed an extra binding property of the KEM, which the authors define and prove for Kyber.
- Design considerations: KDF input confusion (a risk of cross-protocol confusion between X3DH with 4 DH secrets and PQXDH with 3 DH secrets plus a KEM secret, depending on `info` field choices); weak post-quantum forward secrecy (the signed last-resort KEM key and a one-time KEM key are indistinguishable to the sender).
- Attacks were found in minutes on a laptop (32 GB RAM).

## Limits of the proofs (section 5.5)

- Proofs hold only for the models. Signal reuses the long-term identity key for X25519 and XEdDSA signatures. The models assume two key pairs, so the key-reuse issue is left open.
- The CryptoVerif model covers compromise of long-term keys only, not ephemeral keys. Deniability is not modeled. Only PQXDH is modeled, not the whole ecosystem.

## Lessons (section 6)

- For hybrid post-quantum upgrades: mutually authenticate the added KEM key and ciphertext; keep domain separation between DH and KEM public keys; keep domain separation between the old and new protocol.
- Method: lack of domain separation makes the CryptoVerif proof fail, which signals a confusion attack. ProVerif's default primitives embed domain separation and miss such attacks until you model the confusion explicitly. Model as many compromises as possible in ProVerif first, then refine the queries.
- Models are available online. Standard ProVerif and CryptoVerif versions suffice.
