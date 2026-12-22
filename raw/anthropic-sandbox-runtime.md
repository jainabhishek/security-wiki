# sandbox-runtime (srt) — GitHub README, anthropics/sandbox-runtime (raw capture)

> Source: https://github.com/anthropics/sandbox-runtime
> Publisher: Anthropic (github.com/anthropics) · Date: repository page read 2026-12-16 (manifest: last push 2026-12-16). Apache-2.0. The page shows 904 commits, 7.6k stars, 700 forks. The README names version v0.0.76 and v0.0.79 in change notes.
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200, 173 KB of page text; the README is about 1,100 lines). Read in full: overview, how it works, usage, configuration options (network, filesystem, other), mandatory deny paths, security limitations, Windows security model and known limitations. Skimmed: the library API details, the build and development sections, platform dependency lists, TLS termination internals. Condensed paraphrase.

## What it is

- `srt` (Anthropic Sandbox Runtime) is a lightweight tool that enforces filesystem and network limits on any process at the OS level, without a container. It works as a CLI and as a library. Install: `npm install -g @anthropic-ai/sandbox-runtime`.
- It uses `sandbox-exec` with generated Seatbelt profiles on macOS, `bubblewrap` on Linux, and on Windows (alpha) a dedicated `srt-sandbox` local user, a Windows Filtering Platform egress fence, a write-restricted token, and explicit ACLs.
- Labeled "Beta Research Preview", developed for Claude Code. APIs and config formats may change.
- Use cases: sandbox agents, local MCP servers, bash commands. Example: in `.mcp.json`, replace `"command": "npx"` with `"command": "srt"` and `"args": ["npx", "-y", "@modelcontextprotocol/server-filesystem"]`.

## Dual isolation model

- Both filesystem and network isolation are required. Without file isolation a compromised process could exfiltrate SSH keys. Without network isolation it could escape and reach the network.
- Reads: deny-then-allow. Default allow everywhere. `denyRead` blocks regions; `allowRead` re-allows paths inside them (`allowRead` wins over `denyRead`; a more specific `denyRead` such as `**/.env` still stays denied).
- Writes: allow-only. Default deny everywhere. `allowWrite` opens paths. `denyWrite` wins over `allowWrite`.
- Network: allow-only. Default no network. All traffic goes through proxies on the host: HTTP/HTTPS through an HTTP proxy, other TCP through a SOCKS5 proxy. On Linux the network namespace is removed and traffic crosses Unix sockets bind-mounted in. On macOS the Seatbelt profile allows one localhost port. On Windows a WFP filter blocks connects by the `srt-sandbox` account except loopback to the proxy port range (default 60080 to 60089).

## Usage

- Default with no settings file at `~/.srt-settings.json`: no network, no writes outside default write paths, unrestricted reads. A settings file that is empty, unreadable, or invalid is an error and `srt` exits (it does not fall back to defaults).
- `--settings <path>` picks a settings file. `--control-fd <fd>` lets a caller send config updates as one JSON object per line while the command runs. On macOS and Linux the sandboxed command does not get that descriptor (it is pointed at `/dev/null`). Network list updates apply on the next connection; filesystem rules do not change after start.
- `srt proxy` runs only the HTTP proxy with an external decider process.
- Library: `SandboxManager.initialize(config, askCallback)`, `wrapWithSandbox(command, ..., {commandId, commandText})`, `registerCommandNetworkLists(commandId, {allowedDomains})`, `reset()`. The ask callback answers for a host no rule decides. Only the exact value `true` allows; any other answer denies. A behavior change after 0.0.79: truthy non-`true` answers used to allow; they now deny. A per-command allow list needs an unguessable id of at least 128 bits (22 characters), because the id is the only thing binding a connection to a list. Evaluation order for a connection: `deniedDomains` denies; `allowedDomains` allows; `strictAllowlist` denies; per-command list allows; ask callback, else deny.

## Configuration (selected)

