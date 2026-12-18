# OWASP Application Security Verification Standard (ASVS) 5.0.0 — OWASP (raw capture)

> Source: https://owasp.org/www-project-application-security-verification-standard/ (redirects to https://asvs.owasp.org/; PDF: https://github.com/OWASP/ASVS/raw/v5.0.0/5.0/OWASP_Application_Security_Verification_Standard_5.0.0_en.pdf)
> Publisher: OWASP · Date: 2025-05-30 (ASVS 5.0.0 "Published 30 May 2025", stable release)
> Captured: 2026-12-16 via `tools/fetch_text.py` (project page plus the 120-page PDF through `tools/pdftext.swift`; condensed). Licence of the standard: CC BY-SA 4.0.
> Pages read: PDF pages 1-24 in full (frontispiece, preface, scope, levels, how to use, use cases, assessment guidance, changes from v4.x); PDF pages 25-97 (chapters V1 to V17): every requirement table was parsed, the first 170 or so characters of each of the 345 requirements were read, and the full text was read for the ones paraphrased below; the chapter introductions of V1, V13, and V15 were read in full and those of the other chapters only in part; Appendix D in full. Not read: the reference lists at the end of each chapter and Appendices A (glossary), B (references), C (cryptography standards), and E (contributors). Chapter page numbers below are the printed page numbers (printed page = printed page + 2).

Project leads: Elar Lang, Josh C Grossman, Jim Manico, Daniel Cuthbert.

## What it is

- A list of application security requirements that architects, developers, testers, security professionals, tool vendors, and consumers use to define, build, test, and verify secure applications.
- 345 requirements in 17 chapters (70 at L1, 183 at L2, 92 at L3, counted from the requirement tables). A two-way mapping from v4.0 to v5.0 is provided. v5.0 follows v4.0 (2019) and v4.0.3 (2021).
- Uses: as a metric, as guidance for control developers, and in procurement.

## Principles behind 5.0

- Refined scope: requirements are rewritten to state the security goal (prevent a flaw) and not a particular implementation, and each explains why it exists.
- Documented security decisions: some requirements ask the organization to document a decision (for example, allowed file types, business rules, permissions). A separate requirement checks the implementation against the document. Documentation requirements sit in the first section of a chapter. The documentation can be a document or a shared code library.
- Updated levels (see below).
- Restructured and expanded content.

## Scope rules

- "Application" means the product being developed. ASVS gives security outcomes in the product. It does not prescribe lifecycle activities or how to build the CI/CD pipeline.
- WAFs, load balancers, and proxies can count as part of the application for controls that depend on them (caching, rate limiting, connection limits).
- Every requirement must have a demonstrable security impact, and must give a pass or fail result. The ASVS only has requirements ("must"), not recommendations ("should").
- Other OWASP projects cover implementation how-to (Cheat Sheet Series) and test how-to (Web Security Testing Guide).

## Verification levels

- Level 1: minimum requirements; first layer of defense; about 20% of requirements; designed to be a low barrier. Not necessarily testable by black-box testing.
- Level 2: most applications should aim here; about 50% of requirements are L2, so L2 compliance means about 70% of all requirements (all L1 and L2).
- Level 3: highest assurance; the final about 30%; defense in depth and hard-to-implement controls.
- Which level: organizations decide by risk. Example in the text: an early-stage startup that collects limited sensitive data may focus on Level 1; a bank would find it hard to justify less than Level 3.

## Chapter list (title, first page)

V1 Encoding and Sanitization (23), V2 Validation and Business Logic (28), V3 Web Frontend Security (32), V4 API and Web Service (38), V5 File Handling (41), V6 Authentication (44), V7 Session Management (52), V8 Authorization (56), V9 Self-contained Tokens (59), V10 OAuth and OIDC (61), V11 Cryptography (70), V12 Secure Communication (75), V13 Configuration (77), V14 Data Protection (81), V15 Secure Coding and Architecture (84), V16 Security Logging and Error Handling (88), V17 WebRTC (92). Appendices: A Glossary, B References, C Cryptography Standards (including post-quantum encryption standards), D Recommendations, E Contributors.

## Referencing

- Identifier format `<chapter>.<section>.<requirement>`, for example `1.2.5` (OS command injection: use parameterized OS queries or contextual command-line output encoding).
- Cite with the version: `v5.0.0-1.2.5` (lowercase `v`). Identifiers can change between versions. An identifier without a version means the latest content.
- Release scheme Major.Minor.Patch. Major: reorganized, new numbers, re-evaluation needed (4.0.3 to 5.0.0). Minor: requirements may be added or removed (5.0.0 to 5.1.0). Patch: requirements may only be removed or relaxed, so earlier compliance holds.
- Organizations are encouraged to make their own tailored fork that drops unused sections (GraphQL, WebSockets, SOAP) but keeps traceability of requirement numbers.
- Requirement lists are available as CSV, JSON, and DOCX.

## Using the standard, and changes from v4.x (printed pages 16-23)

