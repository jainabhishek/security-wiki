# OWASP Top 10:2025 — OWASP (raw capture)

> Source: https://owasp.org/Top10/2025/ (redirects to https://top10.owasp.org/2025/; introduction page: https://top10.owasp.org/2025/0x00_2025-Introduction/)
> Publisher: OWASP · Date: 2025-11 (release month from the manifest; the pages fetched show no date)
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200, condensed).
> Pages read: 12 of 12. https://top10.owasp.org/2025/ (landing), https://top10.owasp.org/2025/0x00_2025-Introduction/, and the ten category pages https://top10.owasp.org/2025/A01_2025-Broken_Access_Control/ through https://top10.owasp.org/2025/A10_2025-Mishandling_of_Exceptional_Conditions/ (each in full, including the mapped-CWE lists). Not read: the other front-matter pages (0x01 About OWASP, 0x02 What are Application Security Risks, 0x03 Establishing a Modern AppSec Program).

## The list

| ID | Category | Change from 2021 |
|----|----------|------------------|
| A01:2025 | Broken Access Control | stays #1; SSRF rolled in |
| A02:2025 | Security Misconfiguration | up from #5 |
| A03:2025 | Software Supply Chain Failures | new scope; expands A06:2021 Vulnerable and Outdated Components |
| A04:2025 | Cryptographic Failures | down from #2 |
| A05:2025 | Injection | down from #3 |
| A06:2025 | Insecure Design | down from #4 |
| A07:2025 | Authentication Failures | stays #7; renamed from "Identification and Authentication Failures" |
| A08:2025 | Software or Data Integrity Failures | stays #8 |
| A09:2025 | Security Logging & Alerting Failures | stays #9; "Monitoring" renamed "Alerting" |
| A10:2025 | Mishandling of Exceptional Conditions | new |

## What changed (Introduction)

- Two new categories and one consolidation. OWASP says it keeps its focus on root cause over symptom.
- A01: on average 3.73% of tested applications had one or more of the 40 CWEs in this category. SSRF is now part of it.
- A02: 3.00% of applications, 16 CWEs. The reason given: more application behavior is set by configuration.
- A03: expands "Vulnerable and Outdated Components" to compromises across the ecosystem of dependencies, build systems, and distribution infrastructure. 5 CWEs. It has the fewest occurrences in the data but the highest average exploit and impact scores from CVEs. The community survey voted it a top concern. OWASP thinks the thin data comes from testing difficulty.
- A04: 3.80% of applications, 32 CWEs.
- A05: 38 CWEs. The category runs from cross-site scripting (high frequency, low impact) to SQL injection (low frequency, high impact). It has the most CVEs.
- A06: OWASP sees noticeable improvement from threat modeling and more emphasis on secure design.
- A07: 36 CWEs. Standard authentication frameworks seem to help.
- A08: failure to keep trust boundaries and verify integrity of software, code, and data artifacts, at a lower level than A03.
- A09: the rename stresses alerting. OWASP says logging without alerting has minimal value for finding incidents.
- A10: 24 CWEs. Topics: improper error handling, logic errors, failing open, other abnormal conditions.

## Methodology

- "Data-informed, but not blindly data-driven". 12 categories were ranked from contributed data. 2 categories were promoted by a community survey. The text then says 8 of 10 come from data and 2 from the survey.
- Data covers more than 2.8 million applications from contributors including Bugcrowd, Contrast Security, Orca Security, Probely, Semgrep, Sonar, usd AG, Veracode, Wallarm, and others.
- Count method: for each CWE, count applications with at least one instance, not instance totals. 589 CWEs were analyzed (about 30 in 2017, almost 400 in 2021).
- 248 CWEs sit in the 10 categories, an average of about 25 per category. Minimum 5 (A03, A09). Cap of 40 per category (A01). MITRE's CWE dictionary had 968 entries at release.
- Exploit and impact scores come from CVSS data: about 175,000 CVE-to-CWE records from the NVD (up from 125,000 in 2021); 643 unique CWEs mapped to CVEs (up from 241). Almost 220,000 CVEs: 160,000 with CVSS v2, 156,000 with v3, 6,000 with v4.
- OWASP did not use CVSS v4 because its algorithm no longer gives separate Exploit and Impact scores. It plans to find a way later.
- OWASP explains why it uses categories and not a list of ten CWEs (as MITRE does): not every CWE exists in every language or framework, and one common weakness has several CWEs.

