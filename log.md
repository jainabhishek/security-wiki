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

## [2026-12-16] ingest | Bulk capture of the approved source list
- summary: 423 source pages in `wiki/sources/`, each with its capture in `raw/`
  (402 of the 410 approved sources, plus H01–H21).
- Not captured: S045, S080, S189, S191 (downloads blocked), S135 (no report
  text found), S199 (behind a form), S351 (ACM HTTP 403), S407 (needs
  JavaScript). `wiki/overview.md` lists them under "Known gaps".
- Captured in part: S111 (landing page only); S040, S096, S097 (abstracts only).
- Commits: d772136 (wave 1, core), 388bbcd (OWASP Top 10 and ASVS in full),
  6d5ecb1 (wave 2, useful), ad54194 (wave 3, optional).

## [2026-12-16] ingest | Concept and entity pages written from the source pages
- touched: 44 concept pages (`wiki/concepts/`), 66 entity pages
  (`wiki/entities/`), overview, index
- One owner per page. Each concept page has a numbered "What to do" list with
  a citation for each step, and a "Contradictions / open questions" section.
- Slug collisions: `isabelle`, `lean-fro`, `mitre-atlas`, `proverif`, and
  `tamarin-prover` were planned as entity slugs, but source pages already use
  them. These slugs stay source pages; no entity page was written.
- `index.md` now lists all 423 source pages by section.

## [2026-12-16] lint | Source pages corrected against raw
- The topic-page writers checked figures against `raw/` and reported source
  pages that disagreed. A fix pass checked each report against `raw/` again.
- About 30 source pages fixed (36 changed in all, with the link fixes in
  the 2026-12-18 entry). Examples: AIxCC wrong-patch shares now 20 of 53
  (37.7%) and 26 of 57 (45.6%); Kani harnesses now 16,748 total with 11,970
  verified; Google memory-safety 70% scoped to Chrome, Android, and Microsoft;
  Claude Code docs version corrected to v2.1.345; Glasswing patch time
  reworded to match raw.
- Rejected reports (raw did not support them): "GPT-6 Astra" and "GPT-6.3
  Astra" are separate models; "over 30 projects" is in the Daybreak raw file;
  "0.3% at 15 attempts" is in the Gemini Titanium raw file.
- Removed an unsupported "$6 million" Team Atlanta award from
  `ai-vulnerability-discovery` and two source pages. No raw file has it.

## [2026-12-18] lint | First full lint after the build
- frontmatter 0, broken-links 0, orphans 0, not-in-index 0, no-citation 0,
  source-file 0, uncited-raw 0, model-scope 0, duplicates 14.
- Fixed before this run: 7 links to the uncaptured S045 and S199 became plain
  text; `overview` gained an inbound link from `secure-development-lifecycle`.
- The 14 duplicate pairs wait for the human. 8 pair an entity page with the
  source page for one edition of the same standard or program. 6 pair
  distinct documents with similar slugs or titles.

## [2026-12-21] lint | Human judged the 14 duplicate pairs distinct
- The human approved all 14 pairs as distinct pages. `dedup-ignore.txt` lists
  them with the reason. `duplicates` now finds 0.

## [2026-12-21] ingest | Five of the six missing sources
- summary: S045, S080, S189, and S191 in full; S135 as an abstract only.
- `media.defense.gov` refuses automated requests, so the captures use copies
  that other official publishers host: GovInfo (S045), NCSC-NZ (S080), and
  the FBI's IC3 (S189, S191). Each capture header names the copy.
- S135: the DOI redirects to a PDF that returned HTTP 404.
- S199 is still missing. Its publisher offers it only through a form.
- Corrected the publisher of S080: ASD wrote it, and NSA co-sealed it.
- touched: memory-safety, secure-by-design, software-supply-chain-security,
  sbom, llm-application-security, ai-red-teaming, cisa, nist, overview, index

## [2026-12-21] lint | Fixes from advisor round 1
- Evidence label is now `advisory` for the PyPI, Trivy, and Gemini CLI incident
  sources. The pages that cite them say who measured the figures.
- Corrected against `raw/`: the MCPTox and InjecAgent comparison, the Kani CI
  runtimes, the Rust standard library counts, and the order of events in the
  Anthropic evaluation incidents. The Trivy rotation claim now says "may have".
