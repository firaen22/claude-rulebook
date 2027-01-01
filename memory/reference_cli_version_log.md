---
name: reference-cli-version-log
description: "Dated one-line CLI upgrade notes — housekeeping only, not bench findings. Canonical routing stamp: ~/.cursor/rulebook/memory/reference_subordinate_routing_map.md (mirror ~/.claude/memory/ for Obsidian sync until sync script retargets)."
metadata:
  node_type: memory
  type: reference
---

# CLI version log

Append-only. Each line is `--version` unless noted. Route-to table changes only when a finding says so.

## After a fleet / CLI upgrade (Cursor migration)

Edit in **`~/.cursor/rulebook/memory/`** in this order:

1. `reference_subordinate_routing_map.md` — VERSION STAMP (patch/minor: §2 route-to usually unchanged).
2. This file — append a table row.
3. Each touched `workflow_<tool>_subordinate.md` — `CLI VERSION` line.
4. Recompile lab repo `.claude/skills/delegation-routing` + `build-and-env` (or your compile script).
5. Mirror changed files to `~/.claude/memory/` if `sync-to-obsidian.sh` still sources there.
6. Optional on material bumps: `python3 ~/.claude/lib/dispatch.py … --pong`.

| Date | Component | Change | Notes |
|---|---|---|---|
| 2027-01-02 | brew | tesseract **5.5.7**; pkgconf **3.0.12** | Homebrew **7.0.25-73-g592d81b**; untrusted taps skipped |
| 2027-01-02 | grok / codex / opencode / agy / claude / cursor-agent / uv / npm globals | unchanged | `codex update` OK; daemon not running |
| 2027-01-01 | brew | xorgproto **2026.2**; simdjson **5.6.1**; apktool **3.1.0**; ggml **1.4.0** | Homebrew **7.0.25-30-g5ca2793**; untrusted taps skipped |
| 2027-01-01 | grok / codex / opencode / agy / claude / cursor-agent / uv / npm globals | unchanged | 2nd pass; `codex update` OK; daemon not running |
| 2027-01-01 | agy | 1.6.6 → **1.6.7** | patch within 1.6.x; **UNVERIFIED on 1.6.x** |
| 2027-01-01 | npm (global) | vercel **69.11.1→69.12.0** | firebase **16.0.1**; mcpvault **0.20.0** |
| 2027-01-01 | brew | Homebrew **7.0.24→7.0.25** | no formulae/cask upgrades |
| 2027-01-01 | grok / codex / opencode / claude / cursor-agent / uv / brew formulae | unchanged | `codex update` OK; daemon not running at update |
| 2026-12-31 | agy | 1.6.5 → **1.6.6** | patch within 1.6.x; **UNVERIFIED on 1.6.x** |
| 2026-12-31 | npm (global) | vercel **69.11.0→69.11.1** | firebase **16.0.1**; mcpvault **0.20.0** |
| 2026-12-31 | grok / codex / opencode / claude / cursor-agent / uv / brew formulae | unchanged | `codex update` OK; daemon not running at update |
| 2026-12-30 | opencode | 2.6.7 → **2.7.0** | patch within 2.x; **UNVERIFIED on 2.7.x** |
| 2026-12-30 | grok | 1.0.121 → **1.0.122** | patch; **UNVERIFIED on 1.0.122**; restart Grok |
| 2026-12-30 | agy | 1.6.4 → **1.6.5** | patch within 1.6.x; **UNVERIFIED on 1.6.x** |
| 2026-12-30 | cursor-agent | **2026.12.23-045d656→2026.12.29-c9d2c23** | not §2 subordinate |
| 2026-12-30 | npm (global) | vercel **69.10.0→69.11.0** | firebase **16.0.1**; mcpvault **0.20.0** |
| 2026-12-30 | codex / claude / uv / brew formulae | unchanged | brew **7.0.24**; codex daemon OK |
| 2026-12-29 | grok | 1.0.116 → **1.0.121** | patch; **UNVERIFIED on 1.0.121**; restart Grok |
| 2026-12-29 | brew | simdjson **5.6.0**; fontconfig **2.19.0**; node **26.15.1_3** | npm relink **11.21.3** |
| 2026-12-29 | codex / opencode / agy / claude / cursor-agent / uv / npm globals | unchanged | codex daemon OK |
| 2026-12-28 | brew | lz4 **1.11.1→1.12.0** | node **26.15.1_2** |
| 2026-12-28 | grok / codex / opencode / agy / claude / cursor-agent / uv / npm globals | unchanged | fleet confirm; codex daemon update OK |
| 2026-12-27 | brew | dav1d **1.5.5→1.6.0** | node **26.15.1_2** |
| 2026-12-27 | grok / codex / opencode / agy / claude / cursor-agent / uv / npm globals | unchanged | fleet confirm; codex daemon update OK |
| 2026-12-26 | Claude Code (native) | 2.1.357 → **2.1.358** | not a routing-map subordinate |
| 2026-12-26 | grok / codex / opencode / agy / cursor-agent / uv / npm / brew formulae | unchanged | fleet confirm; codex daemon update OK |
| 2026-12-25 | agy | 1.6.3 → **1.6.4** | patch within 1.6.x; UNVERIFIED on 1.6.x; `agy update` no-op |
| 2026-12-25 | brew | coreutils **9.12_1→9.13** | node **26.15.1_2** |
| 2026-12-25 | grok / codex / opencode / uv / claude / cursor-agent / npm globals | unchanged | fleet confirm; `npm update -g` refresh |
| 2026-12-24 | codex | 0.179.0 → **0.180.0** | MINOR; UNVERIFIED on 0.180.x; restart Codex |
| 2026-12-24 | agy | 1.6.2 → **1.6.3** | patch within 1.6.x; UNVERIFIED on 1.6.x; `agy update` no-op |
| 2026-12-24 | Claude Code (native) | 2.1.356 → **2.1.357** | not a routing-map subordinate |
| 2026-12-24 | cursor-agent | 2026.12.15-99da7c2 → **2026.12.23-045d656** | not a §2 subordinate |
| 2026-12-24 | npm (global) | vercel **69.8.0→69.10.0**; firebase-tools **16.0.1**; mcpvault **0.20.0** | `npm update -g` refresh |
| 2026-12-24 | brew | libarchive **3.8.11→3.8.12**; android-commandlinetools cask | node **26.15.1_2** |
| 2026-12-24 | grok / opencode / uv | unchanged | fleet confirm |
| 2026-12-23 | opencode | 2.6.6 → **2.6.7** | patch within 2.6.x; UNVERIFIED on 2.6.x |
| 2026-12-23 | agy | 1.6.1 → **1.6.2** | patch within 1.6.x; UNVERIFIED on 1.6.x; `agy update` no-op |
| 2026-12-23 | Claude Code (native) | 2.1.354 → **2.1.356** | not a routing-map subordinate |
| 2026-12-23 | npm (global) | vercel **69.7.0→69.8.0**; mcpvault **0.19.1→0.20.0**; firebase-tools **16.0.1** | `npm update -g` refresh |
| 2026-12-23 | brew | unchanged | node **26.15.1_2**; llvm **23.1.8** |
| 2026-12-23 | grok / codex / cursor-agent / uv | unchanged | fleet confirm |
| 2026-12-22 | Claude Code (native) | 2.1.353 → **2.1.354** | not a routing-map subordinate |
| 2026-12-22 | npm (global) | vercel **69.6.1→69.7.0**; firebase-tools **16.0.1**; mcpvault **0.19.1** | `npm update -g` refresh |
| 2026-12-22 | brew | simdjson **5.4.1→5.5.0**; libnghttp2 **1.71.0→1.72.0**; node **26.15.1_1→26.15.1_2** | brew **7.0.22**; `node --version` v26.15.1 |
| 2026-12-22 | grok / codex / opencode / agy / cursor-agent / uv | unchanged | fleet confirm; codex BG daemon update EPERM (bad cwd) — CLI OK |
| 2026-12-21 | opencode | 2.6.5 → **2.6.6** | patch within 2.6.x; UNVERIFIED on 2.6.x |
| 2026-12-21 | npm (global) | vercel **69.6.0→69.6.1**; firebase-tools **16.0.1**; mcpvault **0.19.1** | `npm update -g` refresh |
| 2026-12-21 | brew | llvm **23.1.7_1→23.1.8**; simdutf **9.5.1→9.6.0**; merve; pcre2; tesseract; ada-url; node **26.15.1_1** | `node --version` v26.15.1 |
| 2026-12-21 | grok / codex / agy / claude / cursor-agent / uv | unchanged | fleet confirm |
| 2026-12-20 | opencode | 2.6.4 → **2.6.5** | patch within 2.6.x; UNVERIFIED on 2.6.x |
| 2026-12-20 | npm (global) | vercel **69.5.1→69.6.0**; firebase-tools **16.0.1**; mcpvault **0.19.1** | `npm update -g` refresh |
| 2026-12-20 | brew | cmake **4.5.1→4.5.2**; glib **2.90.2→2.90.3**; radare2 **6.2.6→6.2.6_1** | brew 7.0.21 |
| 2026-12-20 | grok / codex / agy / claude / cursor-agent / uv | unchanged | fleet confirm |
| 2026-12-19 | grok | 1.0.112 → **1.0.116** | patch; UNVERIFIED on 1.0.116; restart Grok |
| 2026-12-19 | agy | 1.6.0 → **1.6.1** | patch within 1.6.x; UNVERIFIED on 1.6.x |
| 2026-12-19 | Claude Code (native) | 2.1.352 → **2.1.353** | not a routing-map subordinate |
| 2026-12-19 | opencode | 2.6.3 → **2.6.4** | patch within 2.6.x; UNVERIFIED on 2.6.x |
| 2026-12-19 | npm (global) | vercel **69.4.0→69.5.1**; firebase-tools **16.0.1**; mcpvault **0.19.1** | `npm update -g` (eve EEXIST on npm symlink) |
| 2026-12-19 | brew | node **26.15.0→26.15.1**; jpeg-turbo **3.2.1→3.2.2** | npm **12.2.3** on node |
| 2026-12-19 | codex / cursor-agent / uv | unchanged | fleet confirm |
| 2026-12-18 | codex | 0.178.0 → **0.179.0** | MINOR; UNVERIFIED on 0.179.x; restart Codex |
| 2026-12-18 | opencode | 2.5.1 → **2.6.3** | MINOR within 2.x; UNVERIFIED on 2.6.x |
| 2026-12-18 | agy | 1.5.32 → **1.6.0** | MINOR; UNVERIFIED on 1.6.x; `agy update` no-op |
| 2026-12-18 | Claude Code (native) | 2.1.350 → **2.1.352** | not a routing-map subordinate |
| 2026-12-18 | uv | 0.13.17 → **0.14.0** | MINOR; `uv self update` |
| 2026-12-18 | npm (global) | vercel **69.4.0**; firebase-tools **16.0.0→16.0.1**; mcpvault **0.19.1** | `npm update -g` refresh |
| 2026-12-18 | brew | gh **2.107.0→2.108.0** | brew 7.0.21 |
| 2026-12-18 | grok / cursor-agent | unchanged | fleet confirm |
| 2026-12-17 | agy | 1.5.31 → **1.5.32** | patch; UNVERIFIED on 1.5.x; stamp catch-up |
| 2026-12-17 | Claude Code (native) | 2.1.348 → **2.1.350** | not a routing-map subordinate |
| 2026-12-17 | uv | 0.13.15 → **0.13.17** | `uv self update` |
| 2026-12-17 | npm (global) | vercel **69.2.0→69.4.0**; firebase-tools **15.40.0→16.0.0**; mcpvault **0.19.1** | `npm update -g` |
| 2026-12-17 | brew | ggml **1.2.0→1.3.0**; llama.cpp **1.1.1→1.2.0** | brew 7.0.21 |
| 2026-12-17 | grok / codex / opencode / cursor-agent | unchanged | fleet confirm |
| 2026-12-16 | codex | 0.177.4 → **0.178.0** | MINOR; UNVERIFIED on 0.178.x |
| 2026-12-16 | cursor-agent | 2026.12.14-b001b4d → **2026.12.15-99da7c2** | not a routing-map subordinate |
| 2026-12-16 | Claude Code (native) | 2.1.347 → **2.1.348** | not a routing-map subordinate |
| 2026-12-16 | npm (global) | vercel **69.2.0**; firebase **15.40.0**; mcpvault **0.19.1** | `npm update -g` refresh |
| 2026-12-16 | brew | libomp **23.1.7→23.1.8** | brew 7.0.21 |
| 2026-12-16 | grok / opencode / agy / uv | unchanged | fleet confirm |
| 2026-12-15 | agy | 1.5.30 → **1.5.31** | patch; UNVERIFIED on 1.5.x |
| 2026-12-15 | cursor-agent | 2026.12.10-bbb5732 → **2026.12.14-b001b4d** | not a routing-map subordinate |
| 2026-12-15 | Claude Code (native) | 2.1.346 → **2.1.347** | not a routing-map subordinate |
| 2026-12-15 | npm (global) | vercel **69.1.0→69.2.0**; firebase **15.40.0**; mcpvault **0.19.1** | `npm update -g` |
| 2026-12-15 | codex / grok / opencode / uv / brew | unchanged | fleet confirm |
| 2026-12-14 | grok | 1.0.106 → **1.0.112** | patch; UNVERIFIED on 1.0.112; Grok Build CLI |
| 2026-12-14 | codex | 0.177.3 → **0.177.4** | patch within 0.177.x; UNVERIFIED on 0.177.x |
| 2026-12-14 | agy | 1.5.29 → **1.5.30** | patch; UNVERIFIED on 1.5.x |
| 2026-12-14 | uv | 0.13.14 → **0.13.15** | `uv self update` |
| 2026-12-14 | npm (global) | mcpvault **0.18.9→0.19.0**; vercel **69.1.0**; firebase **15.39.0** | `npm update -g` refresh |
| 2026-12-14 | brew | ffmpeg **9.1_1**; sdl2-compat; x265 **4.4** | brew 7.0.21 |
| 2026-12-14 | opencode / claude / cursor-agent | unchanged | 2.5.1; 2.1.346; 2026.12.10-bbb5732 |
| 2026-12-12 | codex | 0.176.0 → **0.177.3** | MINOR; UNVERIFIED on 0.177.x |
| 2026-12-12 | agy | 1.5.28 → **1.5.29** | patch; UNVERIFIED on 1.5.x |
| 2026-12-12 | Claude Code (native) | 2.1.345 → **2.1.346** | not a routing-map subordinate |
| 2026-12-12 | npm (global) | vercel **68.9.0→69.1.0**; firebase **15.39.0** | `npm update -g` |
| 2026-12-12 | brew | gh **2.106.1→2.107.0** | brew 7.0.20 |
| 2026-12-12 | grok / opencode / uv / cursor-agent | unchanged | fleet confirm |
| 2026-12-11 | codex | 0.175.0 → **0.176.0** | MINOR; UNVERIFIED on 0.176.x |
| 2026-12-11 | agy | 1.5.27 → **1.5.28** | patch; UNVERIFIED on 1.5.x |
| 2026-12-11 | uv | 0.13.13 → **0.13.14** | `uv self update` |
| 2026-12-11 | cursor-agent | 2026.12.04-3564be9 → **2026.12.10-bbb5732** | not a routing-map subordinate |
| 2026-12-11 | Claude Code (native) | 2.1.341 → **2.1.345** | not a routing-map subordinate |
| 2026-12-11 | npm (global) | firebase-tools **15.38.1→15.39.0**; vercel **68.9.0** | `npm update -g` |
| 2026-12-11 | grok / opencode / brew | unchanged | fleet confirm |
| 2026-12-10 | codex | 0.174.0 → **0.175.0** | MINOR; UNVERIFIED on 0.175.x |
| 2026-12-10 | opencode | 2.4.6 → **2.5.1** | MINOR within 2.x; UNVERIFIED on 2.5.x |
| 2026-12-10 | agy | 1.5.26 → **1.5.27** | patch; UNVERIFIED on 1.5.x |
| 2026-12-10 | Claude Code (native) | 2.1.340 → **2.1.341** | not a routing-map subordinate |
| 2026-12-10 | npm (global) | vercel **68.9.0**; firebase **15.38.1** | `npm update -g` refresh |
| 2026-12-10 | brew | node **26.15.0**; python@3.14 **3.14.11**; lame; merve | brew 7.0.20 |
| 2026-12-10 | grok / uv / cursor-agent | unchanged | 1.0.106; 0.13.13; 2026.12.04-3564be9 |
| 2026-12-09 | opencode | 2.4.5 → **2.4.6** | patch; UNVERIFIED on 2.4.6 |
| 2026-12-09 | agy | 1.5.25 → **1.5.26** | patch; UNVERIFIED on 1.5.x |
| 2026-12-09 | Claude Code (native) | 2.1.337 → **2.1.340** | not a routing-map subordinate |
| 2026-12-09 | npm (global) | vercel **68.7.0→68.9.0**; firebase **15.38.1** | `npm update -g` |
| 2026-12-09 | brew | sqlite **3.54.1→3.55.0** | brew 7.0.20 |
| 2026-12-09 | codex / grok / uv / cursor-agent | unchanged | fleet confirm |
| 2026-12-08 | grok | 1.0.104 → **1.0.106** | patch; UNVERIFIED on 1.0.106; Grok Build CLI |
| 2026-12-08 | npm (global) | vercel **68.6.0→68.7.0**; firebase **15.38.1** | `npm update -g` |
| 2026-12-08 | codex / opencode / agy / uv / claude / cursor-agent / brew | unchanged | fleet already latest; brew no upgrades |
| 2026-12-07 | codex / grok / opencode / agy / uv / claude / cursor-agent | unchanged | fleet already latest |
| 2026-12-07 | npm (global) | vercel **68.6.0**; firebase **15.38.1** | `npm update -g` refresh |
| 2026-12-07 | brew | llvm **23.1.7_1**; simdjson **5.4.1**; z3 **5.5.0** | brew 7.0.19 |
| 2026-12-06 | grok | 1.0.100 → **1.0.104** | patch; UNVERIFIED on 1.0.104; Grok Build CLI |
| 2026-12-06 | opencode | 2.4.4 → **2.4.5** | patch; UNVERIFIED on 2.4.x |
| 2026-12-06 | agy | 1.5.24 → **1.5.25** | patch; UNVERIFIED on 1.5.x |
| 2026-12-06 | codex / uv / claude / cursor-agent | unchanged | 0.174.0; 0.13.13; 2.1.337; 2026.12.04-3564be9 |
| 2026-12-06 | npm (global) | vercel **68.6.0**; firebase **15.38.1** | `npm update -g` refresh |
| 2026-12-06 | brew | node **26.14.0_2**; simdjson; llama.cpp; pango | brew 7.0.19 |
| 2026-12-05 | codex | 0.173.0 → **0.174.0** | MINOR; UNVERIFIED on 0.174.x |
| 2026-12-05 | agy | 1.5.23 → **1.5.24** | patch; UNVERIFIED on 1.5.x |
| 2026-12-05 | uv | 0.13.12 → **0.13.13** | `uv self update` |
| 2026-12-05 | grok / opencode | unchanged | 1.0.100; 2.4.4 |
| 2026-12-05 | Claude Code (native) | 2.1.336 → **2.1.337** | not a routing-map subordinate |
| 2026-12-05 | cursor-agent | 2026.12.02-8b70b6c → **2026.12.04-3564be9** | not a routing-map subordinate |
| 2026-12-05 | npm (global) | vercel **68.6.0**; firebase **15.38.1** | `npm update -g` OK |
| 2026-12-05 | brew | gh, ggml, libffi, mpg123, xz, z3 | brew 7.0.19 |
| 2026-12-04 | agy | 1.5.22 → **1.5.23** | patch; UNVERIFIED on 1.5.x |
| 2026-12-04 | codex / grok / opencode / uv / cursor-agent | unchanged | 0.173.0; 1.0.100; 2.4.4; 0.13.12; 2026.12.02-8b70b6c |
| 2026-12-04 | Claude Code (native) | 2.1.335 → **2.1.336** | not a routing-map subordinate |
| 2026-12-04 | npm (global) | **failed** | EEXIST `/opt/homebrew/bin/npx`; vercel 68.2.0 |
| 2026-12-04 | brew | node **26.14.0_1**; llhttp; ca-certificates | brew 7.0.19 |
| 2026-12-03 | codex | 0.172.0 → **0.173.0** | MINOR; UNVERIFIED on 0.173.x |
| 2026-12-03 | grok | 1.0.97 → **1.0.100** | patch; UNVERIFIED on 1.0.100 |
| 2026-12-03 | opencode | 2.4.3 → **2.4.4** | patch; UNVERIFIED on 2.4.x |
| 2026-12-03 | agy | 1.5.21 → **1.5.22** | patch; UNVERIFIED on 1.5.x |
| 2026-12-03 | uv | unchanged | 0.13.12 |
| 2026-12-03 | Claude Code (native) | 2.1.334 → **2.1.335** | not a routing-map subordinate |
| 2026-12-03 | cursor-agent | 2026.12.01-2cce722 → **2026.12.02-8b70b6c** | not a routing-map subordinate |
| 2026-12-03 | npm (global) | vercel **68.2.0**; firebase **15.37.0** | `npm update -g` refresh |
| 2026-12-03 | brew | llvm/libomp/openssl@4/sdl3/android-platform-tools | brew 7.0.19 |
| 2026-12-02 | grok | 1.0.96 → **1.0.97** | patch; UNVERIFIED on 1.0.97 |
| 2026-12-02 | agy | 1.5.20 → **1.5.21** | patch; UNVERIFIED on 1.5.x |
| 2026-12-02 | uv | 0.13.10 → **0.13.12** | `uv self update` |
| 2026-12-02 | codex / opencode | unchanged | 0.172.0; 2.4.3 |
| 2026-12-02 | Claude Code (native) | 2.1.333 → **2.1.334** | not a routing-map subordinate |
| 2026-12-02 | cursor-agent | 2026.11.30-6facbbb → **2026.12.01-2cce722** | not a routing-map subordinate |
| 2026-12-02 | npm (global) | vercel **68.2.0**; firebase **15.37.0** | was vercel 68.0.0 |
| 2026-12-02 | brew | node **26.14.0** | npm/npx relink |
| 2026-12-01 | grok | 1.0.92 → **1.0.96** | patch; UNVERIFIED on 1.0.96 |
| 2026-12-01 | codex / opencode / agy / uv | unchanged | 0.172.0; 2.4.3; 1.5.20; 0.13.10 |
| 2026-12-01 | Claude Code (native) | 2.1.332 → **2.1.333** | not a routing-map subordinate |
| 2026-12-01 | cursor-agent | 2026.11.22-e9042b2 → **2026.11.30-6facbbb** | not a routing-map subordinate |
| 2026-12-01 | npm (global) | vercel **68.0.0**; firebase **15.37.0** | `npm update -g` refresh |
| 2026-12-01 | brew | simdutf **9.5.1** | brew 7.0.18 |
| 2026-11-30 | opencode | 2.4.2 → **2.4.3** | patch; UNVERIFIED on 2.4.x |
| 2026-11-30 | codex / grok / agy / uv / claude / cursor-agent | unchanged | 0.172.0; 1.0.92; 1.5.20; 0.13.10; 2.1.332 |
| 2026-11-30 | npm (global) | vercel **68.0.0**; firebase **15.37.0** | `npm update -g` refresh |
| 2026-11-30 | brew | none upgraded | refresh only |
| 2026-11-29 | codex / grok / opencode / uv / claude / cursor-agent | unchanged | 0.172.0; 1.0.92; 2.4.2; 0.13.10; 2.1.332 |
| 2026-11-29 | agy | 1.5.18 → **1.5.20** | patch; UNVERIFIED on 1.5.x |
| 2026-11-29 | npm (global) | vercel **68.0.0**; firebase **15.37.0** | `npm update -g` refresh |
| 2026-11-29 | brew | none upgraded | refresh only |
| 2026-11-28 | codex / grok / opencode / agy / uv / claude / cursor-agent | unchanged | fleet already latest |
| 2026-11-28 | npm (global) | vercel **68.0.0**; firebase **15.37.0** | was vercel 67.0.0 |
| 2026-11-28 | brew | none upgraded | brew 7.0.17 |
| 2026-11-27 | codex / grok / opencode / uv / claude / cursor-agent | unchanged | 0.172.0; 1.0.92; 2.4.2; 0.13.10; 2.1.332 |
| 2026-11-27 | agy | 1.5.17 → **1.5.18** | patch; UNVERIFIED on 1.5.x |
| 2026-11-27 | npm (global) | vercel **67.0.0**; firebase **15.37.0** | `npm update -g` refresh |
| 2026-11-27 | brew | libffi 3.8.2, gh 2.106.0, ggml 1.1.1, llama.cpp 1.1.0, tesseract 5.5.5 | 5 formulae |
| 2026-11-26 | codex / grok / uv / cursor-agent | unchanged | 0.172.0; 1.0.92; 0.13.10; 2026.11.22-e9042b2 |
| 2026-11-26 | opencode | 2.4.1 → **2.4.2** | patch; UNVERIFIED on 2.4.x |
| 2026-11-26 | agy | 1.5.16 → **1.5.17** | patch; UNVERIFIED on 1.5.x |
| 2026-11-26 | Claude Code (native) | 2.1.331 → **2.1.332** | not a routing-map subordinate |
| 2026-11-26 | npm (global) | vercel **67.0.0**; firebase **15.37.0** | `npm update -g` |
| 2026-11-26 | brew | glib 2.90.2, zstd 1.6.0, ggml 1.1.0 | 3 formulae |
| 2026-11-25 | codex | 0.171.0 → **0.172.0** | MINOR; UNVERIFIED on 0.172.x |
| 2026-11-25 | opencode | 2.3.2 → **2.4.1** | MINOR; UNVERIFIED on 2.4.x |
| 2026-11-25 | agy | 1.5.14 → **1.5.16** | patch; UNVERIFIED on 1.5.x |
| 2026-11-25 | uv | 0.13.9 → **0.13.10** | patch |
| 2026-11-25 | grok / cursor-agent | unchanged | 1.0.92; 2026.11.22-e9042b2 |
| 2026-11-25 | Claude Code (native) | 2.1.330 → **2.1.331** | not a routing-map subordinate |
| 2026-11-25 | npm (global) | update **failed** | `File exists: /opt/homebrew/bin/npm`; vercel 66.6.0; firebase 15.37.0 |
| 2026-11-25 | brew | node 26.13.1_4, ffmpeg 9.1, simdjson 5.3.0, … | brew 7.0.16 |
| 2026-11-23 | codex / grok / opencode / agy / uv / claude / cursor-agent | unchanged | fleet already latest |
| 2026-11-23 | npm (global) | vercel **66.6.0**; firebase **15.37.0** | `npm update -g` refresh |
| 2026-11-23 | brew | none upgraded | refresh only |
| 2026-11-22 | codex / grok / opencode / uv / claude | unchanged | 0.171.0; 1.0.92; 2.3.2; 0.13.9; 2.1.330 |
| 2026-11-22 | agy | 1.5.13 → **1.5.14** | patch; UNVERIFIED on 1.5.x |
| 2026-11-22 | cursor-agent | 2026.11.19-f005e9d → **2026.11.22-e9042b2** | not a routing-map subordinate |
| 2026-11-22 | npm (global) | vercel **66.6.0**; firebase **15.37.0** | `npm update -g` refresh |
| 2026-11-22 | brew | harfbuzz **15.2.0** | 1 formula |
| 2026-11-21 | codex | 0.170.0 → **0.171.0** | MINOR; UNVERIFIED on 0.171.x |
| 2026-11-21 | grok | 1.0.89 → **1.0.92** | patch; UNVERIFIED on 1.0.92 |
| 2026-11-21 | opencode / agy / uv / cursor-agent | unchanged | 2.3.2; 1.5.13; 0.13.9; 2026.11.19-f005e9d |
| 2026-11-21 | Claude Code (native) | 2.1.329 → **2.1.330** | not a routing-map subordinate |
| 2026-11-21 | npm (global) | vercel **66.6.0**; firebase **15.37.0** | `npm update -g` |
| 2026-11-21 | brew | nbytes **0.1.5**; ada-url **4.1.1** | 2 formulae |
| 2026-11-20 | codex / grok / opencode / uv | unchanged | 0.170.0; 1.0.89; 2.3.2; 0.13.9 |
| 2026-11-20 | agy | 1.5.12 → **1.5.13** | patch; UNVERIFIED on 1.5.x |
| 2026-11-20 | Claude Code (native) | 2.1.327 → **2.1.329** | not a routing-map subordinate |
| 2026-11-20 | cursor-agent | 2026.11.17-f532c45 → **2026.11.19-f005e9d** | stamp catch-up |
| 2026-11-20 | npm (global) | vercel **66.4.0**; firebase **15.37.0**; npm **12.2.3** | `npm update -g` |
| 2026-11-20 | brew | 8 formulae upgraded | llvm 23.1.6, gh 2.105.0, openjdk family, cmake, fontconfig, ada-url |
| 2026-11-19 | codex | 0.169.1 → **0.170.0** | MINOR; UNVERIFIED on 0.170.x |
| 2026-11-19 | grok | 1.0.88 → **1.0.89** | patch; UNVERIFIED on 1.0.89 |
| 2026-11-19 | opencode | 2.3.0 → **2.3.2** | patch; UNVERIFIED on 2.3.x |
| 2026-11-19 | agy | 1.5.10 → **1.5.12** | patch; UNVERIFIED on 1.5.x |
| 2026-11-19 | cursor-agent | 2026.11.13 → **2026.11.17-f532c45** | not a routing-map subordinate |
| 2026-11-19 | Claude / uv / node | unchanged | 2.1.327; 0.13.9; v26.13.1 |
| 2026-11-19 | npm (global) | vercel **66.2.0**; firebase **15.37.0** | `npm update -g` |
| 2026-11-19 | brew | upgrade **interrupted** | llvm pending |
| 2026-11-18 | codex | 0.169.0 → **0.169.1** | patch; UNVERIFIED on 0.169.x |
| 2026-11-18 | grok | 1.0.77 → **1.0.88** | patch; UNVERIFIED on 1.0.88 |
| 2026-11-18 | agy | 1.5.9 → **1.5.10** | patch; UNVERIFIED on 1.5.x |
| 2026-11-18 | uv | 0.13.8 → **0.13.9** | patch |
| 2026-11-18 | Claude Code (native) | 2.1.326 → **2.1.327** | not a routing-map subordinate |
| 2026-11-18 | opencode / cursor-agent | unchanged | 2.3.0; 2026.11.13 |
| 2026-11-18 | npm (global) | vercel **65.17.0**; `npm update -g` | firebase 15.36.0 |
| 2026-11-18 | brew | libomp 23.1.6, pkgconf, dav1d | not subordinates |
| 2026-11-17 | codex / grok / opencode / agy / uv / cursor-agent | unchanged | already latest |
| 2026-11-17 | Claude Code (native) | 2.1.325 → **2.1.326** | not a routing-map subordinate |
| 2026-11-17 | npm (global) | `npm update -g` refresh | vercel 65.16.0; firebase 15.36.0 |
| 2026-11-17 | brew | none upgraded | brew 7.0.14 |
| 2026-11-16 | codex / grok / opencode / agy / uv / claude / cursor-agent | unchanged | already latest |
| 2026-11-16 | npm (global) | `npm update -g` refresh | vercel 65.16.0; firebase 15.36.0 |
| 2026-11-16 | brew | node 26.13.1_2, simdjson 5.2.0, simdutf 9.4.0, … | `node --version` v26.13.1 |
| 2026-11-15 | agy | 1.5.8 → **1.5.9** | patch; UNVERIFIED on 1.5.x |
| 2026-11-15 | codex / grok / opencode / uv / claude / cursor-agent | unchanged | already latest |
| 2026-11-15 | npm (global) | vercel **65.16.0**; `npm update -g` | firebase-tools 15.36.0 |
| 2026-11-15 | brew | libffi **3.8.1** | not subordinates |
| 2026-11-14 | codex | 0.167.2 → **0.169.0** | MINOR; UNVERIFIED on 0.169.x |
| 2026-11-14 | opencode | 2.2.7 → **2.3.0** | MINOR; UNVERIFIED on 2.3.x |
| 2026-11-14 | agy | 1.5.7 → **1.5.8** | patch; UNVERIFIED on 1.5.x |
| 2026-11-14 | Claude Code (native) | 2.1.323 → **2.1.325** | not a routing-map subordinate |
| 2026-11-14 | cursor-agent | 2026.11.11 → **2026.11.13-eacade1** | not a routing-map subordinate |
| 2026-11-14 | grok / uv / node | unchanged | node v26.13.1 |
| 2026-11-14 | npm (global) | `npm update -g` refresh | vercel 65.15.0; firebase 15.36.0 |
| 2026-11-14 | brew | llvm, gh, cmake, ggml, llama.cpp, … | 7 formulae |
| 2026-11-13 | codex / grok / opencode / agy / cursor-agent | unchanged | §2 stamp unchanged |
| 2026-11-13 | uv | 0.13.7 → **0.13.8** | `uv self update` patch |
| 2026-11-13 | Claude Code (native) | 2.1.322 → **2.1.323** | not a routing-map subordinate |
| 2026-11-13 | node (Homebrew) | v26.13.0 → **v26.13.1** | npm reset → **12.2.2** |
| 2026-11-13 | npm (global) | vercel **65.15.0**; `npm update -g` | firebase-tools 15.36.0 |
| 2026-11-13 | brew | node, z3 5.4.1, little-cms2 2.20 | llvm not upgraded |
| 2026-11-12 | codex | 0.167.0 → **0.167.2** | patch; UNVERIFIED on 0.167.x |
| 2026-11-12 | opencode | 2.2.6 → **2.2.7** | patch; UNVERIFIED on 2.2.x |
| 2026-11-12 | agy | 1.5.3 → **1.5.7** | patch; UNVERIFIED on 1.5.x |
| 2026-11-12 | Claude Code (native) | 2.1.321 → **2.1.322** | not a routing-map subordinate |
| 2026-11-12 | cursor-agent | 2026.11.05 → **2026.11.11-b912975** | not a routing-map subordinate |
| 2026-11-12 | grok / uv / node | unchanged | grok 1.0.77; node v26.13.0 |
| 2026-11-12 | npm (global) | firebase-tools **15.36.0**; `npm update -g` | vercel 65.14.0 |
| 2026-11-12 | brew | upgrade **interrupted** (llvm) | node 26.13.1 pending |
| 2026-11-10 | Claude Code (native) | 2.1.319 → **2.1.321** | not a routing-map subordinate |
| 2026-11-10 | codex / grok / opencode / agy / uv / cursor-agent | unchanged | already latest |
| 2026-11-10 | npm (global) | vercel **65.14.0**; `npm update -g` | firebase-tools 15.35.0 |
| 2026-11-10 | brew | no formula upgrades | brew 7.0.13 |
| 2026-11-09 | codex / grok / opencode / agy / uv | unchanged | already latest |
| 2026-11-09 | Claude Code / cursor-agent | unchanged | 2.1.319; 2026.11.05 |
| 2026-11-09 | npm (global) | `npm update -g` refresh | vercel 65.12.1; firebase-tools 15.35.0 |
| 2026-11-09 | brew | none upgraded | `brew upgrade` no-op |
| 2026-11-08 | codex | 0.166.0 → **0.167.0** | MINOR; UNVERIFIED on 0.167.x |
| 2026-11-08 | opencode | 2.2.5 → **2.2.6** | patch; UNVERIFIED on 2.2.x |
| 2026-11-08 | agy | 1.5.1 → **1.5.3** | stamp catch-up; UNVERIFIED on 1.5.x |
| 2026-11-08 | Claude Code (native) | 2.1.318 → **2.1.319** | not a routing-map subordinate |
| 2026-11-08 | grok / uv / cursor-agent | unchanged | already latest |
| 2026-11-08 | npm (global) | vercel **65.12.1**; `npm update -g` | firebase-tools 15.35.0 |
| 2026-11-08 | brew | fmt 12.2.1; radare2 6.2.6 | not subordinates |
| 2026-11-06 | grok | 1.0.70 → **1.0.77** | patch; UNVERIFIED on 1.0.77 |
| 2026-11-06 | agy | 1.5.0 → **1.5.1** | patch; UNVERIFIED on 1.5.x |
| 2026-11-06 | cursor-agent | 2026.10.22 → **2026.11.05-86047df** | not a §2 subordinate |
| 2026-11-06 | codex / opencode / uv / Claude | unchanged | already latest |
| 2026-11-06 | npm | **12.2.1 → 12.2.2**; `npm update -g` | vercel 65.11.0 |
| 2026-11-06 | brew | llama.cpp 0.9.0; harfbuzz; ca-certificates; android-platform-tools | not subordinates |
| 2026-11-05 | agy | 1.4.12 → **1.5.0** | MINOR; UNVERIFIED on 1.5.x |
| 2026-11-05 | codex / grok / opencode / uv / Claude / cursor-agent | unchanged | already latest |
| 2026-11-05 | npm (global) | firebase-tools **15.35.0**; `npm update -g` | vercel 65.11.0 |
| 2026-11-05 | brew | lz4 1.11.0; llvm/libomp 23.1.5; ggml 0.29.0 | not subordinates |
| 2026-11-04 | uv | 0.13.6 → **0.13.7** | patch; not a §2 subordinate |
| 2026-11-04 | Claude Code (native) | 2.1.316 → **2.1.318** | not a routing-map subordinate |
| 2026-11-04 | codex / grok / opencode / agy / cursor-agent | unchanged | already latest |
| 2026-11-04 | npm (global) | vercel **65.11.0**; `npm update -g` | firebase-tools 15.34.2 |
| 2026-11-04 | brew | sdl3 3.4.18 → **3.4.20** | not subordinates |
| 2026-11-03 | fleet (subordinates) | unchanged | codex 0.166.0, grok 1.0.70, opencode 2.2.5, agy 1.4.12, uv 0.13.6 |
| 2026-11-03 | Claude Code / cursor-agent | unchanged | 2.1.316 / 2026.10.22-27dcf5f |
| 2026-11-03 | npm (global) | `npm update -g` refresh | vercel 65.9.0; firebase-tools 15.34.2 |
| 2026-11-03 | brew | svt-av1 4.3.0; libnghttp2 1.71.0 | not subordinates |
| 2026-11-02 | fleet (subordinates) | unchanged | codex 0.166.0, grok 1.0.70, opencode 2.2.5, agy 1.4.12, uv 0.13.6 |
| 2026-11-02 | Claude Code (native) | unchanged | 2.1.316 |
| 2026-11-02 | npm (global) | `npm update -g` refresh | vercel 65.9.0; firebase-tools 15.34.2 |
| 2026-11-02 | brew | simdjson 5.1.0 → **5.1.1** | not subordinates |
| 2026-11-01 | opencode | 2.2.3 → **2.2.5** | patch; UNVERIFIED on 2.2.x |
| 2026-11-01 | agy | 1.4.11 → **1.4.12** | stamp catch-up; already on disk |
| 2026-11-01 | Claude Code (native) | 2.1.314 → **2.1.316** | not a routing-map subordinate |
| 2026-11-01 | codex / grok / uv / cursor-agent | unchanged | already latest |
| 2026-11-01 | node (brew) | 26.13.0_1 → **26.13.0_2** | npm **12.2.1** |
| 2026-11-01 | npm (global) | vercel **65.9.0**; `npm update -g` | firebase-tools 15.34.2 |
| 2026-11-01 | brew | simdjson 5.1.0; libarchive 3.8.11 | not subordinates |
| 2026-10-30 (eve) | opencode | 2.2.2 → **2.2.3** | patch; UNVERIFIED on 2.2.x |
| 2026-10-30 (eve) | agy | 1.4.10 → **1.4.11** | patch; UNVERIFIED on 1.4.x |
| 2026-10-30 (eve) | codex / grok / uv / Claude / cursor-agent | unchanged | already latest |
| 2026-10-30 (eve) | npm (global) | `npm update -g` refresh | vercel 65.8.0; firebase-tools 15.34.2 |
| 2026-10-30 | codex | 0.165.0 → **0.166.0** | MINOR; UNVERIFIED on 0.166.x |
| 2026-10-30 | opencode | 2.2.0 → **2.2.2** | patch; UNVERIFIED on 2.2.x |
| 2026-10-30 | agy | 1.4.9 → **1.4.10** | stamp catch-up; already on disk |
| 2026-10-30 | Claude Code (native) | 2.1.312 → **2.1.314** | not a routing-map subordinate |
| 2026-10-30 | node (brew) | 26.12.1 → **26.13.0** | npm reset → reinstalled 12.2.1 |
| 2026-10-30 | npm (global) | vercel 65.8.0; firebase-tools 15.34.2 | not subordinates |
| 2026-10-30 | brew | fribidi, ggml, jpeg-turbo, llama.cpp, simdjson, tesseract, z3 | not subordinates |
| 2026-10-30 | grok / uv | unchanged | 1.0.70 / 0.13.6 |
| 2026-10-28 | codex | 0.164.0 → **0.165.0** | MINOR; UNVERIFIED on 0.165.x |
| 2026-10-28 | opencode | 2.1.4 → **2.2.0** | MINOR; UNVERIFIED on 2.2.x |
| 2026-10-28 | agy | 1.4.7 → **1.4.9** | patch (via 1.4.8); UNVERIFIED on 1.4.x |
| 2026-10-28 | Claude Code (native) | 2.1.311 → **2.1.312** | not a routing-map subordinate |
| 2026-10-28 | grok / uv / node | unchanged | 1.0.70 / 0.13.6 / 26.12.1 |
| 2026-10-28 | npm (global) | vercel **65.5.0**; `npm update -g` | not subordinates |
| 2026-10-28 | brew | cmake, openjdk@17/@21/@25, simdjson, simdutf, ollama-app | not subordinates |
| 2026-10-27 | uv | 0.13.5 → **0.13.6** | not a subordinate |
| 2026-10-27 | Claude Code (native) | 2.1.310 → **2.1.311** | not a routing-map subordinate |
| 2026-10-27 | codex / grok / opencode / agy | unchanged | already latest |
| 2026-10-27 | npm (global) | `npm update -g`; vercel **65.3.1** | not subordinates |
| 2026-10-27 | brew | gh 2.103.3, python@3.14 3.14.10 | not subordinates |
| 2026-10-26 | fleet (subordinates) | unchanged | codex 0.164.0, grok 1.0.70, opencode 2.1.4, agy 1.4.7, uv 0.13.5 |
| 2026-10-26 | npm (global) | `npm update -g`; npm **12.2.1** after node bottle reset | not subordinates |
| 2026-10-26 | brew | node 26.12.1_1, openssl@4 4.1.0, harfbuzz, icu4c@78, simdutf, tesseract, z3 | not subordinates |
| 2026-10-25 | grok | 1.0.67 → **1.0.70** | patch; UNVERIFIED on 1.0.70 |
| 2026-10-25 | agy | 1.4.6 → **1.4.7** | stamp catch-up; already on disk |
| 2026-10-25 | Claude Code (native) | 2.1.309 → **2.1.310** | not a routing-map subordinate |
| 2026-10-25 | codex / opencode / uv / node | unchanged | 0.164.0 / 2.1.4 / 0.13.5 / 26.12.1 |
| 2026-10-25 | npm (global) | `npm update -g` | not subordinates |
| 2026-10-25 | brew | gh 2.103.2, openjdk 27.0.1.0.3, ollama-app 0.40.11 | not subordinates |
| 2026-10-23 | codex | 0.163.0 → **0.164.0** | MINOR; UNVERIFIED on 0.164.x |
| 2026-10-23 | opencode | 2.1.2 → **2.1.4** | patch (via 2.1.3); UNVERIFIED on 2.1.x |
| 2026-10-23 | agy | 1.4.5 → **1.4.6** | patch; UNVERIFIED on 1.4.x |
| 2026-10-23 | Claude Code (native) | 2.1.308 → **2.1.309** | not a routing-map subordinate |
| 2026-10-23 | cursor-agent | → **2026.10.22-27dcf5f** | already latest this pass |
| 2026-10-23 | npm (global) | mcpvault 0.17.1; vercel 65.2.0 | not subordinates |
| 2026-10-23 | brew | harfbuzz 15, openjdk 27.0.1, ollama-app 0.40.9 | not subordinates |
| 2026-10-23 | grok / uv / node | unchanged | 1.0.67 / 0.13.5 / 26.12.1 |
| 2026-10-22 | Claude Code (native) | 2.1.302 → **2.1.308** | security-priority; not a routing-map subordinate; past recent Claude Code CVEs |
| 2026-10-22 | agy | 1.4.3 → **1.4.5** | patch (via 1.4.4); UNVERIFIED on 1.4.x |
| 2026-10-22 | grok | 1.0.62 → **1.0.67** | patch; UNVERIFIED on 1.0.67 |
| 2026-10-22 | uv | 0.13.4 → **0.13.5** | not a subordinate |
| 2026-10-22 | opencode / codex | unchanged | 2.1.2 / 0.163.0 already latest |
| 2026-10-22 | npm (global) | npm 12.2.1; firebase-tools 15.34.1 | node brew bump had reset npm to 11.20.0 |
| 2026-10-22 | brew | gh 2.103.0, node 26.12.1, llvm, brotli, ollama-app, python@3.14 | not subordinates |
| 2026-10-22 | supply-chain check | clean | no tensorlake@0.5.144, no LiteLLM 1.107.0, no Gemini CLI |
| 2026-10-21 | opencode | 2.0.32 → **2.1.2** | MINOR; UNVERIFIED on 2.1.x |
| 2026-10-21 | agy | 1.4.2 → **1.4.3** | patch; stamp catch-up |
| 2026-10-21 | uv | 0.13.1 → **0.13.4** | not a subordinate |
| 2026-10-21 | codex / grok | unchanged | already latest |
| 2026-10-21 | npm (global) | `npm update -g` | not subordinates |
| 2026-10-21 | brew | openjdk@17/21, gh, ollama-app, ca-certificates, … | not subordinates |
| 2026-10-19 | agy | 1.4.0 → **1.4.2** | patch; stamp catch-up; UNVERIFIED on 1.4.x |
| 2026-10-19 | codex / grok / opencode / uv | unchanged | upgrade pass already latest |
| 2026-10-19 | npm (global) | `npm update -g` | not subordinates |
| 2026-10-19 | brew | sqlite, z3, coreutils, simdutf, libunistring, pkgconf, libx11, libxrender, ollama-app | not subordinates |
| 2026-10-17 | grok | 1.0.60 → **1.0.62** | patch via `grok update`; UNVERIFIED on 1.0.62 |
| 2026-10-17 | opencode | 2.0.30 → **2.0.32** | patch; 2.0.x UNVERIFIED |
| 2026-10-17 | agy | 1.3.6 → **1.4.0** | MINOR; UNVERIFIED on 1.4.x |
| 2026-10-17 | codex / uv | unchanged | already 0.163.0 / 0.13.1 |
| 2026-10-17 | npm (global) | `npm update -g` | not subordinates |
| 2026-10-17 | brew | z3, llvm, llama.cpp, hdrhistogram_c | not subordinates |
| 2026-10-15 | fleet (upgrade pass) | unchanged | subordinates already latest; `npm update -g`; brew simdjson 5.0.4→**5.0.5** |
| 2026-10-15 | opencode | 2.0.28 → **2.0.29** | patch; 2.0.x UNVERIFIED |
| 2026-10-15 | agy | 1.3.3 → **1.3.5** | patch; UNVERIFIED on 1.3.x |
| 2026-10-15 | uv | 0.13.0 → **0.13.1** | not a subordinate |
| 2026-10-14 | opencode | 2.0.27 → **2.0.28** | patch via `opencode upgrade`; 2.0.x scores still UNVERIFIED |
| 2026-10-14 | codex / grok / agy / uv | unchanged | already latest |
| 2026-10-14 | npm (global) | `npm update -g` | not subordinates |
| 2026-10-14 | brew | openssl@3 3.6.5 → **3.5.9** | bottle downgrade pin; not a subordinate |
| 2026-10-13 | grok | 1.0.50 → **1.0.52** | patch via `grok update`; claims UNVERIFIED on 1.0.52; restart Grok |
| 2026-10-13 | codex / agy / opencode / uv | unchanged | already latest after `codex update`, `uv self update`, `opencode upgrade` |
| 2026-10-13 | npm (global) | `npm update -g` | 1048 packages touched; not subordinates |
| 2026-10-13 | brew | simdjson 5.0.3 → **5.0.4** | not a subordinate |
| 2026-10-12 | agy | 1.3.2 → **1.3.3** | patch; 3.8 pins unchanged; UNVERIFIED on 1.3.x |
| 2026-10-12 | opencode | 2.0.26 → **2.0.27** | patch; first `opencode upgrade` failed, retry OK |
| 2026-10-12 | grok | 1.0.50 | unchanged |
| 2026-10-12 | uv | 0.12.24 → **0.13.0** | not a subordinate |
| 2026-10-11 | codex | 0.162.0 → **0.162.1** | patch via `codex update`; `dispatch.py --pong` luna + 6.1-sol PASS |
| 2026-10-09 | agy catalog | Gemini Flash → **3.8 only** | pins → `gemini-3.8-flash-{low,medium,high}`; [[finding-agy-flash-38-only-catalog-2026-10-09]] |
| 2026-10-09 | codex | 0.161.0 → **0.162.0** | MINOR; claims UNVERIFIED on 0.162.x; restart Codex |
| 2026-10-09 | grok | 1.0.46 → **1.0.50** | patch; claims UNVERIFIED on 1.0.50; restart Grok |
| 2026-10-09 | agy | 1.3.1 → **1.3.2** | patch; still UNVERIFIED on 1.3.x |
| 2026-10-09 | opencode | 2.0.24 → **2.0.26** | patch; first `opencode upgrade` failed, retry OK |
| 2026-10-09 | node (brew) | 26.10.0 → **26.11.0** | not a subordinate |
| 2026-10-09 | uv | 0.12.23 → **0.12.24** | |
| 2026-10-09 | vercel (npm) | 62.7.0 → **63.1.0** | unrelated to delegation |
| 2026-10-09 | firebase-tools | 15.32.1 → **15.33.0** | unrelated to delegation |
| 2026-10-07 | agy | 1.2.17 → **1.3.0** | MINOR; pins unchanged; all agy metrics UNVERIFIED on 1.3.x; restart CLI if session open |
| 2026-10-07 | opencode | 2.0.22 → **2.0.24** | patch; 2.0.x scores still UNVERIFIED vs 1.x benches |
| 2026-10-07 | codex | 0.160.0 → **0.160.1** | patch; codex claims still UNVERIFIED on 0.160.x |
| 2026-10-07 | grok | 1.0.46 | unchanged |
| 2026-10-07 | claude-code (npm global) | 2.1.290 → **2.1.292** | not a subordinate in routing map |
| 2026-10-07 | vercel (npm global) | 62.4.0 → **62.5.0** | unrelated to delegation |
| 2026-10-07 | uv | 0.12.23 | already latest after prior self-update |
| 2026-10-05 | fleet | `dispatch.py --pong` | all five + TypeSafe one-call probe (see routing map stamp) |