- Uses named by the standard: security architecture guidance, a secure coding reference, a base for automated unit and integration tests, secure development training, and procurement ("must meet ASVS level X", with proof).
- Forking: choose a level or make a domain-specific fork. Start from Level 1 and move up by application risk. Keep traceability, so that passing 4.1.1 means the same in every version.
- OWASP does not certify vendors, verifiers, or software. A claim of official ASVS certification is not endorsed by OWASP.
- A verification report should state the scope, the level aimed for, every requirement checked, the exceptions, and fix guidance. Not-applicable requirements (for example session management in a stateless API) must be noted.
- Automation: DAST and SAST in the pipeline can cover basic requirements such as output encoding. They cannot check business logic and access control. The standard says "testable using automation != running an off the shelf tool". Application-specific unit and integration tests fill the gap.
- Penetration testing: black-box testing is discouraged. The standard asks for documentation- and source-led (hybrid) testing with access to developers.
- Changes from v4.0.3: 286 requirements in 4.0.3, 345 in 5.0.0. Only 11 are unchanged. 109 (38%) are no longer separate: 50 deleted, 28 removed as duplicates, 31 merged. Level 1 shrank from 128 of 278 requirements (46%) to 70 of 345 (20%). Level decisions now weigh risk reduction and effort, not black-box testability. Mappings to CWE and NIST SP 800-63 were dropped; a mapping to OWASP CRE is planned.
- New or restructured chapters: V10 OAuth and OIDC (new), V17 WebRTC (new), V9 Self-contained Tokens (split from session management), V3 Web Frontend Security, V15 Secure Coding and Architecture. Input validation moved next to business logic (V2). The old V1 Architecture chapter was removed and spread over other chapters.

## Chapters, sections, and requirements (V1 to V17)

Counts below come from parsing the requirement tables of the PDF: 345 requirements in total, 70 at L1, 183 at L2, 92 at L3. Per section, the IDs with levels are listed, then the requirements that matter most to a 20-to-200-person software company, paraphrased.


### V1 Encoding and Sanitization (printed page 23)

- **V1.1 Encoding and Sanitization Architecture.** IDs: 1.1.1 (L2), 1.1.2 (L2).
  - Key: 1.1.2 (L2): do output encoding as the last step before the interpreter, not earlier. 1.1.1 (L2): decode input to canonical form once, before validation. Store data in its original form, not HTML-encoded.
- **V1.2 Injection Prevention.** IDs: 1.2.1 (L1), 1.2.2 (L1), 1.2.3 (L1), 1.2.4 (L1), 1.2.5 (L1), 1.2.6 (L2), 1.2.7 (L2), 1.2.8 (L2), 1.2.9 (L2), 1.2.10 (L3).
  - Key: 1.2.4 (L1): use parameterized queries, ORMs, or equivalent for SQL, HQL, NoSQL, and Cypher, including in stored procedures. 1.2.5 (L1): protect OS calls with parameterized OS queries or contextual command-line encoding. 1.2.1 (L1): context-aware output encoding for HTML, attributes, CSS, and headers. Note: table and column names (for example ORDER BY) cannot be escaped.
- **V1.3 Sanitization.** IDs: 1.3.1 (L1), 1.3.2 (L1), 1.3.3 (L2), 1.3.4 (L2), 1.3.5 (L2), 1.3.6 (L2), 1.3.7 (L2), 1.3.8 (L2), 1.3.9 (L2), 1.3.10 (L2), 1.3.11 (L2), 1.3.12 (L3).
  - Key: 1.3.1 (L1): sanitize WYSIWYG HTML with a well-known library. 1.3.2 (L1): avoid `eval()` and dynamic code execution such as SpEL. 1.3.6 (L2): stop SSRF with an allowlist of protocols, domains, paths, and ports.
- **V1.4 Memory, String, and Unmanaged Code.** IDs: 1.4.1 (L2), 1.4.2 (L2), 1.4.3 (L2).
  - Key: 1.4.1 (L2): use memory-safe string and copy operations. 1.4.3 (L2): release memory and null freed pointers. Applies mainly to systems languages and unmanaged code; compiler flags can break the build on unsafe operations.
- **V1.5 Safe Deserialization.** IDs: 1.5.1 (L1), 1.5.2 (L2), 1.5.3 (L3).
  - Key: 1.5.1 (L1): configure XML parsers restrictively and disable external entities (XXE). 1.5.2 (L2): deserialize untrusted data with an allowlist of object types; never use mechanisms marked insecure on untrusted input.

### V2 Validation and Business Logic (printed page 28)

- **V2.1 Validation and Business Logic Documentation.** IDs: 2.1.1 (L1), 2.1.2 (L2), 2.1.3 (L2).
  - Key: 2.1.1 (L1): documentation defines input validation rules for each data item. 2.1.3 (L2): document business logic limits per user and global limits.
- **V2.2 Input Validation.** IDs: 2.2.1 (L1), 2.2.2 (L1), 2.2.3 (L2).
  - Key: 2.2.1 (L1): validate input by allowlist of values, patterns, or ranges. 2.2.2 (L1): enforce validation at a trusted service layer; client-side checks are only for usability.
- **V2.3 Business Logic Security.** IDs: 2.3.1 (L1), 2.3.2 (L2), 2.3.3 (L2), 2.3.4 (L2), 2.3.5 (L3).
  - Key: 2.3.1 (L1): enforce the expected order of steps in a business flow. 2.3.2 (L2): implement the documented business limits. 2.3.3 (L2): use transactions so an operation fully succeeds or rolls back. 2.3.5 (L3): require approval by more than one user for high-value flows.