- `network.allowedDomains` (wildcards like `*.example.com`; optional `:port`), `network.deniedDomains` (checked first), `network.deniedDomainReasons` (model-facing reason shown in `<sandbox_violations>`), `network.allowUnixSockets`, `network.allowAllUnixSockets`, `network.allowLocalBinding` (default false), request rules `allowRead`/`allowWrite`/`askRead`/`askWrite`/`denyRead`/`denyWrite` (a deny beats an ask, an ask beats an allow) which need `tlsTerminate`, `network.refuseOpaqueTunnels`, `network.requireHostMatch` (421 on Host mismatch), `network.ambiguousRequestTarget` (`"refuse"` default, `"asSpelled"`, `"normalize"`), `network.allowPlaintextHeaderSet` (off by default), `network.stripResponseHeaders`.
- Unix sockets are blocked by default. On macOS `allowUnixSockets` takes paths. On Linux seccomp BPF (x64 and arm64) blocks socket creation and cannot filter by path; if seccomp is unavailable, sockets are unrestricted with a warning.
- `filesystem.denyRead`, `allowRead`, `allowWrite`, `denyWrite`. macOS takes git-style globs. On Linux `allowWrite` and `denyWrite` take literal paths only (a trailing `/**` is dropped); `denyRead` globs expand at wrap time, so files created later are not covered. A directory in `denyRead` appears inside the sandbox as an empty writable tmpfs directory.
- `credentials.envVars` and `credentials.files`: values the command must not read. `mode: "deny"` withholds; `mode: "mask"` puts a sentinel inside the sandbox and the proxy swaps the real value on allowed hosts. `credentials.sigv4` supports AWS signing.
- Other: `ignoreViolations`, `enableWeakerNestedSandbox` (for Docker; default false), `allowNestedUserNamespaces` (default false), `enableWeakerNetworkIsolation` (default false), `allowAppleEvents` (default false), `mandatoryDenySearchDepth` (default 3, range 1 to 10).
- Complete example config: `allowedDomains` of github.com, `*.github.com`, `npmjs.org`, `*.npmjs.org`; `deniedDomains` `malicious.com`; `denyRead: ["~/.ssh"]`; `allowWrite: [".", "src/", "test/", "/tmp"]`; `denyWrite: [".env", "config/production.json"]`.

## Mandatory deny paths

- These are blocked from writes even inside an allowed write path: shell config files (`.bashrc`, `.bash_profile`, `.zshrc`, `.zprofile`, `.profile`); `.gitconfig`, `.gitmodules`; `.ripgreprc`, `.mcp.json`; directories `.vscode/`, `.idea/`, `.claude/commands/`, `.claude/agents/`, `.git/hooks/`, and `.git/config`. Example: `srt 'echo "bad" > .git/hooks/pre-commit'` fails with "Operation not permitted". On Linux a protected path that does not exist yet is also blocked, and ancestor directories are pinned so they cannot be renamed. Linux search for dangerous files goes 3 levels deep by default.

## Security limitations (the README's own list)

- Network filtering restricts domains only. It does not inspect traffic. Broad domains such as `github.com` can allow exfiltration. Domain fronting may bypass filtering in some cases. Allowed hostnames are checked against denied resolved addresses (loopback, link-local, this host); other private ranges only if listed in `deniedResolvedAddresses`.
- `allowUnixSockets` for `/var/run/docker.sock` effectively hands over the host.
- Overly broad write access (to `$PATH` directories, system config, `.bashrc`, `.zshrc`) allows privilege escalation.
- Install `srt` outside every allowed write path. A copy in a writable `<project>/node_modules/` can be rewritten by a sandboxed command, and the next `srt` run would be unsandboxed. `checkDependencies()` warns.
- `enableWeakerNestedSandbox` "considerably weakens security". `enableWeakerNetworkIsolation` opens the `trustd` exfiltration path. `allowAppleEvents` lets a sandboxed command launch arbitrary apps outside the sandbox.
- Linux proxy bypass: traffic steering relies on `HTTP_PROXY`, `HTTPS_PROXY`, `ALL_PROXY` environment variables on some paths. Programs that ignore them cannot connect (the namespace has no other route). Planned: proxychains with `LD_PRELOAD`.
- Windows alpha: the child runs as `srt-sandbox` under a restricted token in a job object. Known gaps: Schannel TLS clients do not work; the WFP fence does not match a thread that sets the anonymous token before creating a socket, a token derived with `CreateRestrictedToken`, or traffic carried by system services (SMB through the kernel redirector); DNS through the system resolver (`Dnscache`) is not fenced; `proxyAuthToken` is visible in the runner's command line; per-exec `allowRead`/`allowWrite` overrides are unsupported; shared multi-user machines have limits.

## Related reading named by the README

- Claude Code sandboxing documentation; the Anthropic engineering post "Beyond Permission Prompts: Making Claude Code More Secure and Autonomous".
