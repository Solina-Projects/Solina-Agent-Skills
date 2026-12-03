# craft-anything

Craft Anything (ArtCraft) — open-source clean-room rebuild engine, 100% Rust.
Point it at a website/app/game, it studies how it works, an AI coding agent
builds a new version from observed behaviour (no copied code), then it checks
the build against the original and refines it.

## Install on this VM (done 2026-11-26)

- Version: **0.6.1** (release v0.6.1, 2026-11-12)
- Location: `~/workspace/craft-anything/craft-anything-0.6.1-linux-x86_64/`
- Binaries: `bin/craft-anything` (desktop app, needs GUI — not usable here)
  and `bin/craft-anything-cli` (the CLI — this is what runs on this VM)
- Symlinks: `~/.local/bin/craft-anything-cli` (note: `~/.local/bin` is NOT on
  PATH in exec shells — use the full path or export PATH first)
- Downloaded from the GitHub release tarball
  `craft-anything-0.6.1-linux-x86_64.tar.gz`, SHA-256 verified against the
  release SHA256SUMS.txt (83ec0730…).
- `craft-anything-cli doctor` → healthy. MCP self-test OK.
- Rust on this VM: 1.100.0 (`~/.cargo/bin/cargo`), satisfies the 1.97+
  requirement if building from source is ever needed.

## Key commands

```sh
CA=~/workspace/craft-anything/craft-anything-0.6.1-linux-x86_64/bin/craft-anything-cli
$CA --version
$CA doctor                 # install / agents / engines health
$CA ai detect              # list usable AI backends
$CA commands               # every tool (single huge JSON line)
$CA rebuild https://example.com "Recreate this website"
$CA rebuild - "A snake game in Rust" --rounds 1
$CA mcp                    # serve tools to an MCP client
$CA setup                  # connect to coding-agent apps
```

Projects go in `Documents/Craft Anything` by default; each project folder has
`craft.json`, `capture/`, `app/`, `checks/`, `investigation.cany/`, `inbox/`.

## AI backend status (2026-11-26)

- **No AI backend is set up yet.** Building needs a coding agent signed in.
- Detected by `ai detect`:
  - **Codex** at `/opt/hatch-image/bin/codex` (0.164.0-alpha.9) — backend
    added and enabled in Craft Anything 2026-11-26, BUT sign-in is BLOCKED:
    device-auth flow (`codex login --device-auth`) asked for a phone
    number and OpenAI rejects Iranian (+98) numbers (same block as
    2026-11-16 on hermes-server). User confirmed 2026-11-26 he has no
    usable number for it. Codex path is dead unless OpenAI changes this.
  - **Gemini (Google AI Studio)** — free key from aistudio.google.com/apikey,
    model gemini-3.8-flash. This is the remaining realistic path: user
    creates the key with his Google account and hands it over via the
    secure vault (never in chat), then
    `craft-anything-cli ai add --kind gemini --model gemini-3.8-flash`.
  - **Kimi K3.1 Pro via OpenRouter** — needs an OpenRouter key.
  - Claude Code / OpenCode on the boxd SSH hosts (stopped machines) — not live.
- README also lists Hermes as an ACP-capable agent; Hermes runs on
  hermes-server with FreeLLMAPI. Untested as a Craft Anything backend.
- "Questions and analysis" can also use Anthropic / OpenAI / OpenRouter /
  xAI keys or a local OpenAI-compatible server (Settings → AI).

## Other backends — checked 2026-11-27 (user asked «راه دیگه‌ای نداره؟»)

- `ai add --kind` accepts: anthropic, openai, openrouter,
  **openai_compatible** (with `--base-url`), agent_cli. So any
  OpenAI-compatible endpoint works, not just the detected ones.
- **FreeLLMAPI on hermes-server as `openai_compatible`** — the best
  no-new-signup path: router already live at http://127.0.0.1:3001/v1
  on hermes-server with ~328 free models, unified key already exists
  (saved only on the server, ~/.hermes/freellmapi_key.txt). BUT this VM
  cannot reach it directly: direct SSH to hermes-server (<server-ip>)
  and to boxd hosts is reset by the VM proxy, and Tailscale is
  disconnected (approval link expired). Realistic way: install/run
  craft-anything-cli ON hermes-server itself (binary tarball, no Rust
  needed) and point it at localhost:3001 with model `auto` — untested,
  needs user go-ahead for server-side install.
- **OpenRouter free key** — signup is email-only (no phone, no card);
  add as `--kind openrouter` with a **free** `:free` model, NOT the
  detected Kimi K3.1 Pro (paid on OpenRouter, $2/$10 per M tokens).
  Limits: free models ~50 requests/day, 20/min — a full rebuild may hit
  the cap mid-build. Real but weak.
- **Boxd SSH hosts** (`ai detect` lists Claude Code / OpenCode on
  boxd.sh, solina-build, solina-boxd) — machines are stopped/hibernated
  and neither agent is known signed-in there; not a free path.
- **Hermes via ACP** (`--kind agent_cli --acp`) — listed in README as
  ACP-capable and already wired to FreeLLMAPI, but same reachability
  problem as FreeLLMAPI above; untested.

## Install on hermes-server — DONE 2026-11-27 21:23 (user chose this path)

- Location: `~/craft-anything/craft-anything-0.6.1-linux-x86_64/` on
  hermes-server (EC2 i-0b964eed2a210bd35), tarball SHA-256 verified,
  `doctor` healthy, MCP self-test OK (30 tools). Installed via EC2
  Instance Connect browser task; AWS signed in as <aws-account-email>.
- Backend **FreeLLMAPI**: `ai add --kind openai_compatible --base-url
  http://127.0.0.1:3001/v1 --model auto --key-stdin FreeLLMAPI <
  ~/.hermes/freellmapi_key.txt` — key fed via stdin, never printed.
  `ai list`: enabled, key_stored. FreeLLMAPI container Up 2 weeks
  (healthy), 345 models.
- Test: `ai test FreeLLMAPI` SUCCEEDED, 2,923 ms, router picked
  `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free`, reply "ready".
- No rebuild run yet. To use it, run the CLI ON hermes-server
  (Instance Connect), not on this VM — this VM cannot reach
  FreeLLMAPI directly. Nothing else changed on the server (no
  sing-box/Hermes/FreeLLMAPI restart, no ports/security groups).

## Optional engines (doctor: info, not required)

Ghidra, adb (exists at ~/android-sdk/platform-tools but not on PATH),
jadx, apktool, chromium, frida, gdb, mitmproxy, binwalk, unblob, ilspy,
tshark, rizin, rtl_433, vineflower. Java and objdump are present (ok).

## Rules

- Clean room is the default: nothing inside the original is read (no code,
  files or page source) — only what a visitor can see. Deep mode (`--deep`)
  reads code/files; use only on software the user owns or may examine.
- Never bypass DRM, logins or anti-cheat. Rebuilds must not copy logos,
  photos or text unless the user owns them or has permission.
- Desktop app needs a GUI; on this headless VM use the CLI only.