- **V2.4 Anti‑automation.** IDs: 2.4.1 (L2), 2.4.2 (L3).
  - Key: 2.4.1 (L2): anti-automation controls against excessive calls (data theft, garbage data, quota exhaustion). 2.4.2 (L3): flows demand realistic human timing.

### V3 Web Frontend Security (printed page 32)

- **V3.1 Web Frontend Security Documentation.** IDs: 3.1.1 (L3).
  - Key: 3.1.1 (L3): documentation states which browser security features the application needs (HTTPS, HSTS, CSP, and similar) and what happens if a browser lacks them.
- **V3.2 Unintended Content Interpretation.** IDs: 3.2.1 (L1), 3.2.2 (L1), 3.2.3 (L3).
  - Key: 3.2.1 (L1): stop browsers rendering content in the wrong context (for example by checking `Sec-Fetch-*` headers, a CSP `sandbox` directive, or `Content-Disposition: attachment`). 3.2.2 (L1): use safe rendering such as `textContent` for text. 3.2.3 (L3): avoid DOM clobbering.
- **V3.3 Cookie Setup.** IDs: 3.3.1 (L1), 3.3.2 (L2), 3.3.3 (L2), 3.3.4 (L2), 3.3.5 (L3).
  - Key: 3.3.1 (L1): cookies have `Secure` and a `__Secure-` or `__Host-` name prefix. 3.3.4 (L2): cookies not meant for scripts, such as session tokens, have `HttpOnly`. 3.3.2 (L2): set `SameSite` to suit each cookie.
- **V3.4 Browser Security Mechanism Headers.** IDs: 3.4.1 (L1), 3.4.2 (L1), 3.4.3 (L2), 3.4.4 (L2), 3.4.5 (L2), 3.4.6 (L2), 3.4.7 (L3), 3.4.8 (L3).
  - Key: 3.4.1 (L1): send `Strict-Transport-Security` on all responses with a max age of at least 1 year (all subdomains from L2). 3.4.2 (L1): CORS `Access-Control-Allow-Origin` is a fixed value or checked against an allowlist. 3.4.3 (L2): send a `Content-Security-Policy`. 3.4.4 (L2): `X-Content-Type-Options: nosniff`. 3.4.6 (L2): CSP `frame-ancestors` on every response.
- **V3.5 Browser Origin Separation.** IDs: 3.5.1 (L1), 3.5.2 (L1), 3.5.3 (L1), 3.5.4 (L2), 3.5.5 (L2), 3.5.6 (L3), 3.5.7 (L3), 3.5.8 (L3).
  - Key: 3.5.3 (L1): sensitive actions use POST, PUT, PATCH, or DELETE, not safe methods like GET. 3.5.1 (L1): protect cross-origin requests that do not rely on CORS preflight (for example with anti-forgery tokens). 3.5.5 (L2): `postMessage` handlers discard messages from untrusted origins.
- **V3.6 External Resource Integrity.** IDs: 3.6.1 (L3).
  - Key: 3.6.1 (L3): host scripts, CSS, and fonts externally (for example on a CDN) only if static and versioned and checked with Subresource Integrity, or with a documented decision.
- **V3.7 Other Browser Security Considerations.** IDs: 3.7.1 (L2), 3.7.2 (L2), 3.7.3 (L3), 3.7.4 (L3), 3.7.5 (L3).
  - Key: 3.7.1 (L2): use only supported client-side technologies. 3.7.2 (L2): redirect users to other domains only to allowlisted destinations. 3.7.4 (L3): add the domain to the HSTS preload list.

### V4 API and Web Service (printed page 38)

- **V4.1 Generic Web Service Security.** IDs: 4.1.1 (L1), 4.1.2 (L2), 4.1.3 (L2), 4.1.4 (L3), 4.1.5 (L3).
  - Key: 4.1.1 (L1): every response with a body has a correct `Content-Type` including charset. 4.1.2 (L2): only user-facing endpoints redirect HTTP to HTTPS. 4.1.3 (L2): headers set by a proxy or load balancer cannot be overridden by the end user.
- **V4.2 HTTP Message Structure Validation.** IDs: 4.2.1 (L2), 4.2.2 (L3), 4.2.3 (L3), 4.2.4 (L3), 4.2.5 (L3).
  - Key: 4.2.1 (L2): all components (load balancer, firewall, app server) agree on where an HTTP message ends, to stop request smuggling. 4.2.4 (L3): reject HTTP/2 and HTTP/3 headers that contain CR or LF.
- **V4.3 GraphQL.** IDs: 4.3.1 (L2), 4.3.2 (L2).
  - Key: 4.3.1 (L2): limit GraphQL query depth, amount, or cost, or use a query allowlist. 4.3.2 (L2): disable GraphQL introspection in production unless the API is public by design.
- **V4.4 WebSocket.** IDs: 4.4.1 (L1), 4.4.2 (L2), 4.4.3 (L2), 4.4.4 (L2).
  - Key: 4.4.1 (L1): WebSockets use WSS (TLS). 4.4.2 (L2): check the `Origin` header on the WebSocket handshake against an allowlist. 4.4.3 and 4.4.4 (L2): use proper session tokens obtained over the authenticated HTTPS session.

