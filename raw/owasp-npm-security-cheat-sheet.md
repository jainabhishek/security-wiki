# NPM Security Cheat Sheet — OWASP Cheat Sheet Series (raw capture)

> Source: https://cheatsheetseries.owasp.org/cheatsheets/NPM_Security_Cheat_Sheet.html
> Publisher: OWASP Cheat Sheet Series · Date: living page
> Captured: 2026-12-16 via `tools/fetch_text.py` (condensed paraphrase). Read in full. Originally based on Snyk's "10 npm security best practices".

## 1) Avoid publishing secrets
- `npm publish` packs a tarball. With both `.gitignore` and `.npmignore`, only `.npmignore` applies, so a secret ignored by git can still ship.
- Use the `files` property in `package.json` as an allowlist. Run `npm publish --dry-run` to review the tarball. Revoke any leaked token.

## 2) Enforce the lockfile
- If `package.json` and the lockfile disagree, npm and Yarn install per `package.json`, which defeats the lockfile.
- Use `npm ci` or `yarn install --frozen-lockfile`. Any mismatch aborts the install.

## 3) Ignore run-scripts
- Lifecycle scripts (`preinstall`, `install`, `postinstall`, `prepare`) run arbitrary commands at install. Incidents named: eslint-scope (harvested npm tokens), crossenv.
- Vet modules, wait before upgrading to new versions, read changelogs, install with `--ignore-scripts`, and set `ignore-scripts=true` in `.npmrc`. In an npm workspaces monorepo, put `.npmrc` at the repository root; npm ignores one inside a workspace folder.
- Allowlist: `@lavamoat/allow-scripts` with `"lavamoat": {"allowScripts": {"sharp": true}}` in `package.json`.
- Inspecting a project you did not write (fake job interview lure; FBI PSA 2024-09-03 and Unit 42 reports): use a disposable VM with no credentials and restricted network; open in VS Code Restricted Mode; check `.npmrc` `registry` lines, `.yarnrc.yml` `npmRegistryServer` and `yarnPath`; check dependencies for git URLs, tarball URLs, `file:` and `link:` paths; install with `npm install --ignore-scripts`. The VM is the real control. `npm run`, `npm start`, `npm test` still run scripts.

## 4) Project health
- `npm outdated` shows freshness. Do not upgrade blindly, and do not stay out of date. `npm doctor` checks registry reachability, Git, npm and Node versions, folder permissions, and cache checksums.

## 5) Audit dependencies
- Scan third-party packages (software composition analysis). Monitor manifest snapshots for new CVEs with OWASP Dependency-Track. Packages named as having had vulnerabilities: request, superagent, mongoose, jsonwebtoken.

## 6) Artifact governance
- Local registry proxy: `npm set registry` or `--registry`. Verdaccio (`npm install --global verdaccio`) is a private registry and cache with scopes, access control, htpasswd, GitLab, Bitbucket, LDAP auth.
- Produce an SBOM: `npx @cyclonedx/cyclonedx-npm --validate > sbom.json` (`--omit dev` drops dev dependencies).
- Sign artifacts and provenance with Sigstore. Example uses `sigstore@5`: `sigstore.sign(payload)` then `sigstore.verify(bundle, payload, {certificateIssuer: 'https://token.actions.githubusercontent.com', certificateIdentityURI: '<regex of workflow identity>'})`. Verify both issuer and identity.
- Prefer immutable, access-controlled registries or vetted mirrors. Scope and rotate CI and publisher tokens. In CI verify signatures or provenance, validate the SBOM, run SCA and static analysis, install from pinned lockfile. Alert on unusual publishes or token use. Keep a remediation playbook: revoke tokens, deprecate or yank packages, publish fixes, notify consumers.

## 7) Responsible disclosure
- Researchers should use a coordinated process: tell the maintainer, agree a fix and publication date.

## 8) Enable 2FA
- npm requires 2FA, or a granular token set to bypass 2FA, for publishing. Modes: authorization-only and authorization-and-write. Command: `npm profile enable-2fa auth-and-writes` (or `auth-only`). Save emergency codes.

## 9) Minimize token use
- Classic npm tokens are revoked. Prefer trusted publishing with OIDC. If a token is needed: granular, minimal packages and permissions, read-only for installs, shortest expiry, IP restrictions where stable, 2FA bypass only for non-interactive jobs; store in a CI secret store. Review with `npm token list`; revoke with `npm token revoke <token-id>`.

## 10) Typosquatting and slopsquatting
- Typosquatting: lookalike names (cross-env, event-stream, eslint-scope cases). Any package can read `process.env`.
- Slopsquatting: AI assistants invent package names; attackers register them (example `node-fetch-promise` vs `node-fetch`). Defenses: `npm view <package-name>` before install, check downloads, check a real repository, distrust new packages, never blindly install AI suggestions, add an `npm view` check in CI for new AI-suggested dependencies.

## 11) Trusted publishers
- OIDC trust between npm and the CI provider gives short-lived, workflow-specific credentials. The npm CLI detects OIDC and uses it before falling back to tokens. Trusted publishing generates provenance attestations automatically.

## 12) Dependency confusion
- An attacker publishes your internal package name on the public registry with a higher version. Names leak from public `package.json` files, job postings, and error messages.
- Use scoped names (`@yourorg/package-name`), set `@yourorg:registry=https://your-private-registry.example.com` in `.npmrc`, and reserve internal names on the public registry with a placeholder.

## 13) Verify documentation examples
- README examples can be insecure while the library is safe ("documentation attack surface"). Cited packages have combined weekly downloads above 195 million. Examples: MD5 single-iteration key derivation (EVP_BytesToKey) in AES examples; a `beforeRedirect` callback that re-adds authorization headers; unanchored regex such as `/example\.com/` (fix `^https:\/\/example\.com$`); `Math.random()` for filenames instead of `crypto.randomBytes(16)`.
- Review README code like Stack Overflow code. Discussion: Node.js Security Working Group issue 1560.

## Final recommendations
- Check install instructions against the source repository and registry (`npm info`). Stay logged out of npm in daily work. Append `--ignore-scripts` when installing.
