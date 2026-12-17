# honeytokens (reference implementation) — GitHub README, anthropics/honeytokens (raw capture)

> Source: https://github.com/anthropics/honeytokens
> Publisher: Anthropic (github.com/anthropics) · Date: 2026-09-29 (manifest: last push). Apache-2.0. The page shows 1 commit, 71 stars, 13 forks on the read date.
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200; whole README read; condensed paraphrase). The manifest date 2026-09-29 is earlier than the blog post (2026-12-03) that announces it.

## What it is

- Banner: "Reference implementation. Not maintained and not accepting contributions."
- A small server for Claude's Inference hooks API. Anthropic sends it the transcript of every governed inference request before the model sees it. If the transcript contains any string from a list the operator gives, the server answers `deny` and the request is blocked. Otherwise `allow`.
- Use: plant fake secrets somewhere an agent should never look, such as outside its sandbox, and list them. If one turns up in a request, something read a file it should not have.
- One Rust file of about 400 lines plus tests, five dependencies, no async runtime. Needs Rust 1.75 or newer.

## Build and run

- `cargo build --release`, then `HONEYTOKENS_SECRET='whsec_...' ./target/release/honeytokens tokens.txt`.
- Settings: `HONEYTOKENS_SECRET` (signing secret from the Inference hooks settings page; required; a request not signed with it gets `401`; two values allowed during rotation); `HONEYTOKENS_THREADS` (default 16; each request can hold a body of up to 64 MiB, so memory grows with it); `--no-echo-token`; an optional listen address after the tokens file (default `127.0.0.1:8000`). Traffic between the proxy and the server is not encrypted.
- Tokens file: one token per line; blank lines and `#` lines ignored. Each token is 8 to 256 printable ASCII characters, with no spaces and none of `" \ / < > &`; the server refuses to start otherwise. Matching is case-sensitive and exact. A request is denied if a token appears anywhere in it, so use long random strings, for example `openssl rand -hex 16 >> tokens.txt`. An ordinary word would block legitimate traffic.

## Exposing the endpoint

- Anthropic calls only a public `https://` URL on port 443 with a certificate from a public CA. It does not follow redirects and does not allow tunnel services. The server speaks plain HTTP, so a TLS-terminating proxy is needed.
- The proxy must reject everything outside Anthropic's range `160.79.106.0/24`. Caddy example: `@others not remote_ip 160.79.106.0/24` then `respond @others 403`, then `reverse_proxy 127.0.0.1:8000`. For nginx raise `client_max_body_size 64m;` (default 1 MB) and use `allow 160.79.106.0/24; deny all;`.
- Why the allowlist matters: anyone who can reach the port could tie up 16 connections. A stuck request counts as a webhook failure. With the default failure handling ("Allow the request"), a failed request goes to the model unscreened. Enough failures trip a circuit breaker that stops screening until reset. The allowlist adds to the signature check, which is always on. The range carries other Anthropic traffic, so a connection from it does not prove a genuine request.

## Connecting to the organization

- In claude.ai, Organization settings, Data and privacy, Inference hooks: turn on "Allow for your organization"; save the endpoint URL (the first save shows the signing secret once); start the server with the secret; press "Test connection" (should report allow); turn on "Enforce verdicts".
- Rotation: "Rotate secret" is immediate, but old-secret requests can arrive for about a minute. Restart with `HONEYTOKENS_SECRET='whsec_new... whsec_old...'`. In the gap, new-secret requests get `401`, and with failure handling set to "Block the request", users are blocked. To avoid it, turn "Enforce verdicts" off, wait a minute, rotate, restart, turn it on. Prompts are not screened while it is off.

## How it works

- Checks the Standard Webhooks signature, then searches the raw body for every token at once. No match: `{"action":"allow"}`. Match: `{"action":"deny","deny_reason":"This request contains a string your organization has blocked: <token>","reference_id":"canary-2"}`.
- By default `deny_reason` includes the token. Reason: Claude Code repeats API errors into the conversation, so when a subagent is denied, the error lands in the parent's transcript, and the parent's next request is denied too. The cost: anyone who reads the error learns the token. `--no-echo-token` omits it.
- Logs one line per connection to stderr and never logs token values or transcript contents. With 16 threads, memory can reach about 1.5 GiB (64 MiB per thread).
- Speed guide: on a shared 2.6 GHz machine, 16 tokens of 32 random characters, a signed 4 MB transcript answers in about 15 ms on one connection, about 250 to 300 MB/s.