## Lead authors

Andrew van der Stock, Brian Glas, Neil Smithline, Tanya Janca, Torsten Gigler.

## Score-table columns (every category page)

Each category page has a table with: CWEs Mapped, Max Incidence Rate, Avg Incidence Rate, Max Coverage, Avg Coverage, Avg Weighted Exploit, Avg Weighted Impact, Total Occurrences, Total CVEs. Values below are in that order, after the CWE count.

| ID | CWEs | Max inc. | Avg inc. | Max cov. | Avg cov. | Exploit | Impact | Occurrences | CVEs |
|----|------|----------|----------|----------|----------|---------|--------|-------------|------|
| A01 | 40 | 20.15% | 3.74% | 100.00% | 42.93% | 7.04 | 3.84 | 1,839,701 | 32,654 |
| A02 | 16 | 27.70% | 3.00% | 100.00% | 52.35% | 7.96 | 3.97 | 719,084 | 1,375 |
| A03 | 6 | 9.56% | 5.72% | 65.42% | 27.47% | 8.17 | 5.23 | 215,248 | 11 |
| A04 | 32 | 13.77% | 3.80% | 100.00% | 47.74% | 7.23 | 3.90 | 1,665,348 | 2,185 |
| A05 | 37 | 13.77% | 3.08% | 100.00% | 42.93% | 7.15 | 4.32 | 1,404,249 | 62,445 |
| A06 | 39 | 22.18% | 1.86% | 88.76% | 35.18% | 6.96 | 4.05 | 729,882 | 7,647 |
| A07 | 36 | 15.80% | 2.92% | 100.00% | 37.14% | 7.69 | 4.44 | 1,120,673 | 7,147 |
| A08 | 14 | 8.98% | 2.75% | 78.52% | 45.49% | 7.11 | 4.79 | 501,327 | 3,331 |
| A09 | 5 | 11.33% | 3.91% | 85.96% | 46.48% | 7.19 | 2.65 | 260,288 | 723 |
| A10 | 24 | 20.67% | 2.95% | 100.00% | 37.95% | 7.11 | 3.81 | 769,581 | 3,416 |

Differences inside the OWASP pages themselves: the Introduction says A03 has 5 CWEs, A05 has 38, and A01 averages 3.73%. The category pages say 6 (the list on the page has 6), 37, and 3.74%. The A03 text says the category "has the highest average incidence rate at 5.19", while its table shows 5.72%.

## A01:2025 Broken Access Control

- Background: stays #1. All tested applications had some form of it. Highest number of occurrences in the data and second-highest CVE count. Notable CWEs: CWE-200, CWE-201, CWE-918 (SSRF), CWE-352 (CSRF).
- Description: access control makes sure users cannot act outside their permissions. Typical flaws: no deny by default; bypass by changing the URL, app state, or API requests; insecure direct object references (changing an account ID); missing checks on POST, PUT, DELETE of an API; privilege elevation; tampering with JWTs, cookies, or hidden fields; CORS that allows untrusted origins; forced browsing to privileged pages.
- How to prevent: enforce access control only in trusted server-side code or serverless APIs. Deny by default except for public resources. Build the access control once and reuse it. Models enforce record ownership. Domain models enforce business limits. Turn off directory listing and keep `.git` and backup files out of web roots. Log failures and alert on repeats. Rate limit APIs and controllers. Invalidate stateful sessions on the server at logout; keep stateless JWTs short-lived and use refresh tokens with OAuth revocation for long sessions. Use declarative toolkits. Developers and QA write access control tests.
- Scenarios: (1) a SQL call that trusts the `acct` request parameter, so an attacker swaps the account number; (2) forced browsing to an admin URL by an unauthenticated or non-admin user; (3) access control only in front-end JavaScript, bypassed with `curl`.
- Mapped CWEs (40) include: CWE-22/23/36 path traversal, CWE-59/61/65 link following, CWE-200, CWE-201, CWE-219, CWE-276, CWE-284, CWE-285, CWE-352, CWE-359, CWE-425 forced browsing, CWE-441 confused deputy, CWE-540 sensitive data in source code, CWE-548 directory listing, CWE-566, CWE-601 open redirect, CWE-639, CWE-732, CWE-749, CWE-862 missing authorization, CWE-863 incorrect authorization, CWE-918 SSRF, CWE-922, CWE-1275 SameSite.

## A02:2025 Security Misconfiguration