### V5 File Handling (printed page 41)

- **V5.1 File Handling Documentation.** IDs: 5.1.1 (L2).
  - Key: 5.1.1 (L2): documentation defines allowed file types, extensions, and maximum size (including unpacked size) per upload feature.
- **V5.2 File Upload and Content.** IDs: 5.2.1 (L1), 5.2.2 (L1), 5.2.3 (L2), 5.2.4 (L3), 5.2.5 (L3), 5.2.6 (L3).
  - Key: 5.2.1 (L1): accept only file sizes the application can handle. 5.2.2 (L1): check that the extension matches an expected type, also inside archives. 5.2.3 (L2): check maximum uncompressed size and file count before unpacking archives.
- **V5.3 File Storage.** IDs: 5.3.1 (L1), 5.3.2 (L1), 5.3.3 (L3).
  - Key: 5.3.1 (L1): uploaded files in a public folder are never run as server-side code. 5.3.2 (L1): build file paths from internal or trusted data, not user-supplied filenames. 5.3.3 (L3): ignore user-supplied path information when unpacking (zip slip).
- **V5.4 File Download.** IDs: 5.4.1 (L2), 5.4.2 (L2), 5.4.3 (L2).
  - Key: 5.4.1 (L2): validate or ignore user-supplied filenames and set the filename in `Content-Disposition`. 5.4.3 (L2): scan files from untrusted sources with antivirus.

### V6 Authentication (printed page 44)

- **V6.1 Authentication Documentation.** IDs: 6.1.1 (L1), 6.1.2 (L2), 6.1.3 (L2).
  - Key: 6.1.1 (L1): documentation says how rate limiting, anti-automation, and adaptive response defend against credential stuffing and brute force. 6.1.2 (L2): list context-specific words (company and product names) that passwords must not contain. 6.1.3 (L2): document every authentication pathway and its strength.
- **V6.2 Password Security.** IDs: 6.2.1 (L1), 6.2.2 (L1), 6.2.3 (L1), 6.2.4 (L1), 6.2.5 (L1), 6.2.6 (L1), 6.2.7 (L1), 6.2.8 (L1), 6.2.9 (L2), 6.2.10 (L2), 6.2.11 (L2), 6.2.12 (L2).
  - Key: 6.2.1 (L1): password length at least 8, with 15 strongly recommended. 6.2.4 (L1): check new passwords against at least the top 3,000 passwords. 6.2.12 (L2): check new passwords against a breached-password set. 6.2.5 (L1): no composition rules. 6.2.10 (L2): no periodic rotation; a password stays valid until found compromised. 6.2.7 (L1): allow paste and password managers. 6.2.9 (L2): allow at least 64 characters.
- **V6.3 General Authentication Security.** IDs: 6.3.1 (L1), 6.3.2 (L1), 6.3.3 (L2), 6.3.4 (L2), 6.3.5 (L3), 6.3.6 (L3), 6.3.7 (L3), 6.3.8 (L3).
  - Key: 6.3.1 (L1): controls against credential stuffing and brute force, as documented. 6.3.2 (L1): no active default accounts such as `root`, `admin`, `sa`. 6.3.3 (L2): require multi-factor authentication, or a defined combination of single factors; at L3 one factor is a phishing-resistant hardware mechanism (such as a FIDO key). 6.3.8 (L3): do not reveal valid users through messages, status codes, or timing. 6.3.5 and 6.3.7 (L3): notify users of suspicious attempts and of credential changes.
- **V6.4 Authentication Factor Lifecycle and Recovery.** IDs: 6.4.1 (L1), 6.4.2 (L1), 6.4.3 (L2), 6.4.4 (L2), 6.4.5 (L3), 6.4.6 (L3).
  - Key: 6.4.1 (L1): initial passwords and activation codes are random and expire quickly. 6.4.2 (L1): no password hints or secret questions. 6.4.3 (L2): password reset must not bypass multi-factor authentication.
- **V6.5 General Multi‑factor authentication requirements.** IDs: 6.5.1 (L2), 6.5.2 (L2), 6.5.3 (L2), 6.5.4 (L2), 6.5.5 (L2), 6.5.6 (L3), 6.5.7 (L3), 6.5.8 (L3).
  - Key: 6.5.1 (L2): lookup secrets, out-of-band codes, and TOTPs work only once. 6.5.5 (L2): codes and TOTPs have a defined lifetime. 6.5.6 (L3): any factor can be revoked on loss or theft.
- **V6.6 Out‑of‑Band authentication mechanisms.** IDs: 6.6.1 (L2), 6.6.2 (L2), 6.6.3 (L2), 6.6.4 (L3).
  - Key: 6.6.1 (L2): offer phone or SMS one-time passwords only for verified numbers, with stronger options (such as TOTP) also offered and the risks explained; at L3 SMS and phone are not allowed. 6.6.3 (L2): rate limit code-based out-of-band checks. 6.6.4 (L3): rate limit push notifications to stop push bombing.
- **V6.7 Cryptographic authentication mechanism.** IDs: 6.7.1 (L3), 6.7.2 (L3).
  - Key: 6.7.1 (L3): protect certificates that verify cryptographic assertions from modification. 6.7.2 (L3): challenge nonce at least 64 bits.