- Quotes: 50 quoted strings that no raw file holds are on the live page.
  `quote-checks.tsv` records each one. Attributed quotes that the live page
  does not hold became paraphrases. Example wording stays in quotation marks.
- Moved per-model rates out of concept pages. Listed 10 more partial captures
  in `overview`.
- Tools: `lint.py` gained the `evidence` check, and `model-scope` now covers
  superseded pages. `fetch_text.py` fails on a PDF with no text and reads the
  declared charset. `search.py` no longer crashes on a page with no body.
- Known and not fixed, because `raw/` is immutable: quotes of 15 words or
  more at `raw/owasp-securing-agentic-applications-v2.md:26` (16 words),
  `raw/andtruth-blog-ground-truth-what-program-verification.md:35` (20),
  `raw/openai-auto-review.md:7` (16),
  `raw/first-common-vulnerability-scoring-system-v4-0.md:34` (15),
  `raw/aws-amazon-investing-lean-focused-research-organization.md:27` (15),
  and `raw/meta-facebookresearch-code-proof.md:29` (15).

## [2026-12-21] lint | Fixes from advisor round 2
- The Lean re-check rule now depends on the Lean version, not on the date.
- npm v12 is released. The pages no longer say that it is not shipped.
- The S2C2F 72-hour aim covers all vulnerable open-source components, not
  only exploited ones.
- The Trivy cause in `software-supply-chain-security` now says "may have".
  The page no longer says that six steps stop the attacks.
- Tools: `lint.py` exits 1 on an empty wiki, `fetch_text.py` exits 1 when a
  skipped tag never closes, and `search.py` matches whole title words.
- Gap: the npm v12.0.0 release notes are not in the source list.

## [2026-12-21] lint | Fixes from advisor round 3
- The advice for `claude -p` on an untrusted repository now names
  `--setting-sources user`. `--bare` alone keeps the project `env` block.
- `proof-trust-base` now says that the Kernel Arena listed `con-ron` and a
  `nanoda` entry as accepting some invalid proofs.
- Corrected the honeytoken figure: 4% of escapes, not 4% of failures.
- Four entity pages with per-model figures gained `models:` and `as_of:`.
- Tools: `fetch_text.py` exits 1 on an unclosed comment or tag.
  `pdftext.swift` rejects a bad page number and warns about empty pages.
- Known and not fixed, because `raw/` is immutable. Unquoted runs that match
  the live page word for word: `raw/anthropic-bash-sandboxing-overview.md:11`
  (23 words) and `:33` (22), and
  `raw/ncsc-vibe-coding-spectrum-approach-ai-assisted-software.md:32` (18).
  `raw/openai-codex-cloud-internet-access.md` lists 70 of the 71 preset
  domains. The missing one is `rubygems.org`.
- Round 2 and round 3 ran on Opus, because Codex had no credits. GPT Astra has
  not finished a review. The loop ended after 3 rounds with no green light.

## [2026-12-22] ingest | npm CLI v12.0.0 release notes
- summary: wiki/sources/npm-cli-v12-0-0-release-notes.md
- The owner approved this source as S411. It closes the gap from round 2.
- touched: dependency-management, package-registry-security,
  github-disrupting-supply-chain-attacks-npm-github-actions, overview, index

## [2026-12-22] ingest | Securing Open Source in the Age of AI (S199)
- summary: wiki/sources/openssf-securing-open-source-age-ai-practical-guide.md
- The publisher offers the PDF only through a form. The owner filled in the
  form and supplied the file. All 20 pages were read. The PDF is not in the
  repository.
- touched: coordinated-vulnerability-disclosure, threat-modeling,
  package-hallucination, vulnerability-management,
  software-supply-chain-security, openssf, overview, index, and four source
  pages that named S199 as not captured

## [2026-12-22] lint | Fixes from the fourth advisor review
- The npm advice now says not to combine `ignore-scripts=true` with npm v12
  approvals. The npm v12 config docs were read live and are not captured.
- `claude -p` in auto mode keeps working after repeated blocks. The page said
  that it stops. The older source is recorded as a contradiction.