## Stamp notes (moved verbatim from the routing map's line 18, 2026-12-30)

> (2026-12-31: §2 route-to rows unchanged — no re-bench. agy 1.6.5→**1.6.6** — patch within 1.6.x; **UNVERIFIED on 1.6.x**. grok/codex/opencode/claude/cursor-agent/uv unchanged. `codex update` confirm **0.180.0**; managed install OK; **daemon not running** at updater check. `npm update -g`; vercel **69.11.0→69.11.1**; firebase-tools **16.0.1**; mcpvault **0.20.0**. brew update; no formula upgrades. 2026-12-30: §2 route-to rows unchanged — no re-bench. opencode 2.6.7→**2.7.0** — patch within 2.x; **UNVERIFIED on 2.7.x**. grok 1.0.121→**1.0.122** — patch; **UNVERIFIED on 1.0.122** (restart Grok). agy 1.6.4→**1.6.5** — patch within 1.6.x; **UNVERIFIED on 1.6.x**. codex/claude/uv unchanged. cursor-agent **2026.12.23-045d656→2026.12.29-c9d2c23**. `codex update` confirm **0.180.0**; daemon **OK**. `npm update -g`; vercel **69.10.0→69.11.0**; firebase-tools **16.0.1**; mcpvault **0.20.0**. brew update **7.0.24**; no formula upgrades. 2026-12-29: §2 route-to rows unchanged — no re-bench. grok 1.0.116→**1.0.121** — patch; **UNVERIFIED on 1.0.121** (restart Grok). codex/agy/opencode/claude/cursor-agent/uv unchanged. `codex update` confirm **0.180.0**; daemon **OK**. `npm update -g` refresh; vercel **69.10.0**; firebase-tools **16.0.1**; mcpvault **0.20.0**. brew update **7.0.23**; **simdjson 5.5.0→5.6.0**, **fontconfig 2.18.4→2.19.0**, **node 26.15.1_2→26.15.1_3** (`node --version` **v26.15.1**; bundled npm relinked **11.21.3**). 2026-12-28: §2 route-to rows unchanged — no re-bench. Fleet already latest; `codex update` confirm **0.180.0**; daemon package update **OK**. `npm update -g` refresh; vercel **69.10.0**; firebase-tools **16.0.1**; mcpvault **0.20.0**. brew **lz4 1.11.1→1.12.0**; node **26.15.1_2**. 2026-12-27: §2 route-to rows unchanged — no re-bench. Fleet already latest; `codex update` confirm **0.180.0**; daemon package update **OK**. `npm update -g` refresh; vercel **69.10.0**; firebase-tools **16.0.1**; mcpvault **0.20.0**. brew **dav1d 1.5.5→1.6.0**; node **26.15.1_2**. 2026-12-26: §2 route-to rows unchanged — no re-bench. **Claude Code 2.1.357→2.1.358** (`claude update`). Fleet §2/npm/brew unchanged. `codex update` confirm **0.180.0**; background-server update **OK** (`SSL_CERT_FILE` in `~/.zshenv`). `npm update -g` refresh; vercel **69.10.0**; firebase-tools **16.0.1**; mcpvault **0.20.0**. brew update (**7b69e9a0f4**); no formula upgrades. 2026-12-25: §2 route-to rows unchanged — no re-bench. agy 1.6.3→**1.6.4** — patch within 1.6.x; **UNVERIFIED on 1.6.x** (already on disk; `agy update` no-op). Fleet otherwise unchanged (grok/codex/opencode/claude/cursor-agent/uv). `codex update` OK; background-server fetch failed **cert not trusted** — retry `codex app-server daemon update` if needed. `npm update -g` refresh; vercel **69.10.0**; firebase-tools **16.0.1**; mcpvault **0.20.0**. brew **coreutils 9.12_1→9.13**; node **26.15.1_2**. 2026-12-24: §2 route-to rows unchanged — no re-bench. codex 0.179.0→**0.180.0** — **MINOR**; **UNVERIFIED on 0.180.x** (restart Codex). agy 1.6.2→**1.6.3** — patch within 1.6.x; **UNVERIFIED on 1.6.x** (`agy update` no-op; stamp catch-up). **Claude Code 2.1.356→2.1.357**. cursor-agent **2026.12.15-99da7c2→2026.12.23-045d656**. grok/opencode/uv unchanged. `npm update -g`; vercel **69.8.0→69.10.0**; firebase-tools **16.0.1**; mcpvault **0.20.0**. brew **libarchive 3.8.11→3.8.12**; **android-commandlinetools** cask; node **26.15.1_2**. 2026-12-23: §2 route-to rows unchanged — no re-bench. opencode 2.6.6→**2.6.7** — patch within 2.6.x; **UNVERIFIED on 2.6.x**. agy 1.6.1→**1.6.2** — patch within 1.6.x; **UNVERIFIED on 1.6.x** (`agy update` no-op; stamp catch-up). **Claude Code 2.1.354→2.1.356**. grok/codex/cursor-agent/uv unchanged (**2026.12.15-99da7c2**; **0.14.0**). `npm update -g`; vercel **69.7.0→69.8.0**; firebase-tools **16.0.1**; mcpvault **0.19.1→0.20.0**. brew update; no formula upgrades (**node 26.15.1_2**; **llvm 23.1.8**). 2026-12-22: §2 route-to rows unchanged — no re-bench. **Claude Code 2.1.353→2.1.354** (`claude update`). Fleet subordinates already latest (grok/codex/opencode/agy/cursor-agent/uv no-op or confirm). codex CLI **0.179.0** OK; background-server update failed **EPERM** from invalid shell cwd — retry `codex app-server daemon update` if needed. `npm update -g` refresh; vercel **69.6.1→69.7.0**; firebase-tools **16.0.1**; mcpvault **0.19.1**. brew **7.0.22**; **simdjson 5.4.1→5.5.0**, **libnghttp2 1.71.0→1.72.0**, **node 26.15.1_1→26.15.1_2** (`node --version` still **v26.15.1**). 2026-12-21: §2 route-to rows unchanged — no re-bench. opencode 2.6.5→**2.6.6** — patch within 2.6.x; **UNVERIFIED on 2.6.x**. Fleet already latest. `npm update -g` refresh; vercel **69.6.0→69.6.1**; firebase-tools **16.0.1**; mcpvault **0.19.1**. brew **llvm 23.1.7_1→23.1.8**, **simdutf 9.5.1→9.6.0**, **merve 1.2.3→1.2.4**, **pcre2 10.49→10.50**, **tesseract 5.5.5→5.5.6**, **ada-url 4.1.1_1→4.1.1_2**, **node 26.15.1→26.15.1_1** (`node --version` still **v26.15.1**). 2026-12-20: §2 route-to rows unchanged — no re-bench. opencode 2.6.4→**2.6.5** — patch within 2.6.x; **UNVERIFIED on 2.6.x**. Fleet already latest (grok/codex/agy/claude/cursor-agent/uv update no-op or confirm). `npm update -g` refresh; vercel **69.5.1→69.6.0**; firebase-tools **16.0.1**; mcpvault **0.19.1**. brew **cmake 4.5.1→4.5.2**, **glib 2.90.2→2.90.3**, **radare2 6.2.6→6.2.6_1**. 2026-12-19: §2 route-to rows unchanged — no re-bench. grok 1.0.112→**1.0.116** — patch; **UNVERIFIED on 1.0.116** (restart Grok). agy 1.6.0→**1.6.1** — patch within 1.6.x; **UNVERIFIED on 1.6.x** (`agy update` no-op). **Claude Code 2.1.352→2.1.353**. opencode 2.6.3→**2.6.4** — patch within 2.6.x; **UNVERIFIED on 2.6.x**. codex/uv/cursor-agent unchanged (**0.179.0**; **0.14.0**; **2026.12.15-99da7c2**). `npm update -g`; vercel **69.4.0→69.5.1**; firebase-tools **16.0.1**; mcpvault **0.19.1** (earlier eve run failed EEXIST on `/opt/homebrew/bin/npm` before globals refreshed). brew **node 26.15.0→26.15.1**, **jpeg-turbo 3.2.1→3.2.2**. 2026-12-18: §2 route-to rows unchanged — no re-bench. codex 0.178.0→**0.179.0** — **MINOR**; **UNVERIFIED on 0.179.x** (restart Codex). opencode 2.5.1→**2.6.3** — **MINOR** within 2.x; **UNVERIFIED on 2.6.x**. agy 1.5.32→**1.6.0** — **MINOR**; agy route scores **UNVERIFIED on 1.6.x** (`agy update` no-op). **Claude Code 2.1.350→2.1.352**. **uv 0.13.17→0.14.0** — **MINOR**. grok/cursor-agent unchanged (**2026.12.15-99da7c2**). `npm update -g` refresh; vercel **69.4.0**; firebase-tools **16.0.0→16.0.1**; mcpvault **0.19.1**. brew **gh 2.107.0→2.108.0**. 2026-12-17: §2 route-to rows unchanged — no re-bench. agy 1.5.31→**1.5.32** — patch within 1.5.x; **UNVERIFIED on 1.5.x** (stamp catch-up; `agy update` no-op). **Claude Code 2.1.348→2.1.350**. **uv 0.13.15→0.13.17**. grok/codex/opencode/cursor-agent unchanged (**0.178.0**; **2026.12.15-99da7c2**). `npm update -g`; vercel **69.2.0→69.4.0**; firebase-tools **15.40.0→16.0.0**; mcpvault **0.19.1**. brew **ggml 1.2.0→1.3.0**, **llama.cpp 1.1.1→1.2.0**. 2026-12-16: §2 route-to rows unchanged — no re-bench. codex 0.177.4→**0.178.0** — **MINOR**; **UNVERIFIED on 0.178.x**. cursor-agent **2026.12.14-b001b4d→2026.12.15-99da7c2**. **Claude Code 2.1.347→2.1.348**. grok/opencode/agy/uv unchanged (**0.13.15**). `npm update -g` refresh; vercel **69.2.0**; firebase-tools **15.40.0**; mcpvault **0.19.1**. brew **libomp 23.1.7→23.1.8**. 2026-12-15: §2 route-to rows unchanged — no re-bench. agy 1.5.30→**1.5.31** — patch within 1.5.x. cursor-agent **2026.12.10-bbb5732→2026.12.14-b001b4d**. **Claude Code 2.1.346→2.1.347**. grok/codex/opencode/uv unchanged (**0.13.15**). `npm update -g`; vercel **69.1.0→69.2.0**; firebase-tools **15.39.0→15.40.0**; mcpvault **0.19.0→0.19.1**. brew update; no formula upgrades. 2026-12-14: §2 route-to rows unchanged — no re-bench. grok 1.0.106→**1.0.112** — patch; **UNVERIFIED on 1.0.112** (Grok Build CLI). codex 0.177.3→**0.177.4** — patch within 0.177.x; **UNVERIFIED on 0.177.x**. agy 1.5.29→**1.5.30** — patch within 1.5.x. **uv 0.13.14→0.13.15**. Claude/cursor-agent unchanged (**2.1.346**; **2026.12.10-bbb5732**). `npm update -g`; vercel **69.1.0**; firebase-tools **15.39.0**; mcpvault **0.18.9→0.19.0**. brew **7.0.21**; **ffmpeg 9.1_1**, **sdl2-compat 2.32.76**, **x265 4.4**. 2026-12-12: §2 route-to rows unchanged — no re-bench. codex 0.176.0→**0.177.3** — **MINOR** (0.177.x); **UNVERIFIED on 0.177.x**. agy 1.5.28→**1.5.29** — patch within 1.5.x. **Claude Code 2.1.345→2.1.346**. grok/opencode/uv/cursor-agent unchanged (**2026.12.10-bbb5732**; **0.13.14**). `npm update -g`; vercel **68.9.0→69.1.0**; firebase-tools **15.39.0**. brew **gh 2.106.1→2.107.0**. 2026-12-11: §2 route-to rows unchanged — no re-bench. codex 0.175.0→**0.176.0** — **MINOR**; **UNVERIFIED on 0.176.x**. agy 1.5.27→**1.5.28** — patch within 1.5.x. **uv 0.13.13→0.13.14**. cursor-agent **2026.12.04-3564be9→2026.12.10-bbb5732**. **Claude Code 2.1.341→2.1.345**. grok/opencode unchanged. `npm update -g`; vercel **68.9.0**; firebase-tools **15.38.1→15.39.0**. brew update; no formula upgrades. 2026-12-10: §2 route-to rows unchanged — no re-bench. codex 0.174.0→**0.175.0** — **MINOR**; **UNVERIFIED on 0.175.x**. opencode 2.4.6→**2.5.1** — **MINOR** within 2.x; **UNVERIFIED on 2.5.x**. agy 1.5.26→**1.5.27** — patch within 1.5.x. **Claude Code 2.1.340→2.1.341**. grok/uv/cursor-agent unchanged (**2026.12.04-3564be9**; **0.13.13**). `npm update -g` refresh; vercel **68.9.0**; firebase-tools **15.38.1**. brew **node 26.14.0→26.15.0** (`npm` **12.2.3**), **python@3.14 3.14.11**, **lame 4.1**, **merve 1.2.3**. 2026-12-09: §2 route-to rows unchanged — no re-bench. opencode 2.4.5→**2.4.6** — patch; **UNVERIFIED on 2.4.6**. agy 1.5.25→**1.5.26** — patch within 1.5.x. **Claude Code 2.1.337→2.1.340** (`claude update`). grok/codex/uv/cursor-agent unchanged (**2026.12.04-3564be9**; **0.13.13**). `npm update -g`; vercel **68.7.0→68.9.0**; firebase-tools **15.38.1**. brew **7.0.20**; **sqlite 3.54.1→3.55.0**. 2026-12-08: §2 route-to rows unchanged — no re-bench. grok 1.0.104→**1.0.106** — patch; **UNVERIFIED on 1.0.106** (Grok Build CLI at `~/.grok/bin/grok`). codex/opencode/agy/uv/claude/cursor-agent unchanged (**2.1.337**; **2026.12.04-3564be9**; **0.13.13**). `npm update -g`; vercel **68.6.0→68.7.0**; firebase-tools **15.38.1**. brew update; no formula upgrades. 2026-12-07: §2 route-to rows unchanged — no re-bench. Fleet already latest (`grok update`, `codex update`, `opencode upgrade`, `agy update`, `claude update`, `cursor-agent update`, `uv self update` no-op or confirm). `npm update -g` refresh; vercel **68.6.0**; firebase-tools **15.38.1**. brew **llvm 23.1.7_1**, **simdjson 5.4.1**, **z3 5.5.0**. 2026-12-06: §2 route-to rows unchanged — no re-bench. grok 1.0.100→**1.0.104** — patch; **UNVERIFIED on 1.0.104** (Grok Build CLI at `~/.grok/bin/grok`). opencode 2.4.4→**2.4.5** — patch; **UNVERIFIED on 2.4.5**. agy 1.5.24→**1.5.25** — patch within 1.5.x. codex/uv/claude/cursor-agent unchanged (**2.1.337**; **2026.12.04-3564be9**; **0.13.13**). `npm update -g` refresh; vercel **68.6.0**; firebase-tools **15.38.1**. brew **node 26.14.0_2**, **simdjson 5.4.0**, **llama.cpp 1.1.1**, **pango 1.59.0**. 2026-12-05: §2 route-to rows unchanged — no re-bench. codex 0.173.0→**0.174.0** — **MINOR**; **UNVERIFIED on 0.174.x**. agy 1.5.23→**1.5.24** — patch within 1.5.x. **uv 0.13.12→0.13.13**. **Claude Code 2.1.336→2.1.337**. cursor-agent **2026.12.02-8b70b6c→2026.12.04-3564be9**. grok/opencode unchanged. `npm update -g`; vercel **68.2.0→68.6.0**; firebase-tools **15.37.0→15.38.1**. brew **gh 2.106.1**, **ggml 1.2.0**, **libffi 3.8.3**, **mpg123 1.34.1**, **xz 5.8.5**, **z3 5.4.2**. 2026-12-04: §2 route-to rows unchanged — no re-bench. agy 1.5.22→**1.5.23** — patch within 1.5.x. **Claude Code 2.1.335→2.1.336**. grok/codex/opencode/uv/cursor-agent unchanged (**2026.12.02-8b70b6c**). `npm update -g` **failed** (`File exists: /opt/homebrew/bin/npx` — globals still vercel **68.2.0**, firebase **15.37.0**). brew **7.0.19**; **node 26.14.0_1**, **llhttp 9.5.0**, **ca-certificates 2026-12-03**. 2026-12-03: §2 route-to rows unchanged — no re-bench. codex 0.172.0→**0.173.0** — **MINOR**; **UNVERIFIED on 0.173.x**. grok 1.0.97→**1.0.100** — patch; **UNVERIFIED on 1.0.100**. opencode 2.4.3→**2.4.4** — patch; **UNVERIFIED on 2.4.4**. agy 1.5.21→**1.5.22** — patch within 1.5.x. **Claude Code 2.1.334→2.1.335**. cursor-agent **2026.12.01-2cce722→2026.12.02-8b70b6c**. uv unchanged **0.13.12**. `npm update -g` refresh; vercel **68.2.0**; firebase-tools **15.37.0**. brew **7.0.19**; **llvm 23.1.7**, **libomp 23.1.7**, **openssl@4 4.1.1**, **sdl3 3.4.22**, **android-platform-tools 37.0.3**. 2026-12-02: §2 route-to rows unchanged — no re-bench. grok 1.0.96→**1.0.97** — patch; **UNVERIFIED on 1.0.97**. agy 1.5.20→**1.5.21** — patch within 1.5.x. **uv 0.13.10→0.13.12**. **Claude Code 2.1.333→2.1.334**. cursor-agent **2026.11.30-6facbbb→2026.12.01-2cce722**. codex/opencode unchanged. `npm update -g`; vercel **68.0.0→68.2.0**; firebase-tools **15.37.0**. brew **node 26.14.0** (npm/npx relink). 2026-12-01: §2 route-to rows unchanged — no re-bench. grok 1.0.92→**1.0.96** — patch; **UNVERIFIED on 1.0.96**. **Claude Code 2.1.332→2.1.333**. cursor-agent **2026.11.22-e9042b2→2026.11.30-6facbbb**. codex/opencode/agy/uv unchanged. `npm update -g` refresh; vercel **68.0.0**; firebase-tools **15.37.0**. brew **7.0.18**; **simdutf 9.5.1**. 2026-11-30: §2 route-to rows unchanged — no re-bench. opencode 2.4.2→**2.4.3** — patch within 2.4.x. codex/grok/agy/uv/claude/cursor-agent unchanged. `npm update -g` refresh; vercel **68.0.0**; firebase-tools **15.37.0**. brew update; no formula upgrades. 2026-11-29: §2 route-to rows unchanged — no re-bench. agy 1.5.18→**1.5.20** — patch within 1.5.x (already on disk; `agy update` no-op). codex/grok/opencode/uv/claude/cursor-agent unchanged. `npm update -g` refresh; vercel **68.0.0**; firebase-tools **15.37.0**. brew update; no formula upgrades. 2026-11-28: §2 route-to rows unchanged — no re-bench. Subordinates already latest (`codex update`, `grok update`, `opencode upgrade`, `agy update`, `claude update`, `cursor-agent update`, `uv self update` no-op or confirm). `npm update -g`; vercel **67.0.0→68.0.0**; firebase-tools **15.37.0**. brew update **7.0.17**; no formula upgrades. 2026-11-27: §2 route-to rows unchanged — no re-bench. agy 1.5.17→**1.5.18** — patch within 1.5.x (already on disk; `agy update` no-op). codex/grok/opencode/uv/claude/cursor-agent unchanged. `npm update -g` refresh; vercel **67.0.0**; firebase-tools **15.37.0**. brew **libffi 3.8.2**, **gh 2.106.0**, **ggml 1.1.1**, **llama.cpp 1.1.0**, **tesseract 5.5.5**. 2026-11-26: §2 route-to rows unchanged — no re-bench. opencode 2.4.1→**2.4.2** — patch within 2.4.x. agy 1.5.16→**1.5.17** — patch within 1.5.x. **Claude Code 2.1.331→2.1.332**. codex/grok/uv/cursor-agent unchanged. `npm update -g`; vercel **66.6.0→67.0.0**; firebase-tools **15.37.0**. brew **glib 2.90.2**, **zstd 1.6.0**, **ggml 1.1.0**. 2026-11-25: §2 route-to rows unchanged — no re-bench. codex 0.171.0→**0.172.0** — **MINOR**; **UNVERIFIED on 0.172.x**. opencode 2.3.2→**2.4.1** — **MINOR** within 2.x; **UNVERIFIED on 2.4.x**. agy 1.5.14→**1.5.16** — patch within 1.5.x. **uv 0.13.9→0.13.10**. **Claude Code 2.1.330→2.1.331**. grok/cursor-agent unchanged. `npm update -g` **failed** (`File exists: /opt/homebrew/bin/npm` — globals still vercel **66.6.0**, firebase **15.37.0**). brew **7.0.16**; node bottle **26.13.1_4** (`node --version` still **v26.13.1**); ffmpeg **9.1**, simdjson **5.3.0**, simdutf **9.5.0**, whisper.cpp **1.9.6**, merve, ada-url. 2026-11-23: §2 route-to rows unchanged — no re-bench. Subordinates already latest (`codex update`, `grok update`, `opencode upgrade`, `agy update`, `claude update`, `cursor-agent update`, `uv self update` no-op or confirm). `npm update -g` refresh; vercel **66.6.0**; firebase-tools **15.37.0**. brew update; **no formula upgrades** this pass. 2026-11-22: §2 route-to rows unchanged — no re-bench. Subordinates already latest except agy 1.5.13→**1.5.14** — patch within 1.5.x. cursor-agent **2026.11.19-f005e9d→2026.11.22-e9042b2** (stamp catch-up). Claude/uv/node unchanged. `npm update -g` refresh; vercel **66.6.0**; firebase-tools **15.37.0**. brew **harfbuzz 15.2.0**. 2026-11-21: §2 route-to rows unchanged — no re-bench. codex 0.170.0→**0.171.0** — **MINOR**; **UNVERIFIED on 0.171.x**. grok 1.0.89→**1.0.92** — patch; **UNVERIFIED on 1.0.92** (already on disk before `grok update`). opencode/agy/uv/cursor-agent unchanged. **Claude Code 2.1.329→2.1.330**. `npm update -g`; vercel **66.4.0→66.6.0**; firebase-tools **15.37.0**. brew **nbytes 0.1.5**, **ada-url 4.1.1**. 2026-11-20: §2 route-to rows unchanged — no re-bench. Subordinates already latest except agy 1.5.12→**1.5.13** — patch within 1.5.x. **Claude Code 2.1.327→2.1.329** (`claude update`). cursor-agent **2026.11.17-f532c45→2026.11.19-f005e9d** (already on disk). `npm update -g`; vercel **66.2.0→66.4.0**; firebase-tools **15.37.0**; npm **12.2.3**. brew update **7.0.15**; upgraded fontconfig, openjdk@17/@25, openjdk, **llvm 23.1.6**, gh **2.105.0**, cmake **4.5.1**, ada-url. 2026-11-19: §2 route-to rows unchanged — no re-bench. codex 0.169.1→**0.170.0** — **MINOR**; **UNVERIFIED on 0.170.x**. grok 1.0.88→**1.0.89** — patch; **UNVERIFIED on 1.0.89**. opencode 2.3.0→**2.3.2** — patch within 2.3.x. agy 1.5.10→**1.5.12** stamp catch-up (already on disk). cursor-agent **2026.11.13→2026.11.17-f532c45**. Claude/uv/node unchanged. `npm update -g`; vercel **66.2.0**; firebase-tools **15.37.0**. brew upgrade **interrupted** (llvm fetch; fontconfig/gh/openjdk pending). 2026-11-18: §2 route-to rows unchanged — no re-bench. codex 0.169.0→**0.169.1** — patch within 0.169.x. grok 1.0.77→**1.0.88** — patch; **UNVERIFIED on 1.0.88**. agy 1.5.9→**1.5.10** — patch within 1.5.x. **uv 0.13.8→0.13.9**. Claude Code **2.1.326→2.1.327**. `npm update -g`; vercel **65.17.0**; firebase-tools **15.36.0**. brew libomp **23.1.6**, pkgconf, dav1d. 2026-11-17: §2 route-to rows unchanged — no re-bench. Subordinates already latest. **Claude Code 2.1.325→2.1.326**. `npm update -g` refresh; vercel **65.16.0**; firebase-tools **15.36.0**. brew update (**7.0.14**); no formula upgrades this pass. 2026-11-16: §2 route-to rows unchanged — no re-bench. Subordinates already latest. `npm update -g` refresh; vercel **65.16.0**; firebase-tools **15.36.0**. brew node **26.13.1_2**, simdjson **5.2.0**, simdutf **9.4.0**, merve, ada-url (`node --version` still **v26.13.1**; npm **12.2.2**). 2026-11-15: §2 route-to rows unchanged — no re-bench. agy 1.5.8→**1.5.9** — patch within 1.5.x (`agy update` no-op; stamp catch-up). codex/grok/opencode/uv/claude/cursor-agent already latest. `npm update -g`; vercel **65.16.0**; firebase-tools **15.36.0**. brew **libffi 3.8.1**. 2026-11-14: §2 route-to rows unchanged — no re-bench. codex 0.167.2→**0.169.0** — **MINOR**; **UNVERIFIED on 0.169.x**. opencode 2.2.7→**2.3.0** — **MINOR** within 2.x; **UNVERIFIED on 2.3.x**. agy 1.5.7→**1.5.8** — patch within 1.5.x. Claude Code **2.1.323→2.1.325**. cursor-agent **2026.11.11→2026.11.13-eacade1**. grok/uv/node unchanged. `npm update -g`; vercel **65.15.0**; firebase-tools **15.36.0**. brew llvm **23.1.5_1**, gh **2.104.0**, cmake **4.5.0**, ggml **1.0.0**, llama.cpp **1.0.0**, llhttp, whisper.cpp. 2026-11-13: §2 route-to rows unchanged — no re-bench. Subordinates already latest. **uv 0.13.7→0.13.8** (`uv self update`). Claude Code **2.1.322→2.1.323**. brew node **26.13.0→26.13.1** (bundled npm reset → reinstalled **12.2.2**); z3 **5.4.1**; little-cms2 **2.20**; llvm skipped. `npm update -g`; vercel **65.15.0**; firebase-tools **15.36.0**. 2026-11-12: §2 route-to rows unchanged — no re-bench. codex 0.167.1→**0.167.2** — patch within 0.167.x. agy 1.5.5→**1.5.7** — patch within 1.5.x. Claude Code **2.1.321→2.1.322**. cursor-agent **2026.11.11-b912975**. `npm update -g`; vercel **65.14.0**; firebase-tools **15.36.0**. brew upgrade **interrupted** (llvm fetch). 2026-11-11: §2 route-to rows unchanged — no re-bench. codex 0.167.0→0.167.1 and agy 1.5.4→1.5.5 patch-only (UNVERIFIED on new versions); cursor-agent 2026.11.10; brew android-platform-tools; npm globals refreshed; grok/opencode/uv unchanged; ollama-app still uninstalled by choice. Prior: (2026-11-10: opencode 2.2.6→2.2.7 and agy 1.5.3→1.5.4 stamp catch-up (patch-only; UNVERIFIED on new versions); brew lz4; npm globals refreshed (node 26.13.0, npm 12.2.2); ollama-app cask upgrade failed — /Applications/Ollama.app missing. §2 route-to rows unchanged — no re-bench. Subordinates already latest; **Claude Code 2.1.319→2.1.321** (`claude update`) — not a routing-map subordinate. `npm update -g`; vercel **65.12.1→65.14.0**; firebase-tools **15.35.0**. brew update (7.0.13); no formula upgrades. 2026-11-09: §2 route-to rows unchanged — no re-bench. Subordinates already latest (`codex update`, `grok update`, `opencode upgrade`, `agy update`, `claude update`, `cursor-agent update`, `uv self update` no-op or confirm). `npm update -g` refresh; vercel **65.12.1**, firebase-tools **15.35.0**. brew: no formula upgrades this pass. 2026-11-08: §2 route-to rows unchanged — no re-bench. codex 0.166.0→**0.167.0** — **MINOR**; **UNVERIFIED on 0.167.x**. opencode 2.2.5→**2.2.6** — patch within 2.2.x. agy **1.5.1→1.5.3** stamp catch-up (already on disk). Claude Code 2.1.318→**2.1.319**. grok/uv/cursor-agent unchanged. `npm update -g`; vercel **65.12.1**; brew fmt, radare2. 2026-11-06: §2 route-to rows unchanged — no re-bench. grok 1.0.70→**1.0.77** — patch; **UNVERIFIED on 1.0.77**. agy **1.5.0→1.5.1** — patch within 1.5.x. cursor-agent **2026.10.22-27dcf5f→2026.11.05-86047df** (`cursor-agent update` no-op; already on disk). codex/opencode/uv/claude unchanged. `npm update -g` → npm **12.2.2**; vercel **65.11.0**; brew ca-certificates, llama.cpp **0.9.0**, harfbuzz, android-platform-tools. 2026-11-05: §2 route-to rows unchanged — no re-bench. agy **1.4.12→1.5.0** — **MINOR**; agy route scores **UNVERIFIED on 1.5.x** (still UNVERIFIED on 1.4.x). codex/grok/opencode/uv/claude/cursor-agent unchanged (`agy update` no-op; already on 1.5.0). `npm update -g`; vercel **65.11.0**, firebase-tools **15.35.0**; brew lz4, llvm, libomp, ggml. 2026-11-04: §2 route-to rows unchanged — no re-bench. uv 0.13.6→**0.13.7** (`uv self update`) — patch. Claude Code 2.1.316→**2.1.318**. codex/grok/opencode/agy/cursor-agent unchanged. `npm update -g`; vercel **65.11.0**; brew sdl3 **3.4.20**. 2026-11-03: §2 route-to rows unchanged — no re-bench. Subordinates already latest. `npm update -g`; vercel **65.9.0**; brew svt-av1 **4.3.0**, libnghttp2 **1.71.0**. 2026-11-02: §2 route-to rows unchanged — no re-bench. Subordinates already latest (`codex update`, `grok update`, `opencode upgrade`, `agy update`, `claude update`, `cursor-agent update` no-op). `npm update -g`; vercel **65.9.0**; brew simdjson **5.1.0→5.1.1**. 2026-11-01: §2 route-to rows unchanged — no re-bench. opencode 2.2.3→**2.2.5** — patch within 2.2.x. agy **1.4.11→1.4.12** stamp catch-up (already on disk). Claude Code 2.1.314→**2.1.316**. codex/grok/uv/cursor-agent unchanged. brew node **26.13.0_2**, simdjson **5.1.0**, libarchive **3.8.11**; `npm update -g`; vercel **65.9.0**. 2026-10-30 (eve): §2 route-to rows unchanged — no re-bench. opencode 2.2.2→**2.2.3** — patch within 2.2.x. agy 1.4.10→**1.4.11** — patch. codex/grok/uv/claude/cursor-agent/node unchanged; `npm update -g`; vercel **65.8.0**. 2026-10-30: §2 route-to rows unchanged — no re-bench. codex 0.165.0→**0.166.0** — **MINOR**; **UNVERIFIED on 0.166.x**. opencode 2.2.0→**2.2.2** — patch within 2.2.x; still **UNVERIFIED on 2.2.x**. agy **1.4.9→1.4.10** stamp catch-up (already on disk). Claude Code 2.1.312→**2.1.314**. grok/uv/cursor-agent unchanged. brew node **26.13.0** reset npm → reinstalled **12.2.1**; `npm update -g`; vercel **65.8.0**, firebase-tools **15.34.2**; brew fribidi, ggml, jpeg-turbo, llama.cpp, simdjson, tesseract, z3. 2026-10-28: §2 route-to rows unchanged — no re-bench. codex 0.164.0→**0.165.0** — **MINOR**; **UNVERIFIED on 0.165.x**. opencode 2.1.4→**2.2.0** — **MINOR** within 2.x; opencode/NIM **UNVERIFIED on 2.2.x** (still on 2.0.x/2.1.x). agy 1.4.7→**1.4.9** (via 1.4.8) — patch. Claude Code 2.1.311→**2.1.312**. grok/uv/node/cursor-agent unchanged. `npm update -g`; vercel **65.5.0**; brew cmake, openjdk@17/@21/@25, simdjson, simdutf, ollama-app. 2026-10-27: §2 route-to rows unchanged — no re-bench. uv 0.13.5→**0.13.6** (`uv self update`). Claude Code 2.1.310→**2.1.311**. codex/grok/opencode/agy/cursor-agent/node unchanged. `npm update -g`; vercel **65.3.1**; brew gh 2.103.3, python@3.14 3.14.10. 2026-10-26: §2 route-to rows unchanged — no re-bench. Subordinates already latest (`codex update`, `grok update`, `opencode upgrade`, `agy update`, `claude update`, `cursor-agent update` no-op). `npm update -g`; brew node 26.12.1→26.12.1_1 reset bundled npm to 11.20.0 → reinstalled **12.2.1**; brew harfbuzz, icu4c@78, openssl@4 4.1.0, simdutf, tesseract, z3. 2026-10-25: §2 route-to rows unchanged — no re-bench. grok 1.0.67→**1.0.70** via `grok update` — patch; **UNVERIFIED on 1.0.70**. agy **1.4.6→1.4.7** stamp catch-up (already on disk; `agy update` no-op). Claude Code 2.1.309→**2.1.310**. codex/opencode/uv/node/cursor-agent unchanged. `npm update -g`; brew gh 2.103.2, openjdk 27.0.1.0.3, ollama-app 0.40.11. 2026-10-23: §2 route-to rows unchanged — no re-bench. codex 0.163.0→**0.164.0** — **MINOR**; claims stay **UNVERIFIED on 0.164.x**. opencode 2.1.2→**2.1.4** (via 2.1.3) — patch; 2.1.x **UNVERIFIED**. agy 1.4.5→**1.4.6** — patch. Claude Code 2.1.308→**2.1.309**. grok/uv/node unchanged (26.12.1 security release). cursor-agent **2026.10.22-27dcf5f**. npm: mcpvault 0.17.1, vercel 65.2.0; brew harfbuzz 15, openjdk 27.0.1, ollama-app 0.40.9. Earlier same-day note (pre this pass): opencode had reached 2.1.3 / cursor-agent 2026.10.22 with brew ghidra/openjdk@17/@21. Prior: (2026-10-22: §2 route-to rows unchanged — no re-bench. **Security-priority:** Claude Code native **2.1.302→2.1.308** (`claude update`) — past CVE-2026-54316 (≥2.1.163), TOCTOU (≥2.1.129), plugin hash-pin (≥2.1.179). opencode already **2.1.2** (past 1.x RCE advisories; `opencode upgrade` no-op). No `tensorlake@0.5.144` / LiteLLM 1.107.0 / Gemini CLI on this machine. Fleet: grok 1.0.62→**1.0.67**, agy 1.4.3→**1.4.5** (via 1.4.4), uv 0.13.4→**0.13.5**; codex/opencode unchanged; npm globals + brew gh/node/llvm/brotli/ollama-app/python@3.14; node bump reset npm → reinstalled **12.2.1**. 2026-10-21: §2 route-to rows unchanged — no re-bench. opencode 2.0.32→**2.1.2** via `opencode upgrade` — **MINOR** within 2.x; opencode/NIM scores **UNVERIFIED on 2.1.x** (still UNVERIFIED on 2.0.x). agy **1.4.2→1.4.3** stamp catch-up (patch-only). uv 0.13.1→0.13.4; codex/grok unchanged; `npm update -g` refresh; brew openjdk@17/21, gh, ollama-app, ca-certificates, etc. 2026-10-19: §2 route-to rows unchanged — no re-bench. Upgrade pass: codex/grok/opencode/uv already latest; agy **1.4.0→1.4.2** stamp catch-up (patch-only, **UNVERIFIED on 1.4.x**). `npm update -g` refresh; brew sqlite/z3/coreutils/simdutf/libunistring/pkgconf/libx11/libxrender/ollama-app. 2026-10-17: §2 route-to rows unchanged — no re-bench. grok 1.0.60→1.0.62 via `grok update` — patch-only; **UNVERIFIED on 1.0.62**. opencode 2.0.30→2.0.32 via `opencode upgrade` — patch-only. agy **1.3.6→1.4.0** — **MINOR**; agy route scores **UNVERIFIED on 1.4.x**. codex/uv unchanged; `npm update -g` refresh; brew z3/llvm/llama.cpp/hdrhistogram_c; cursor-agent **2026.10.16-e3cb207**. 2026-10-16: §2 route-to rows unchanged — no re-bench. codex 0.162.1→0.163.0 — **MINOR** bump; codex rc/ceiling claims stay **UNVERIFIED on 0.163.x**. grok 1.0.52→1.0.60 — patch-only; grok rc/edge/schema claims stay **UNVERIFIED on 1.0.60**. agy 1.3.5→1.3.6, opencode 2.0.29→2.0.30 — patch-only; 2.0.x scores stay **UNVERIFIED**. cursor-agent/uv unchanged; brew node 26.12.0, ggml 0.27.0, ollama-app; npm global vercel 64.3.1 (node upgrade reset bundled npm to 11.20.0 → reinstalled 12.2.0). 2026-10-15 late: upgrade pass — subordinates already at stamp versions; `npm update -g` refresh; brew **simdjson** 5.0.4→5.0.5. 2026-10-15: §2 route-to rows unchanged — no re-bench. opencode 2.0.28→2.0.29 via `opencode upgrade` — patch-only; 2.0.x scores stay **UNVERIFIED**. agy 1.3.3→1.3.5 (stamp catch-up; patch-only). codex/grok/cursor-agent unchanged; uv 0.13.0→0.13.1; npm 11.20.0→12.2.0; node/simdutf et al. via brew (simdutf bump broke node until `brew upgrade node`). 2026-10-14: §2 route-to rows unchanged — no re-bench. opencode 2.0.27→2.0.28 via `opencode upgrade` — patch-only; 2.0.x scores still **UNVERIFIED**. codex/grok/agy/uv unchanged; `npm update -g` refreshed globals; brew openssl@3 3.6.5→3.5.9 (bottle pin). cursor-agent self-update ran. 2026-10-13: §2 route-to rows unchanged — no re-bench. grok 1.0.50→1.0.52 via `grok update` — patch-only; grok rc/edge/schema claims stay **UNVERIFIED on 1.0.52** (was UNVERIFIED on 1.0.50). codex/agy/opencode/uv unchanged (`codex update`, `uv self update`, `opencode upgrade` already latest; first opencode check hit 503). npm global `npm update -g` refreshed packages; brew upgraded simdjson only. 2026-10-12: §2 route-to rows unchanged — no re-bench. codex 0.162.0→0.162.1, agy 1.3.2→1.3.3, opencode 2.0.26→2.0.27 — all patch-only (opencode first upgrade failed, retry OK); grok unchanged. **Edit stamp in `~/.cursor/rulebook/memory/` first** (post-migration canonical); mirror this file under `~/.claude/memory/` for `sync-to-obsidian.sh`. `dispatch.py` stays at `~/.claude/lib/` — if missing, re-clone `firaen22/claude-rulebook`. Housekeeping checklist: `reference_cli_version_log.md`. 2026-10-09: codex 0.161.0→0.162.0 — **MINOR** bump; codex rc/ceiling claims stay **UNVERIFIED on 0.162.x** (was UNVERIFIED on 0.160.x/0.161.x). grok 1.0.46→1.0.50 — patch-only; grok rc/edge/schema claims stay **UNVERIFIED on 1.0.50** (was UNVERIFIED on 1.0.41+). agy 1.3.1→1.3.2 — patch-only. opencode 2.0.24→2.0.26 — patch-only (first upgrade attempt failed, retry OK). **2026-10-09 late — agy Gemini Flash catalog:** owner intel + routing update — **only 3.8 Flash remains**; §2 agy model IDs moved to `gemini-3.8-flash-{low,medium,high}`; all 3.6/3.7 numbers below are **historical on retired IDs** until re-bench → [[finding-agy-flash-38-only-catalog-2026-10-09]]. 2026-10-07: agy 1.2.17→1.3.0 — MINOR; opencode 2.0.22→2.0.24 patch; codex 0.160.0→0.160.1 patch; grok unchanged. 2026-10-05 late: all five + TypeSafe `jev-1.13.0` passed `dispatch.py --pong` / one-call probe. Claims stay flagged against the minor versions below.)