- **V6.8 Authentication with an Identity Provider.** IDs: 6.8.1 (L2), 6.8.2 (L2), 6.8.3 (L2), 6.8.4 (L2).
  - Key: 6.8.2 (L2): always validate the presence and integrity of signatures on JWTs and SAML assertions. 6.8.3 (L2): process each SAML assertion once. 6.8.1 (L2): one identity provider cannot spoof a user of another.

### V7 Session Management (printed page 52)

- **V7.1 Session Management Documentation.** IDs: 7.1.1 (L2), 7.1.2 (L2), 7.1.3 (L2).
  - Key: 7.1.1 (L2): document the inactivity timeout and absolute session lifetime. 7.1.2 (L2): document the limit on concurrent sessions and what happens at the limit.
- **V7.2 Fundamental Session Management Security.** IDs: 7.2.1 (L1), 7.2.2 (L1), 7.2.3 (L1), 7.2.4 (L1).
  - Key: 7.2.1 (L1): verify session tokens with a trusted backend service. 7.2.3 (L1): reference tokens are unique, from a CSPRNG, with enough entropy. 7.2.4 (L1): issue a new session token at every authentication, including re-authentication.
- **V7.3 Session Timeout.** IDs: 7.3.1 (L2), 7.3.2 (L2).
  - Key: 7.3.1 (L2): an inactivity timeout forces re-authentication according to risk analysis. 7.3.2 (L2): an absolute maximum session lifetime does the same.
- **V7.4 Session Termination.** IDs: 7.4.1 (L1), 7.4.2 (L1), 7.4.3 (L2), 7.4.4 (L2), 7.4.5 (L2).
  - Key: 7.4.1 (L1): after logout or expiry, the session cannot be used again. 7.4.2 (L1): end all sessions when an account is disabled or deleted (for example an employee leaving). 7.4.5 (L2): administrators can end one user's or all sessions.
- **V7.5 Defenses Against Session Abuse.** IDs: 7.5.1 (L2), 7.5.2 (L2), 7.5.3 (L3).
  - Key: 7.5.1 (L2): require full re-authentication before changes to sensitive account attributes such as email or phone. 7.5.2 (L2): users can view and end their active sessions. 7.5.3 (L3): extra authentication before highly sensitive operations.
- **V7.6 Federated Re‑authentication.** IDs: 7.6.1 (L2), 7.6.2 (L2).
  - Key: 7.6.1 (L2): session lifetime and termination between relying parties and identity providers behave as documented. 7.6.2 (L2): a new session needs user consent or an explicit user action.

### V8 Authorization (printed page 56)

- **V8.1 Authorization Documentation.** IDs: 8.1.1 (L1), 8.1.2 (L2), 8.1.3 (L3), 8.1.4 (L3).
  - Key: 8.1.1 (L1): authorization documentation defines function-level and data-specific rules from permissions and resource attributes. 8.1.2 (L2): also field-level read and write rules.
- **V8.2 General Authorization Design.** IDs: 8.2.1 (L1), 8.2.2 (L1), 8.2.3 (L2), 8.2.4 (L3).
  - Key: 8.2.1 (L1): function-level access only for consumers with explicit permission. 8.2.2 (L1): data-specific access per item, to stop insecure direct object references. 8.2.3 (L2): field-level access, against broken object property level authorization.
- **V8.3 Operation Level Authorization.** IDs: 8.3.1 (L1), 8.3.2 (L3), 8.3.3 (L3).
  - Key: 8.3.1 (L1): enforce authorization at a trusted service layer, not in controls an untrusted client can change. 8.3.2 (L3): permission changes take effect at once. 8.3.3 (L3): access uses the original caller's permissions, not those of an intermediary service.
- **V8.4 Other Authorization Considerations.** IDs: 8.4.1 (L2), 8.4.2 (L3).
  - Key: 8.4.1 (L2): multi-tenant applications use cross-tenant controls so one tenant never affects another. 8.4.2 (L3): administrative interfaces use several layers of security (continuous identity check, device posture).

### V9 Self‑contained Tokens (printed page 59)

- **V9.1 Token source and integrity.** IDs: 9.1.1 (L1), 9.1.2 (L1), 9.1.3 (L1).
  - Key: 9.1.1 (L1): validate the signature or MAC of a self-contained token before trusting its content. 9.1.2 (L1): only allowlisted algorithms (so `none` is rejected). 9.1.3 (L1): take validation keys only from trusted pre-configured sources, not from the token.
- **V9.2 Token content.** IDs: 9.2.1 (L1), 9.2.2 (L2), 9.2.3 (L2), 9.2.4 (L2).
  - Key: 9.2.1 (L1): enforce validity times (`nbf`, `exp`). 9.2.2 (L2): check token type and purpose. 9.2.3 (L2): accept only tokens for this service, by audience (`aud`).

### V10 OAuth and OIDC (printed page 61)

- **V10.1 Generic OAuth and OIDC Security.** IDs: 10.1.1 (L2), 10.1.2 (L2).
  - Key: 10.1.1 (L2): send tokens only to components that need them (for example a backend-for-frontend keeps access tokens out of the browser). 10.1.2 (L2): the client accepts authorization codes and ID tokens only from a flow it started.
