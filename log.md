# Log

Append-only, chronological record of activity. Newest at the bottom. Each entry
starts with `## [YYYY-MM-DD] <type> | <title>` so the log is greppable:

```
grep "^## \[" log.md | tail -5
```

Event types: `ingest`, `query`, `lint`, `schema`.

---

## [2026-12-16] schema | wiki initialized
- Copied the layout, templates, and tools from `ai-agent-wiki` (tools from its
  PR 13: raw/ search, dedup, lint).
- Added security rules to `CLAUDE.md`: evidence labels, the scope rule for
  "verified", time-scoped claims, and the bulk-ingest process.
- Added `tools/fetch_text.py` and `tools/pdftext.swift` for full-text captures.
- Page plan in `index.md`: 44 concepts and 75 entities.
- Copied 21 security captures from `ai-agent-wiki/raw/` (manifest IDs H01–H21).

## [2026-12-16] query | source list approved
- The human approved `sources.md`: 410 sources in 10 sections.
- Capture order: core (wave 1), then useful (wave 2), then optional (wave 3).
