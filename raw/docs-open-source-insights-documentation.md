# Open Source Insights (deps.dev) documentation (raw capture)

> Source: https://docs.deps.dev/
> Pages read: https://docs.deps.dev/ (landing page); https://docs.deps.dev/api/ (version overview); https://docs.deps.dev/api/v3/ (API reference, 61 KB of text; overview, data parameters, coverage, GetVersion, GetProject, GetAdvisory sections read; other method details skimmed); https://docs.deps.dev/faq/. The BigQuery page https://docs.deps.dev/bigquery/v1/ was fetched but only skimmed. https://docs.deps.dev/data/ returned 404.
> Publisher: Google · Date: undated (living docs)
> Captured: 2026-12-16 via `python3 -I tools/fetch_text.py` (condensed paraphrase). The manifest says WebFetch; fetch_text.py worked.

## What the service is

- Open Source Insights is a service Google builds and hosts. It examines each package, builds a full dependency graph with properties, and publishes the result. Goal: show how software is put together, how it changes as dependencies change, and the consequences.
- Indexed ecosystems: Cargo, Go, Maven, npm, NuGet, PyPI, RubyGems. Project hosts: GitHub, GitLab, Bitbucket. Security advisories come from OSV. Data is refreshed regularly and keeps history.
- Access: the deps.dev website (search, dependency graph visualization, version compare, advisories); an API over HTTP and gRPC; a BigQuery public dataset.

## FAQ points

- The dependency graph includes versions, licenses, known vulnerabilities, and code-health signals, for all packages in the full graph. A vulnerable transitive dependency shows at the top level.
- It is not meant to replace npm or similar tools. Data comes from first principles (the package definition), so it may be more complete than the declared dependencies in a lock file. It also shows dependents (packages that depend on a package, transitively).
- Implementation: Google Cloud; backend mostly in Go; it reimplements each ecosystem's version-resolution algorithm, tested for agreement with native tools, and builds the graph without installing the software.

## API (v3 and v3alpha)

- v3: core features with a stability guarantee and deprecation policy; recommended. v3alpha: adds experimental features that may change incompatibly.
- Example call: `curl 'https://api.deps.dev/v3/systems/npm/packages/%40colors%2Fcolors'`. Path and query parameters must be percent-encoded. Hashes are base64; compute with `openssl sha1 -binary <file> | base64`. A v3alpha `query` method looks up package versions by file content hash.
- Package names: Maven uses `<group ID>:<artifact ID>`; PyPI names follow PEP 503 normalization; NuGet names are lowercased.
- Coverage: all public data from each source, with exceptions. Maven also covers Jenkins, Gradle Plugins, and Google registries. PyPI covers wheels and sdists only. Go covers only modules fetched through proxy.golang.org and their declared dependencies. Hosted projects are gathered only if tied to a known package.
- Methods: GetPackage, GetPackageDownloadStats, GetVersion (licenses and advisories that affect the version directly, not dependencies; advisory IDs are OSV identifiers), GetRequirements, GetDependencies (a resolved dependency graph), GetProject (includes an OpenSSF Scorecard: overallScore from 0 to 10, per-check scores, a negative score means the check failed to run, plus the Scorecard version and commit), GetProjectPackageVersions, GetAdvisory (advisory details from OSV, including aliases such as CVEs), Query.