- Corrected the MCP server sample (73 completed scans, not 1,899 servers), one
  version number, and one evidence label.
- The review ran on Opus. It gave no green light.

## [2026-12-22] lint | Fixes from the fifth advisor review
- npm: keep `ignore-scripts=true` until every machine runs npm v12.
- SLSA Source L4 needs two trusted persons, and the author can be one of them.
- MCP in CI: `disabledMcpjsonServers` blocks known names only, so the page now
  names `--strict-mcp-config`.
- The honeytoken wording now matches the capture on every page.
- Moved more per-model rates out of concept pages. `codex` gained `models:`.
- Tools: `dedup.py` compares normalized URLs, and `search.py` counts lines by
  newline only.
- Known and not fixed, because `raw/` is immutable. More unquoted runs match
  the live page word for word:
  `raw/openai-gpt-6-cyber-advancing-frontier-aligned-cybersecurity.md:7`
  (18 words), `:13` (23), and `:55` (20);
  `raw/openai-agent-approvals-security.md:50` (19) and `:64` (21); and
  `raw/github-trivy-ecosystem-supply-chain-temporarily-compromised.md:17` (20).
- The review ran on Opus. It gave no green light.

## [2026-12-22] lint | Fixes from the second advisor loop, round 1
- `apiKeyHelper` does not work on machines that set `forceLoginOrgUUID`. The
  two adjacent steps now say so.
- The PyPI publish action now needs a commit SHA or the workflow lockfile.
  PyPI's own example uses a ref that can move.
- `prompt-injection-defenses` no longer credits Microsoft with a guarantee for
  action gates. The mapping to five kinds is this wiki's own.
- The Lean steps now use `leanchecker`, the name that ships from v4.28.0.
- The Project Zero overlap now gives both figures: 25% in production and 60%
  in an experiment.
- The review ran on Opus. It gave no green light.

## [2026-12-22] lint | Fixes from the second advisor loop, round 2
- The 2026 CWE Top 25 gives equal weight to KEV and EPSS, not to exploitation
  evidence and frequency.
- The dev container advice now covers only the credentials of Claude Code, and
  says never to write a credential value in `devcontainer.json`.
- DARPA's patch rate of 68% matches 43 of all 63 bugs, not 43 of 54 found. The
  pages now say so.
- `pdftext.swift` exits 2 on an empty page range.
- Known and not fixed, because `raw/` is immutable:
  `raw/anthropic-development-containers.md:11` repeats a 19-word run of its
  source.
- The review ran on Opus. It gave no green light.

## [2026-12-22] lint | Fixes from the second advisor loop, round 3
- Untrusted repositories now need a disposable VM, or a container with no
  credentials and an egress limit. Anthropic says to use dev containers only
  with trusted repositories.
- With the HIPAA configuration, Claude Code starts in auto mode from v2.1.326.
  `agent-permissions-and-approvals` records the conflict with the older guide.
- The CISA attestation form is no longer described as required.
- Smaller fixes: the PatchBench sentence, the Node versions for npm v12, the
  "about 530" counts, the secret scanning rule, and the honeytoken test scope.
- `tools/wikilib.py` now stops on a file that is not valid UTF-8, and names it.
- The review ran on Opus. It gave no green light, so the loop ended.

## [2026-12-22] lint | Fixes from the advisor loop on the S199 guide, round 1
- `coordinated-vulnerability-disclosure` now says to respect a project that
  refuses AI-made code or analysis, and to test and review an AI-written patch.
- `package-hallucination` records that the guide and the USENIX paper differ on
  names shared between models.
- Smaller fixes on the source page: "consider" an AI policy, "can take" 1 to 8
  hours, three audiences, the origin of the date, and links in both directions.
- The review ran on Opus. It gave no green light.

## [2026-12-22] lint | Clarify the S199 disclosure advice
- Advisor round 2 (Opus) gave a green light with 4 optional nits. PR #2 merged
  without them. These edits cover the nits.
- The disclosure steps now say to leave AI-made material out if a project
  refuses it. A person can still reproduce and report the bug.
- The source page adds the risk of shared model infrastructure, the unread
  guidance for finders, and the publisher's own date field.