- **V10.2 OAuth Client.** IDs: 10.2.1 (L2), 10.2.2 (L2), 10.2.3 (L3).
  - Key: 10.2.1 (L2): protect the code flow against CSRF (for example `state` or PKCE). 10.2.2 (L2): defend against mix-up attacks if more than one authorization server is used. 10.2.3 (L3): request only the scopes needed.
- **V10.3 OAuth Resource Server.** IDs: 10.3.1 (L2), 10.3.2 (L2), 10.3.3 (L2), 10.3.4 (L2), 10.3.5 (L3).
  - Key: 10.3.1 (L2): the resource server accepts only tokens meant for it (audience). 10.3.2 (L2): authorize on token claims such as `sub` and `scope`. 10.3.5 (L3): sender-constrained access tokens against theft and replay.
- **V10.4 OAuth Authorization Server.** IDs: 10.4.1 (L1), 10.4.2 (L1), 10.4.3 (L1), 10.4.4 (L1), 10.4.5 (L1), 10.4.6 (L2), 10.4.7 (L2), 10.4.8 (L2), 10.4.9 (L2), 10.4.10 (L2), 10.4.11 (L2), 10.4.12 (L3), 10.4.13 (L3), 10.4.14 (L3), 10.4.15 (L3), 10.4.16 (L3).
  - Key: 10.4.1 (L1): exact string match of redirect URIs against a pre-registered allowlist. 10.4.2 and 10.4.3 (L1): authorization code used once, valid at most 10 minutes (1 minute at L3). 10.4.4 (L1): only the grants a client needs; no implicit or password grants. 10.4.6 (L2): PKCE for the code grant. 10.4.8 (L2): refresh tokens have an absolute expiry. 10.4.9 (L2): users can revoke refresh and reference tokens.
- **V10.5 OIDC Client.** IDs: 10.5.1 (L2), 10.5.2 (L2), 10.5.3 (L2), 10.5.4 (L2), 10.5.5 (L2).
  - Key: 10.5.1 (L2): stop ID token replay (check `nonce`). 10.5.4 (L2): check that the ID token `aud` equals the `client_id`. 10.5.2 (L2): identify users by `sub`, which is never reassigned.
- **V10.6 OpenID Provider.** IDs: 10.6.1 (L2), 10.6.2 (L2).
  - Key: 10.6.1 (L2): allow only the response modes `code`, `ciba`, `id_token`, or `id_token code`. 10.6.2 (L2): defend against denial of service through forced logout.
- **V10.7 Consent Management.** IDs: 10.7.1 (L2), 10.7.2 (L2), 10.7.3 (L2).
  - Key: 10.7.1 (L2): the user consents to each authorization request. 10.7.2 (L2): the consent prompt is clear. 10.7.3 (L2): users can review, change, and revoke consents.

### V11 Cryptography (printed page 70)

- **V11.1 Cryptographic Inventory and Documentation.** IDs: 11.1.1 (L2), 11.1.2 (L2), 11.1.3 (L3), 11.1.4 (L3).
  - Key: 11.1.1 (L2): documented key management policy and key lifecycle, following a standard such as NIST SP 800-57. 11.1.2 (L2): keep and update an inventory of all keys, algorithms, and certificates. 11.1.4 (L3): inventory includes a migration plan to post-quantum standards.
- **V11.2 Secure Cryptography Implementation.** IDs: 11.2.1 (L2), 11.2.2 (L2), 11.2.3 (L2), 11.2.4 (L3), 11.2.5 (L3).
  - Key: 11.2.1 (L2): use industry-validated cryptographic implementations. 11.2.2 (L2): design for crypto agility so algorithms can change. 11.2.3 (L2): at least 128 bits of security for all primitives.
- **V11.3 Encryption Algorithms.** IDs: 11.3.1 (L1), 11.3.2 (L1), 11.3.3 (L2), 11.3.4 (L3), 11.3.5 (L3).
  - Key: 11.3.1 (L1): no ECB and no PKCS#1 v1.5 padding. 11.3.2 (L1): only approved ciphers and modes such as AES-GCM. 11.3.3 (L2): protect encrypted data from modification (authenticated encryption).
- **V11.4 Hashing and Hash‑based Functions.** IDs: 11.4.1 (L1), 11.4.2 (L2), 11.4.3 (L2), 11.4.4 (L2).
  - Key: 11.4.1 (L1): only approved hash functions (no MD5 or SHA-1 for security uses). 11.4.2 (L2): store passwords with an approved, computationally intensive password hashing function. 11.4.4 (L2): use approved key derivation with stretching for passwords-to-keys.
- **V11.5 Random Values.** IDs: 11.5.1 (L2), 11.5.2 (L3).
  - Key: 11.5.1 (L2): all non-guessable random values come from a CSPRNG with at least 128 bits of entropy; the note says UUIDs do not meet this. 11.5.2 (L3): the generator works securely under heavy demand.
- **V11.6 Public Key Cryptography.** IDs: 11.6.1 (L2), 11.6.2 (L3).
  - Key: 11.6.1 (L2): approved algorithms for key generation and signatures. 11.6.2 (L3): approved key exchange with secure parameters.
