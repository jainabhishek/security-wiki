# security-wiki

An LLM-maintained research wiki on how to secure a codebase in 2026. It covers
the code, its dependencies and build pipeline, its secrets and access
controls, the AI agents that work on the code, and the ways to find and prove
bugs with and without AI. The target reader is a software company of 20 to
200 people.

The wiki follows Andrej Karpathy's
[LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)
pattern, with the hybrid changes from `ai-agent-wiki`: the wiki is the map,
and `raw/` is the record that answers cite for exact facts.

- `CLAUDE.md`: the schema and workflows. `AGENTS.md` is a generated copy.
- `sources.md`: the approved source list (411 sources, reviewed 2026-12-16, S411 added 2026-12-22).
- `sources-manifest.tsv`: every source's ID, slug, priority, and section.
- `index.md`: the catalog of pages. `log.md`: what happened, and when.
- `raw/`: condensed captures of each source. `wiki/`: the pages.
- `tools/`: stdlib search, dedup, and lint tools, plus `fetch_text.py` and
  `pdftext.swift` for captures.
