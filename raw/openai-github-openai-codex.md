# GitHub: openai/codex (coding agent CLI) — OpenAI (raw capture)

> Source: https://github.com/openai/codex
> Pages read: https://github.com/openai/codex ; https://raw.githubusercontent.com/openai/codex/main/README.md ; https://raw.githubusercontent.com/openai/codex/main/SECURITY.md ; https://raw.githubusercontent.com/openai/codex/main/docs/sandbox.md ; https://raw.githubusercontent.com/openai/codex/main/docs/execpolicy.md
> Publisher: OpenAI (GitHub repository) · Date: undated (live repository)
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200 for all five pages, full text read) (condensed).

## Repository facts (as shown on 2026-12-16)

- Description: "Coding agent that runs in your terminal". License: Apache-2.0. About 138.8k stars, 22.0k forks, 670 watchers, 15,360 commits on `main`.
- Top-level folders include `codex-cli`, `codex-rs`, `docs`, `sdk`, `scripts`, `patches`, `third_party`, `tools`, `bazel`, `.github`. Files include `SECURITY.md`, `CHANGELOG.md`, `pnpm-lock.yaml`, `MODULE.bazel.lock`, `flake.lock`.

## README

- Codex CLI is a coding agent from OpenAI that runs locally. Other surfaces: IDE extension (VS Code, Cursor, Windsurf), desktop app (`codex app`), and the cloud agent Codex Web at chatgpt.com/codex.
- Install on Mac or Linux: `curl -fsSL https://chatgpt.com/codex/install.sh | sh`. On Windows: `powershell -ExecutionPolicy ByPass -c "irm https://chatgpt.com/codex/install.ps1 | iex"`. Package managers: `npm install -g @openai/codex`, `brew install --cask codex`.
- The standalone installers download from `https://releases.openai.com/codex` and fall back to GitHub Releases. Set `CODEX_INSTALLER_USE_RELEASES_OPENAI_COM` to `false` (`0` and `no` also work) to force GitHub Releases.
- Release assets: `codex-aarch64-apple-darwin.tar.gz`, `codex-x86_64-apple-darwin.tar.gz`, `codex-x86_64-unknown-linux-musl.tar.gz`, `codex-aarch64-unknown-linux-musl.tar.gz`. Each archive holds one executable.
- Sign-in: "Sign in with ChatGPT" (Plus, Pro, Business, Edu, Enterprise plans) or an API key (extra setup).

## SECURITY.md

- OpenAI's security program is managed through Bugcrowd. Report validated vulnerabilities through the Bugcrowd program for OpenAI. The same program holds the vulnerability disclosure guidelines.
- For Codex security boundaries (sandboxing, approvals, network controls), the file points to "Agent approvals & security" in the Codex docs.

## docs/sandbox.md and docs/execpolicy.md

- Both files are one-line stubs that link to the developer docs (`https://developers.openai.com/codex/security` and `https://developers.openai.com/codex/exec-policy`). The repository holds no sandbox or policy detail itself.
