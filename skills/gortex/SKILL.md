---
name: gortex
description: "Code-intelligence engine (zzet/gortex): indexes a repo into a queryable knowledge graph (257 languages) and answers symbol, call-chain, blast-radius and impact questions from the graph instead of reading whole files. Use before exploring or changing an unfamiliar codebase, or when a change's blast radius matters. CLI + MCP server + daemon, 100% local."
---

<!-- MUSE-ADAPT -->

## Muse adaptation — read first

This skill runs inside Muse's own environment, for Nasser. Where the original instructions below conflict with these points, these points win.

- Host: Linux VM (4 CPU, ~7 GB RAM, x86_64), no GPU. Toolchains live under the home directory only; never rely on system installs. For npm, always set npm_config_cache=/tmp/npm-cache.
- The user (Nasser) is Persian-speaking and phone-only; he has no computer. Deliverables reach him as files in this chat. Explain everything in simple Persian and translate every English label - his English is effectively zero.
- Register: two-way, comfortable, street-style, blunt and honest. No formalities.
- Never ask design-detail questions. Decide, build, then report shortly.
- For Nasser's own apps (Solina-Player, Solina-Launcher), follow the design decisions already recorded in memory (Material 3 Expressive, RTL Persian, Vazirmatn) and never copy another app's branding.
- UI copy: Persian first, Western (English) digits only, no em dashes in UI copy.
- Apply quality gates silently. Never paste internal gate or lint reports to the user; report outcomes in a few lines.
- Secrets never go into files, memory or chat output. Publishing anything publicly needs his explicit approval first.
- The original skill may name Claude Code tools (Read, Write, Edit, Glob, Grep, Bash). Use Muse's own tools instead (file read/write/edit, shell, browser). Use the browser tools for live pages and real-site screenshots.
- Video generation on this host is limited; never promise video output that a code-only path cannot deliver.

# Gortex

Code-intelligence engine: indexes a repository into a persistent knowledge
graph (functions, classes, call chains, routes, cross-repo contracts) and
answers questions from the graph, so an agent reads just what it needs
instead of whole files. Single static binary, 100% local, no network or
model download. Apache-2.0, Go.

- Binary: `~/workspace/gortex/gortex` (v0.64.12), symlinked as `~/.local/bin/gortex`
- Daemon store: `~/.gortex/` (config.yaml, store/, cache/daemon.log)
- Full docs: `~/workspace/gortex/README.md`, upstream docs at
  https://github.com/zzet/gortex/tree/main/docs

## Workflow

```sh
# Track a repo (auto-starts the daemon; --wait blocks until indexed)
gortex track <path> --wait --wait-timeout 5m

# What is tracked / fresh
gortex repos
gortex status

# ~500-token digest of a codebase (paste-into-chat scale summary)
gortex wakeup --path <repo>

# Ask the graph (symbol lookup, callers, blast radius, dataflow)
gortex query <query>
gortex analyze <kind> --help
gortex flow <symbol-a> <symbol-b>     # dataflow paths between two symbols
gortex clones                          # near-duplicate function clusters
gortex review <changeset>              # line-anchored review + verdict

# Any MCP tool by name, over the daemon
gortex call <tool> --arg key=value
gortex tools                           # list the MCP tool surface

# MCP server (stdio) for an agent that speaks MCP
gortex mcp
```

## Rules

- Track a repo before querying it. `wakeup`, `query` and friends take
  `--path <repo>`; the default is the current directory.
- The daemon is long-living but does NOT auto-restart after a VM
  replacement: if commands fail with "daemon not running", re-run
  `gortex track <path> --wait` (it auto-starts) or `gortex daemon start`.
  Do not install the systemd unit without the user's word.
- Indexing is fast for app repos (Solina Player fork: 30,868 nodes in 1.1s).
  Do NOT index the Solina OS source tree (201 GB) or the whole home
  directory — the track safety guard refuses broad roots anyway.
- First `track` can fail with `track_rejected` while the daemon is still
  starting; retry once after a few seconds.
- Telemetry is off by default; leave it off.
- Hermes install: upstream supports Hermes out of the box (`gortex init`
  configures detected agents). Installing on hermes-server is the user's
  call — offer it, do not do it unprompted.

## Verified (2026-12-01, this VM)

- v0.64.12, SHA256 verified against the release checksums.txt.
- Player fork indexed: 30,868 nodes / 1,590 files; `wakeup` returns real
  symbols (SettingsCategoryScreen, LibraryScreen, VideoPlayerScreen).
