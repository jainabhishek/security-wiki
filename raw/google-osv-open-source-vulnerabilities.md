# OSV - Open Source Vulnerabilities (Introduction to OSV) — OSV documentation (raw capture)

> Source: https://google.github.io/osv.dev/
> Publisher: OSV (Google open source project, osv.dev) · Date: undated
> Captured: 2026-12-16 via `tools/fetch_text.py` (full page read; the manifest listed WebFetch, but curl returned the whole short page; condensed paraphrase).

- OSV helps developers find known vulnerabilities in third-party open source dependencies that pose real risk to their application and environment. The goal is to focus fixing on the ones that matter and to manage the ones that do not affect them over time.
- The repository `google/osv.dev` holds the infrastructure that serves osv.dev, including its API (documented at google.github.io/osv.dev/api/).
- The infrastructure aggregates vulnerability databases that use the OpenSSF Vulnerability format (the `ossf/osv-schema` repository).
- osv.dev also runs infrastructure that keeps the affected versions in each entry accurate, through bisection and version analysis.
- Architecture details are on a linked page.
- OSV-Scanner is the first-party tool that uses OSV.dev data through its API.
- The page is built with the Just the Docs Jekyll theme.
