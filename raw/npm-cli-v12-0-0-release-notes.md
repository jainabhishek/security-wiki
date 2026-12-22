# npm CLI v12.0.0 release notes (raw capture)

> Source: https://github.com/npm/cli/releases/tag/v12.0.0
> Publisher: npm (npm/cli on GitHub) · Date: 2026-07-08
> Captured: 2026-12-22 via `tools/fetch_text.py` (full release notes read; condensed paraphrase).
> Registry check on 2026-12-22 (https://registry.npmjs.org/npm): 12.0.0 published 2026-07-08, 12.2.0 published 2026-09-30, latest 12.2.3 published 2026-11-18.

## Breaking changes that affect security

- Lifecycle scripts of dependencies are blocked by default. The `allowScripts` policy of the root package permits them by exception. After an install, `npm install-scripts approve` records approvals, and `npm rebuild` runs the approved scripts.
- `allow-git` and `allow-remote` now default to "none". Set them to "all" or "root" to install git dependencies or tarball URLs that a user supplies.
- `npm shrinkwrap` is removed. npm no longer reads `npm-shrinkwrap.json` at the project root or inside dependency tarballs. Rename a root file to `package-lock.json`. Use `bundleDependencies` to ship a locked tree.
- The root `preinstall` script now runs before npm installs the dependencies.
- Unknown CLI flags, abbreviated flags, and multi-character shorthands with one hyphen now throw an error. Unknown `.npmrc` settings still only warn, unless `strict-npmrc` is on.
- `npm sbom --sbom-format=cyclonedx` takes `name` from each `package.json`, not from the folder on disk. The `name`, `bom-ref`, and `purl` of the root component and of aliased dependencies can change.

## Other breaking changes

- Supported Node versions: `^22.22.2 || ^24.15.0 || >=26.0.0`.
- `npm adduser`, `star`, `stars`, and `unstar` are removed. Use `npm login` to authenticate on the command line.
- The `--json` output of `npm view`, `npm pack`, and `npm publish` changed. `npm view --json` always returns an array. `npm pkg` output is no longer forced to JSON.
- npm keeps the https protocol when it works with git (#8703).
- npm uses `process.execPath` and no longer looks up the path to node.
- `npm init` sets no default license. A global install no longer registers man pages. The Twitter and Freenode profile fields are removed.

## Dependencies

- `@npmcli/arborist` 10.0.0, `@npmcli/config` 11.0.0, `libnpmpublish` 12.0.0, and other workspace packages.