- **V11.7 In‑Use Data Cryptography.** IDs: 11.7.1 (L3), 11.7.2 (L3).
  - Key: 11.7.1 (L3): full memory encryption for data in use. 11.7.2 (L3): minimize exposed data and encrypt it right after use.

### V12 Secure Communication (printed page 75)

- **V12.1 General TLS Security Guidance.** IDs: 12.1.1 (L1), 12.1.2 (L2), 12.1.3 (L2), 12.1.4 (L3), 12.1.5 (L3).
  - Key: 12.1.1 (L1): only TLS 1.2 and TLS 1.3, newest preferred. 12.1.2 (L2): only recommended cipher suites (forward secrecy at L3). 12.1.3 (L2): trust-check mTLS client certificates before using their identity.
- **V12.2 HTTPS Communication with External Facing Services.** IDs: 12.2.1 (L1), 12.2.2 (L1).
  - Key: 12.2.1 (L1): TLS for all client connections to external HTTP services, with no fallback. 12.2.2 (L1): publicly trusted certificates on external services.
- **V12.3 General Service to Service Communication Security.** IDs: 12.3.1 (L2), 12.3.2 (L2), 12.3.3 (L2), 12.3.4 (L2), 12.3.5 (L3).
  - Key: 12.3.1 (L2): TLS for all inbound and outbound connections, including monitoring, management, and databases. 12.3.2 (L2): TLS clients validate server certificates. 12.3.4 (L2): internal services use trusted certificates.

### V13 Configuration (printed page 77)

- Chapter objective (V13): the default configuration must be secure for use on the Internet. It covers build and deployment configuration, leakage prevention, communication between components, and secrets.
- **V13.1 Configuration Documentation.** IDs: 13.1.1 (L2), 13.1.2 (L3), 13.1.3 (L3), 13.1.4 (L3).
  - Key: 13.1.1 (L2): document all communication needs, including external services and places where a user supplies a location the application connects to. 13.1.4 (L3): document the secrets that matter for security and a rotation schedule. 13.1.2 and 13.1.3 (L3): document connection limits, timeouts, and retry limits with back-off.
- **V13.2 Backend Communication Configuration.** IDs: 13.2.1 (L2), 13.2.2 (L2), 13.2.3 (L2), 13.2.4 (L2), 13.2.5 (L2), 13.2.6 (L3).
  - Key: 13.2.1 (L2): backend-to-backend calls are authenticated with individual service accounts, short-term tokens, or certificates, not fixed passwords, API keys, or shared privileged accounts. 13.2.3 (L2): no default credentials for service authentication. 13.2.4 and 13.2.5 (L2): allowlist the external systems the application and server may call.
- **V13.3 Secret Management.** IDs: 13.3.1 (L2), 13.3.2 (L2), 13.3.3 (L3), 13.3.4 (L3).
  - Key: 13.3.1 (L2): use a secrets management solution such as a key vault to create, store, control, and destroy backend secrets. 13.3.2 (L2): least-privilege access to secrets. 13.3.4 (L3): secrets expire and rotate as documented.
- **V13.4 Unintended Information Leakage.** IDs: 13.4.1 (L1), 13.4.2 (L2), 13.4.3 (L2), 13.4.4 (L2), 13.4.5 (L2), 13.4.6 (L3), 13.4.7 (L3).
  - Key: 13.4.1 (L1): deploy without `.git` or `.svn` metadata, or block access to it. 13.4.2 (L2): debug modes off in production. 13.4.3 (L2): no directory listings. 13.4.5 (L2): do not expose internal API documentation or monitoring endpoints.

### V14 Data Protection (printed page 81)

- **V14.1 Data Protection Documentation.** IDs: 14.1.1 (L2), 14.1.2 (L2).
  - Key: 14.1.1 (L2): identify and classify sensitive data into protection levels. 14.1.2 (L2): document protection requirements per level (encryption, integrity, retention, logging, access, privacy).
- **V14.2 General Data Protection.** IDs: 14.2.1 (L1), 14.2.2 (L2), 14.2.3 (L2), 14.2.4 (L2), 14.2.5 (L3), 14.2.6 (L3), 14.2.7 (L3), 14.2.8 (L3).
  - Key: 14.2.1 (L1): send sensitive data only in the body or headers, never in the URL or query string. 14.2.2 (L2): keep sensitive data out of load balancer and application caches. 14.2.3 (L2): do not send sensitive data to untrusted parties such as user trackers. 14.2.7 (L3): delete data by retention schedule.
- **V14.3 Client‑side Data Protection.** IDs: 14.3.1 (L1), 14.3.2 (L2), 14.3.3 (L2).
  - Key: 14.3.1 (L1): clear authenticated data from the client at logout (for example `Clear-Site-Data`). 14.3.2 (L2): anti-caching headers such as `Cache-Control: no-store`. 14.3.3 (L2): no sensitive data in browser storage except session tokens.

### V15 Secure Coding and Architecture (printed page 84)

- **V15.1 Secure Coding and Architecture Documentation.** IDs: 15.1.1 (L1), 15.1.2 (L2), 15.1.3 (L2), 15.1.4 (L3), 15.1.5 (L3).
  - Key: 15.1.1 (L1): documentation defines risk-based remediation time frames for vulnerable third-party components and for library updates. 15.1.2 (L2): keep an inventory such as an SBOM of all third-party libraries, from trusted and maintained repositories. 15.1.4 and 15.1.5 (L3): document risky components and dangerous functionality (deserialization of untrusted data, raw file or binary parsing, dynamic code execution, direct memory manipulation).
