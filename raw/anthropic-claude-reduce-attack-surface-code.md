# Using Claude to reduce the attack surface of code — Anthropic Frontier Red Team (raw capture)

> Source: https://www.anthropic.com/research/attack-surface-reduction
> Publisher: Anthropic (Frontier Red Team; author Chris Rohlf) · Date: 2026-10-20
> Captured: 2026-12-16 via `tools/fetch_text.py` (condensed paraphrase).

## Argument

- Anthropic has published data that frontier models can find and exploit vulnerabilities. This post covers a defensive use: automated attack surface analysis and reduction. The model maps reachable code. Then people remove it, or gate it.
- Fixing individual bugs scales poorly, because one fix says nothing about the bugs that remain. Reducing reachability lowers the severity of unknown bugs, including ones under active attack. It does not remove the bugs.
- Software grows layers, dependencies, and features. Attackers study how code behaves in practice, not how its authors meant it to behave.
- Reduction moves code behind a gate: pre-authentication to post-authentication, 0-click to 1-click, on-by-default to explicit opt-in, first protocol message to deeper in the session state machine.

## Three methods

1. Default configuration: code reachable in the shipped default configuration that no default feature uses.
2. Configuration interaction: pairs of options that look fine alone but silently disable a security control or leave behavior undefined while code stays reachable.
3. Early reachability: complex, security-sensitive code that runs before a control such as authentication, without victim interaction, or before a protocol state transition.

## Study setup

- 25 open source projects, over five million lines of code, in C, C++, Java, PHP, and Python.
- Claude built an inventory of over 17,000 configuration options. 3,842 related to a security-relevant control or feature.
- Project categories: Public (10 projects; serve any reachable user or untrusted data), Gated (11; serve authenticated users), Private (4; serve the operator's own environment).

## Results

- 493 issues in total.
- All 11 Gated projects had unintentionally reachable code. This was not a large share of any project's lines. Counts for the Gated cohort: 93 unnecessary pre-authentication surfaces in the default configuration; 37 places where code ran or state was recorded before authentication; 61 configuration combinations that silently weakened a pre-authentication control.
- Configuration interaction: 162 security-sensitive combinations were accepted with no error or warning and no documented behavior. In 94, the combination silently turned off a security control. The other 68 were inconsistencies: a listener or login path stayed reachable though disabled; two settings conflicted and file order decided the winner; a protection did nothing while its code stayed reachable.
- A pattern in four unrelated projects: a deny rule written with a hostname or wildcard never matches when reverse DNS lookups are off, because the server only holds an IP address. The deny list fails open. Documentation mentioned the DNS dependency but not the fail-open result.
- A certificate case: a server set to require client certificates accepted anyone, because a second option meant to delay the check disabled it. This had been in the software for 21 years.
- A TLS case: the client-certificate option worked on most endpoints but was silently ignored on a few that loaded TLS settings under a different namespace. One form of the setting name worked everywhere. The shorter form that most examples use was dropped on those endpoints. Nothing was logged.

## Case study: OpenSSH

- In OpenSSH 10.4, about 4,500 lines of new, experimental ML-DSA-44 (post-quantum signature) code were reachable by an unauthenticated client in the default configuration, even when an administrator excluded the algorithm. sshd parsed the key first, and for certificates verified the CA signature, then checked whether the key type was allowed.
- Those 4,500 lines were about 16% of OpenSSH's own pre-authentication code in a default sshd.
- Anthropic reported this with patches. Release 10.5 moved the check before parsing.
- Claude then found two gaps in the 10.5 check. (1) The check read the algorithm name the client advertised, but the parser was chosen by a type string inside the key blob. A client could advertise `ssh-ed25519` and send an ML-DSA key. (2) For certificates, sshd deserialized the embedded CA public key and ran full signature verification for any supported algorithm before consulting the configuration. Every public key signature verifier in the binary was reachable by any client that completed key exchange.
- Anthropic built a proof of concept and worked with maintainers on a fix that puts the allow-list checks inside the parser. The fix removed about a fifth of the code an unauthenticated client could reach in a default build. OpenSSH 10.6 shipped the changes.
- Anthropic's lesson: OpenSSH is heavily audited, so unneeded reachability can survive anywhere.

## The reusable skill

- Anthropic combined the methods into one Claude skill and is working to add it to OSS-Scanner. It runs three passes. Each pass starts with an empty context window plus a short note from the prior pass.
- Pass 1: default-configuration reachable code unused by intended features. Pass 2: code before any hard gate (such as authentication) or before protocol state-machine entry. Pass 3: configuration combinations that switch off or degrade a control.
- In each pass, Claude inventories entry points and confirms each finding with a dynamic trace.
- For default-configuration findings it designs and implements a gate, then runs the project's own tests plus a black-box regression suite against the baseline. Modified builds must give identical results. A gate that would change non-default behavior goes to a human.
- For the other passes it proposes changes such as reordering a configuration check, adding a guard for state order, or rejecting the combination at configuration load.
- Other ideas: compare runtime logs with configuration to find unused parsers, legacy protocols, and dashboards to disable.