- Background: up from #5. All tested applications had some misconfiguration. OWASP ties the rise to more software that is highly configurable. Notable CWEs: CWE-16 Configuration, CWE-611 XXE.
- Description: a system, app, or cloud service is set up wrongly from a security view. Signs: missing hardening anywhere in the stack or loose cloud permissions; unneeded ports, services, pages, accounts, or privileges; unchanged default accounts; verbose errors and stack traces; new security features left off after upgrades; backward compatibility put first; insecure framework, library, or database settings; missing or weak security headers.
- How to prevent: a repeatable, automated hardening process, with development, QA, and production configured the same but with different credentials. A minimal platform with no samples or unused features. Review configuration with each patch cycle and review cloud storage permissions (for example S3). Segment the architecture (containers, security groups). Send security headers. Automate checks of the configuration in every environment, or check by hand at least once a year. Add a central handler for excessive error messages. Use identity federation, short-lived credentials, or platform roles instead of static keys in code, configuration, or pipelines.
- Scenarios: (1) sample apps with a default-password admin console left on the production server; (2) directory listing exposes compiled classes, which the attacker decompiles to find an access control flaw; (3) detailed error messages leak stack traces and component versions; (4) a cloud provider default shares storage with the Internet.
- Mapped CWEs (16): CWE-5, CWE-11, CWE-13, CWE-15, CWE-16, CWE-260 password in configuration file, CWE-315, CWE-489 active debug code, CWE-526, CWE-547, CWE-611 XXE, CWE-614, CWE-776, CWE-942, CWE-1004, CWE-1174.

## A03:2025 Software Supply Chain Failures

