# claude-rulebook

A personal rulebook for coding agents (Claude Code and Cursor): always-loaded orders,
harness rubrics, playbooks for subordinate CLIs, skills, and tested hooks.
It lives in two clones of this one repo: **edit in `~/.cursor/rulebook/` first**;
`~/.claude/` is the path-rewritten mirror Claude Code loads. See **Dual home**.

This is a working corpus, not a distribution. It is published so the rules can be
read, argued with, and borrowed from; it is not packaged for drop-in use, and some
of it is specific to this machine and this operator. See **Using any of this**.

## Start here

[`CLAUDE.md`](CLAUDE.md) is the entry point and the only file loaded every session.
It is capped at 100 lines and holds current-state orders only — no history, no
evidence. Everything else is reached from its routing table, on demand.

The core rules it carries, in one line each:

| | |
|---|---|
| **R0** | Reproduce before trusting — including your own "it works". |
| **R1** | Verification is not self-verification; acceptance goes to fresh context. |
| **R2** | Think, then simplify. State assumptions; ask when genuinely ambiguous. |
| **R3** | Surgical changes — touch only what the task requires. |
| **R4** | Delegate reading, keep deciding. |
| **R5** | Fail loud, checkpoint often. |
| **R6** | Code answers what code can answer; models are for judgment. |
| **R7** | Surface conflicts and stale premises. |
| **R8** | On conflict, the harness wins over a skill. |

## Layout

| Path | What it is |
|---|---|
| [`CLAUDE.md`](CLAUDE.md) | Always-loaded orders + routing table. 100-line hard ceiling. |
| [`harness/`](harness/) | **Mirrored doctrine** from `~/.cursor/rulebook/harness/` — edit the Cursor tree first, then mirror here. Numbered by situation: `10-orchestration` … `50-letter-to-future-sessions`. `00-DIAGNOSIS` is frozen history. |
| [`skills/`](skills/) | Versioned copies of the skills. The copies sessions load live in `~/.cursor/skills/` (edit there) and `~/.claude/skills/` (mirror), and can be ahead of these. Harness wins on conflict (R8). |
| [`memory/`](memory/) | Global reference and workflow files: subordinate playbooks (codex, agy, grok, opencode, cursor, fable, colab-inkling, spawned sessions), the routing map, tool gotchas, and dated `finding-*` records. |
| [`memory/reference_cursor_composer_execution.md`](memory/reference_cursor_composer_execution.md) | Canonical **Cursor User Rule** text for Composer execution (repro, oracle, two-attempt loop cap). Not loaded by Claude Code — paste into Cursor Settings → Rules. |
| [`hooks/`](hooks/README.md) | The executable side — commit gates, a credential-destruction gate, compaction observability, and the mutation-validated verification harnesses under [`hooks/harness/`](hooks/harness/README.md) (contract suites, passive VOID reconciliation, an experiment pre-registration floor gate). Has its own README; read it before registering anything. |
| [`lib/`](lib/) | Shared helpers: `dispatch.py` (one wrapper for every subordinate CLI: a named status, a secret scan before send, isolated HOME; `--selftest`), `grok_preflight.py`, `keypool.py` (API-key pool loader), `debt-scan.mjs` (read-only tech-debt scan). |
| [`scripts/`](scripts/), `compact-context-monitor.sh` | Colab helpers for the inkling subordinate; a Stop hook that prompts compaction at ~50% context. |
| [`settings.example.json`](settings.example.json) | Hook registration template. The real `settings.json` is machine-specific and deliberately untracked. |

`.gitignore` is a **whitelist** — `*` then explicit negations. Sessions, caches,
tokens, runtime logs and `*.bak*` snapshots stay out by construction rather than by
remembering to exclude them.

## The evidence layer

Two files carry history rather than orders, and are exempt from the line ceilings
the rules files obey:

- [`harness/LESSONS.md`](harness/LESSONS.md) — write-backs after mistakes. Append-only
  between compressions; compressed at 150 lines / 20 entries.
- [`harness/LESSONS-archive.md`](harness/LESSONS-archive.md) — every compressed entry,
  verbatim, under a dated banner.

They exist because a rule with no incident behind it is hard to weigh later. Two
conventions are load-bearing:

**"Applied" is a claim that gets checked.** Marking a lesson applied requires
grepping the destination file and pasting the operative sentence — not a "compiled
into §N" reference, which decays silently as files are reorganised. Two audits found
earlier passes had overclaimed exactly this way; the corrections are in the archive's
banners, and the compression ledger in `LESSONS.md` records what each pass verified
and what it got wrong.

**Corrections stay visible.** Retracted findings are marked retracted in place rather
than deleted, so a later reader can see which way the evidence moved. Several entries
supersede an earlier entry by name.

## What is deliberately not here

- The real `settings.json` — absolute paths, permissions, MCP servers.
- Session transcripts, caches, credentials, runtime logs.
- Per-project memory (`projects/*/memory/`) — private working notes.
- Model lineups and API specifics beyond what a playbook needs, because they rot fast.

## Dual home (Cursor vs Claude Code)

| Role | Path |
|------|------|
| **Edit doctrine** | `~/.cursor/rulebook/` |
| **Mirror clone** | `~/.claude/` — path-rewritten mirror for Claude Code + `sync-to-obsidian.sh` |
| **After edits** | Copy changed harness/memory/lib files to the mirror before Claude Code work; Obsidian sync reads `~/.cursor/rulebook/` for doctrine |

## Opus Pack promotion (distilled skills only)

Ship shared skills via a PR from the fork [`firaen22/opus-pack`](https://github.com/firaen22/opus-pack) to [`S-E-C-C/skills`](https://github.com/S-E-C-C/skills) (`ops-pack/skills/`, with a version bump), not by publishing this whole corpus. Dev copies: `~/.cursor/skills/` → mirror `~/.claude/skills/`.

## Using any of this

Read before borrowing. Specifically:

- **Paths are absolute and personal.** Hooks and rules reference `~/.claude/...` and
  this operator's repos; nothing auto-detects your layout.
- **Hooks execute in your shell on every matching tool call.** Read each one and run
  its test script before registering it — `hooks/README.md` says how, and the
  install-gate discipline in `skills/operational-rigor` is there for a reason.
- **Some skills are domain-specific** to work unrelated to Claude Code technique
  (`aia-eclaims`, `bazi-ziwei-lesson-notes`, `logic-matching`,
  `native-engine-parity-decoding`). The core general ones are `operational-rigor`,
  `delegation-and-review`, `cross-model-review`, `ground-truth-gates`,
  `skill-authoring`, `skill-vetting`.
- **Numbers go stale.** Where a file cites a measurement, it names the date and the N.
  Re-measure before relying on one; model names and tool behaviour especially.

The parts most likely to transfer are the general skills and the harness rubrics —
they are about how to verify work and delegate it, which is not machine-specific.

## Provenance

Grown incrementally from real sessions since 2026-07, mostly after something went
wrong. The harness was a separate repo until 2026-09-05, when it was subtree-merged
here with history preserved; the compaction-hook harness under `hooks/harness/` was
merged the same way. Both keep their own dated review trails.