- **V15.2 Security Architecture and Dependencies.** IDs: 15.2.1 (L1), 15.2.2 (L2), 15.2.3 (L2), 15.2.4 (L3), 15.2.5 (L3).
  - Key: 15.2.1 (L1): no component older than the documented remediation time frames. 15.2.3 (L2): production holds only needed functionality (no test code or samples). 15.2.4 (L3): components and transitive dependencies come from the expected repository. 15.2.5 (L3): extra protection (sandboxing, containers, network isolation) around dangerous functionality and risky components.
- **V15.3 Defensive Coding.** IDs: 15.3.1 (L1), 15.3.2 (L2), 15.3.3 (L2), 15.3.4 (L2), 15.3.5 (L2), 15.3.6 (L2), 15.3.7 (L2).
  - Key: 15.3.1 (L1): return only the needed fields of a data object. 15.3.2 (L2): backend calls to external URLs do not follow redirects unless intended. 15.3.3 (L2): stop mass assignment by limiting allowed fields per controller and action. 15.3.6 (L2): prevent JavaScript prototype pollution.
- **V15.4 Safe Concurrency.** IDs: 15.4.1 (L3), 15.4.2 (L3), 15.4.3 (L3), 15.4.4 (L3).
  - Key: 15.4.2 (L3): check-and-act on a resource's state in one atomic operation (time-of-check to time-of-use). 15.4.1 (L3): thread-safe access to shared objects. 15.4.3 (L3): consistent locking to avoid deadlock.

### V16 Security Logging and Error Handling (printed page 88)

- **V16.1 Security Logging Documentation.** IDs: 16.1.1 (L2).
  - Key: 16.1.1 (L2): keep an inventory of what is logged at each layer, the formats, and where logs go.
- **V16.2 General Logging.** IDs: 16.2.1 (L2), 16.2.2 (L2), 16.2.3 (L2), 16.2.4 (L2), 16.2.5 (L2).
  - Key: 16.2.1 (L2): each log entry has when, where, who, and what. 16.2.2 (L2): synchronized time sources, UTC or explicit offset. 16.2.5 (L2): do not log data that its protection level forbids logging.
- **V16.3 Security Events.** IDs: 16.3.1 (L2), 16.3.2 (L2), 16.3.3 (L2), 16.3.4 (L2).
  - Key: 16.3.1 (L2): log all authentication successes and failures. 16.3.2 (L2): log failed authorization (all decisions at L3). 16.3.3 (L2): log attempts to bypass controls. 16.3.4 (L2): log unexpected errors and control failures such as backend TLS failures.
- **V16.4 Log Protection.** IDs: 16.4.1 (L2), 16.4.2 (L2), 16.4.3 (L2).
  - Key: 16.4.1 (L2): encode log data to prevent log injection. 16.4.2 (L2): protect logs from unauthorized access and change. 16.4.3 (L2): ship logs to a logically separate system, so a breach of the app does not erase evidence.
- **V16.5 Error Handling.** IDs: 16.5.1 (L2), 16.5.2 (L2), 16.5.3 (L2), 16.5.4 (L3).
  - Key: 16.5.1 (L2): return a generic message on unexpected errors, with no internal details. 16.5.3 (L2): fail securely and never fail open (do not complete a transaction despite an error). 16.5.4 (L3): a last-resort handler catches all unhandled exceptions.

### V17 WebRTC (printed page 92)

- **V17.1 TURN Server.** IDs: 17.1.1 (L2), 17.1.2 (L3).
  - Key: 17.1.1 (L2): the TURN service only reaches non-reserved IP addresses (not internal networks). 17.1.2 (L3): TURN resists port exhaustion by legitimate users.
- **V17.2 Media.** IDs: 17.2.1 (L2), 17.2.2 (L2), 17.2.3 (L2), 17.2.4 (L2), 17.2.5 (L3), 17.2.6 (L3), 17.2.7 (L3), 17.2.8 (L3).
  - Key: 17.2.3 (L2): check SRTP authentication at the media server to stop RTP injection. 17.2.1 (L2): protect the DTLS certificate key under the key policy. 17.2.8 (L3): check the DTLS certificate against the SDP fingerprint.
- **V17.3 Signaling.** IDs: 17.3.1 (L2), 17.3.2 (L2).
  - Key: 17.3.1 (L2): the signaling server stays up under floods (rate limiting). 17.3.2 (L2): it survives malformed signaling messages.

## Appendix D: items kept out of requirements

- Recommended, in scope but not mandatory: password strength meter; a public `security.txt` file at the root or `.well-known` directory; client-side input validation in addition to server-side; keep sensitive pages out of search engines; for GraphQL, put authorization in the business logic layer.
- Principles that were once requirements: centralize security controls; use well-vetted implementations; a single access control mechanism; attribute- or feature-based access control with permissions assigned through roles.
- Processes removed from the ASVS but "still a good idea" (OWASP SAMM suggested): a secure SDLC; threat modeling per design change; security constraints in user stories; a secure coding checklist; a process to check for backdoors and malicious code; detection of configuration drift.