- Background: ranked #1 in the community survey with exactly 50% of respondents. The risk began in the 2013 list as "Using Components with Known Vulnerabilities" and now covers all supply chain failures. Hard to detect: only 11 CVEs are tied to its CWEs. The text says it has the highest average incidence rate in the data.
- Description: breakdowns or compromises in building, distributing, or updating software, often from vulnerable or malicious third-party code, tools, or dependencies. You are likely vulnerable if you: do not track the versions of all components, including transitive ones; run unsupported or out-of-date software; do not scan or follow security bulletins; have no change management for the supply chain (IDEs, extensions, repositories, registries, artifact storage); have not hardened each part with least privilege; have no separation of duties (no one person should write code and push it to production without another person's review); use components from untrusted sources; patch only monthly or quarterly under change control; do not test updated libraries; or run a CI/CD pipeline weaker than the systems it deploys.
- How to prevent: a patch management process that centrally generates and manages the SBOM; tracks transitive dependencies; removes unused dependencies; inventories versions with tools such as OWASP Dependency-Track, OWASP Dependency-Check, and retire.js; monitors CVE, NVD, and OSV; gets components only from trusted sources over secure links, preferring signed packages; chooses versions on purpose and upgrades only when needed; replaces unmaintained components or adds a virtual patch; updates CI/CD and IDE tooling; uses staged or canary rollouts. Track changes to CI/CD settings, repositories, sandboxes, IDEs, SBOM tooling, logging, SaaS integrations, artifact repositories, and container registries. Harden the code repository (no secrets, protected branches, backups), developer workstations, the build server (separation of duties, signed builds, environment-scoped secrets, tamper-evident logs), the artifacts (provenance, signing, time stamping, promote instead of rebuild, immutable builds), and infrastructure as code. Enable MFA and lock down IAM on all of them.
- Scenarios: (1) SolarWinds 2019, about 18,000 organizations affected; (2) the 2025 Bybit theft of $1.5 billion through wallet software that acted only when the target wallet was in use; (3) the 2025 `Shai-Hulud` npm worm: malicious package versions used a post-install script to steal data into public GitHub repositories and used found npm tokens to publish more malicious versions, reaching over 500 package versions; (4) component flaws run with application privileges: CVE-2017-5638 (Struts 2) and CVE-2021-44228 (Log4Shell).
- Mapped CWEs (6): CWE-447, CWE-1035, CWE-1104 unmaintained third-party components, CWE-1329, CWE-1357, CWE-1395 dependency on a vulnerable third-party component.

## A04:2025 Cryptographic Failures

- Background: down to #4. Covers missing, weak, or leaked cryptography. Three of the most common CWEs involve weak random number generation: CWE-327, CWE-331, CWE-1241, CWE-338.
- Description: encrypt all data in transit at the transport layer (CPU support and services such as Let's Encrypt removed the old cost objections). Decide what also needs encryption at rest and at the application layer (passwords, card numbers, health records, personal data, business secrets; GDPR, PCI DSS). Questions to ask: weak or old algorithms; default, weak, reused, or committed keys; missing key rotation; HTTPS not enforced; certificate chain not validated; IVs reused or ECB mode; passwords used as keys without a key derivation function; non-cryptographic randomness or weak seeds; MD5 or SHA1; padding oracles; algorithm downgrade. Refers to ASVS V11, V12, V14.
- How to prevent: classify data. Keep the most sensitive keys in a hardware or cloud HSM. Use well-trusted implementations. Do not store sensitive data you do not need (tokenize or truncate). Encrypt sensitive data at rest. TLS 1.2 or higher only, with forward secrecy, no CBC ciphers, and HSTS. Disable caching of sensitive responses (CDN, web server, Redis). No FTP or STARTTLS; avoid SMTP for confidential data. Hash passwords with Argon2, yescrypt, scrypt, or PBKDF2-HMAC-SHA-512 (bcrypt for legacy systems). Choose IVs to match the mode; never reuse an IV with a key. Use authenticated encryption. Generate keys with a CSPRNG. Avoid MD5, SHA1, CBC, and PKCS #1 v1.5. Plan for post-quantum cryptography so high-risk systems are safe by the end of 2030.
- Scenarios: (1) a site does not enforce TLS, so an attacker on a wireless network downgrades to HTTP and steals the session cookie; (2) a password database with unsalted or fast hashes is stolen through a file upload flaw and cracked with rainbow tables or GPUs.
- Mapped CWEs (32) include: CWE-261, CWE-296, CWE-319 cleartext transmission, CWE-321 hard-coded key, CWE-323, CWE-326, CWE-327, CWE-328, CWE-329, CWE-330, CWE-331, CWE-338, CWE-347, CWE-523, CWE-757 downgrade, CWE-759, CWE-760, CWE-916 weak password hash effort, CWE-1240.

## A05:2025 Injection

- Background: down from #3 to #5. All tested applications were tested for injection. Greatest number of CVEs of any category. Cross-site scripting (CWE-79) is high frequency and low impact, with more than 30,000 CVEs. SQL injection is low frequency and high impact, with more than 14,000 CVEs.
- Description: untrusted input reaches an interpreter (browser, database, command line) that runs part of it as commands. Vulnerable when input is not validated, queries are dynamic or not parameterized, ORM search parameters take unsanitized data, or hostile data is concatenated into queries or commands. Types: SQL, NoSQL, OS command, ORM, LDAP, Expression Language, OGNL. Detect with code review plus automated testing and fuzzing of every input; SAST, DAST, and IAST in CI/CD help. Prompt injection for LLMs is covered by the OWASP LLM Top 10 (LLM01:2025).
- How to prevent: keep data apart from commands. Preferred: a safe API that avoids the interpreter or is parameterized, or an ORM. Stored procedures can still be injectable if they concatenate or use `EXECUTE IMMEDIATE` or `exec()`. Fallbacks: positive server-side validation (not complete), escaping of special characters per interpreter (table and column names cannot be escaped). OWASP calls these fallbacks error-prone.
- Scenarios: (1) string concatenation in a SQL query with `id`, attacked with `' OR '1'='1`; (2) an HQL query built by concatenation is still injectable; (3) `nslookup` run through `Runtime.exec` with a user domain, attacked with `example.com; cat /etc/passwd`.
- Mapped CWEs (37) include: CWE-20, CWE-74, CWE-77, CWE-78 OS command, CWE-79 XSS, CWE-89 SQL, CWE-90 LDAP, CWE-94 code injection, CWE-95 eval, CWE-113 response splitting, CWE-116, CWE-470 unsafe reflection, CWE-564, CWE-643 XPath, CWE-917 expression language.

## A06:2025 Insecure Design

- Background: down from #4 to #6. OWASP sees noticeable gains in threat modeling and secure design since the category started in 2021. It calls for work before code (requirements and design), and covers business logic flaws such as undefined unwanted state changes. Notable CWEs: CWE-256, CWE-269, CWE-434, CWE-501, CWE-522.
- Description: "missing or ineffective control design". A design flaw differs from an implementation defect: root cause, time in the lifecycle, and fix differ. A perfect implementation cannot fix a flawed design. Three parts: requirements and resource management (agree protection needs for confidentiality, integrity, availability, authenticity; tenant separation; budget for all of it); secure design (threat modeling in refinement sessions, flow and failure states in each story); a secure development lifecycle (paved road, secure component library, tooling, post-mortems, early help from security staff, OWASP SAMM). Developer self-responsibility matters.
- How to prevent: establish a secure development lifecycle with AppSec staff; keep a library of secure design patterns or paved-road components; threat model critical parts (authentication, access control, business logic, key flows); use threat modeling to teach; put security language in user stories; add plausibility checks in every tier; write unit and integration tests for use cases and misuse cases; separate tiers on the system and network; separate tenants by design.
- Scenarios: (1) a credential recovery flow with security questions, which NIST 800-63b, ASVS, and the Top 10 reject; (2) a cinema chain with group discounts lets an attacker book 600 seats across all cinemas in a few requests; (3) a retailer with no bot defense lets scalpers buy graphics cards at launch.
- Mapped CWEs (39) include: CWE-73, CWE-256, CWE-269, CWE-311 missing encryption, CWE-362 race condition, CWE-434 unrestricted upload, CWE-444 request smuggling, CWE-501 trust boundary violation, CWE-522, CWE-602 client-side enforcement of server-side security, CWE-653, CWE-656, CWE-657 violation of secure design principles, CWE-799, CWE-841, CWE-1021, CWE-1125 excessive attack surface.

## A07:2025 Authentication Failures

- Background: stays #7, renamed to match its 36 CWEs. Standard frameworks help but did not move the rank. Notable CWEs: CWE-259, CWE-297, CWE-287, CWE-384 session fixation, CWE-798 hard-coded credentials.
- Description: the system accepts an invalid or wrong user as legitimate. Weak if the app allows: credential stuffing and hybrid password attacks (incrementing leaked passwords, for example Password1!, Password2!); brute force; default or weak passwords; accounts created with breached passwords; knowledge-based recovery; plain text, encrypted, or weakly hashed passwords; missing or weak MFA or MFA fallbacks; session IDs in the URL or reused after login; sessions not invalidated at logout or idle (mainly SSO tokens); credentials with unchecked scope or audience.
- How to prevent: enforce MFA where possible. Support password managers. No default credentials, especially admin. Check new passwords against the top 10,000 worst list and against breached lists (for example haveibeenpwned.com). Follow NIST 800-63b section 5.1.1. Do not force routine password rotation, but force a reset on suspected breach. Use the same messages for all outcomes to stop account enumeration. Limit or delay failed logins without causing denial of service; log failures and alert on attacks. Use a server-side session manager that issues a new high-entropy ID after login, keeps it out of the URL, stores it in a secure cookie, and invalidates it at logout, idle timeout, and absolute timeout. Prefer a well-tested premade identity system. For JWTs, check the `aud` and `iss` claims and the scopes.
- Scenarios: (1) credential stuffing, including hybrid attacks such as Winter2025 to Winter2026; (2) password-only authentication, where rotation and complexity rules lead users to reuse and weaken passwords; (3) a session on a public computer that stays open because the tab was closed without logout, or an SSO session that single logout does not end.
- Mapped CWEs (36) include: CWE-259, CWE-287, CWE-288 bypass by alternate path, CWE-294 capture-replay, CWE-295 certificate validation, CWE-306 missing authentication, CWE-307 excessive authentication attempts, CWE-308 single-factor authentication, CWE-384, CWE-521 weak password requirements, CWE-613 insufficient session expiration, CWE-640 weak password recovery, CWE-798, CWE-1392 default credentials.

## A08:2025 Software or Data Integrity Failures

- Background: stays #8, name changed from "Software and Data Integrity Failures". It is about trust boundaries and integrity checks at a lower level than A03: assumptions about updates and critical data made without verification. Notable CWEs: CWE-829, CWE-915, CWE-502.
- Description: code and infrastructure that treat untrusted code or data as trusted. Examples: plugins, libraries, or modules from untrusted repositories or CDNs; a CI/CD pipeline with no integrity checks in or out; updates downloaded and applied without a signature; serialized objects that an attacker can change.
- How to prevent: digital signatures to verify source and integrity. Consume only trusted repositories (npm, Maven) and host an internal vetted repository if risk is high. Review code and configuration changes. Segregate, configure, and control access to the CI/CD pipeline. Never use unsigned or unencrypted serialized data from untrusted clients without an integrity check or signature.
- Scenarios: (1) a DNS alias maps a support provider to `support.myCompany.com`, so cookies for `myCompany.com` go to the provider; (2) routers and firmware update without signature checks; (3) a developer downloads an unsigned package from a random website and it holds malicious code; (4) Java deserialization: a React and Spring Boot app passes serialized user state back and forth, and an attacker spots the `rO0` signature and gets remote code execution with a deserialization scanner.
- Mapped CWEs (14): CWE-345, CWE-353, CWE-426, CWE-427, CWE-494 download of code without integrity check, CWE-502, CWE-506, CWE-509, CWE-565, CWE-784, CWE-829, CWE-830, CWE-915, CWE-926.

## A09:2025 Security Logging and Alerting Failures

- Background: stays #9; the name now stresses alerting that causes action. It is always under-represented in data and was voted into the list by the community survey for the third time. It is hard to test and has little CVE data. Covers log output encoding (CWE-117), sensitive data in logs (CWE-532), and insufficient logging (CWE-778).
- Description: without logging and monitoring attacks go unseen, and without alerting response is slow. Failures: login events, failed logins, and high-value transactions not logged or only partly logged; unclear logs for warnings and errors; no log integrity protection; logs not monitored; logs stored only locally; no alert thresholds or escalation; DAST or penetration tests raise no alert; no real-time detection; logs visible to users or attackers; sensitive data (PII, PHI) in logs; log injection from unencoded data; unhandled errors that never reach the log; outdated alert use cases; too many false positives; missing playbooks.
- How to prevent: log login, access control, and server-side validation failures with enough user context, and keep them long enough for forensics. Log every security control, success and failure. Use formats that log tools read. Encode log data. Give all transactions an audit trail with integrity controls, such as append-only tables. Roll back and restart any transaction that errors; always fail closed. Alert on suspicious behavior. Build monitoring use cases and playbooks for the security operations center. Add honeytokens (decoy records and identities) for almost no false positives. Behavior analysis and AI can lower false positives. Adopt an incident response plan such as NIST 800-61r2 or later. Tools named: OWASP ModSecurity Core Rule Set, the ELK stack.
- Scenarios: (1) a children's health plan breach of more than 3.5 million records found by an outside party, not by monitoring; (2) an Indian airline breach at a cloud provider with more than ten years of passenger data; (3) a European airline GDPR breach of about 400,000 payment records that led to a 20 million pound fine.
- Mapped CWEs (5): CWE-117, CWE-221, CWE-223, CWE-532, CWE-778.

## A10:2025 Mishandling of Exceptional Conditions

- Background: new in 2025, with 24 CWEs. Covers improper error handling, logic errors, failing open, and similar abnormal conditions. Some CWEs were earlier filed as general code quality. Notable CWEs: CWE-209, CWE-234, CWE-274, CWE-476, CWE-636.
- Description: the program fails to prevent, detect, or respond to unusual situations. Causes: weak input validation; error handling only at a high level instead of where the error occurs; unexpected memory, privilege, or network states; inconsistent or missing exception handling. Results: logic bugs, overflows, race conditions, fraudulent transactions, and state, resource, timing, authentication, and authorization problems.
- How to prevent: catch each error where it happens and handle it: tell the user clearly, log it, and raise an alert where fitting. Roll back the whole transaction and start again (fail closed); partial recovery is where unrecoverable mistakes come from. Add rate limits, quotas, and throttling, because nothing should be limitless (denial of service, brute force, large cloud bills). Consider reporting repeated identical errors as statistics. Use strict input validation, one central error handler, and a global exception handler, the same way across the organization.
- Scenarios: (1) file upload exceptions that do not release resources, so each error locks more until resources run out; (2) full database errors shown to the user, used as reconnaissance for better SQL injection; (3) an interrupted multi-step transaction (debit, credit, log) that is not rolled back, so an attacker can drain an account.
- Mapped CWEs (24): CWE-209, CWE-215, CWE-234, CWE-235, CWE-248 uncaught exception, CWE-252 unchecked return value, CWE-274, CWE-280, CWE-369, CWE-390, CWE-391, CWE-394, CWE-396, CWE-397, CWE-460, CWE-476, CWE-478, CWE-484, CWE-550, CWE-636 failing open, CWE-703, CWE-754, CWE-755, CWE-756.
