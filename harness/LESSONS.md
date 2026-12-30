# LESSONS — write-backs after mistakes (format: 40-maintenance.md §3)

Append-only between compressions. Compress at >150 lines / >20 entries.

**Moving an entry here closes nothing.** Before writing "applied", grep the
destination and quote the operative SENTENCE; line numbers and paraphrases
decay. Zero hits: follow `40-maintenance.md` §3 "Zero hits has two causes".

**Entry not here?** Every compressed entry is verbatim in `LESSONS-archive.md`
under a dated banner. Grep it before re-adding. Pass sizes and results:
`41-file-registry.md` §LESSONS.md ledger. ⚠️ The 07-12 and 08-25 passes
falsely claimed grep-verified moves: trust archive banners, never `Status:`.

## RECURRENCE COUNTERS (applied rules climbing toward promotion)

At 3, §3 says draft the rule edit and ask in-session.

- **Subordinate holding write access reverts concurrent work — 2.** 07-14:
  codex wiped files silently. 07-28: codex reverted my fix, then truthfully
  said "no other file was modified". Reading the report caught neither.
  Live (re-grepped 2026-12-30), `memory/workflow_codex_subordinate.md`:
  "While codex holds write access to a tree, land nothing in it yourself:
  stage in scratch, merge after it exits". Codex-only; the old
  any-subordinate wording no longer resolves in `delegation-and-review`.
- **`gate-before-commit` cannot resolve `cd $VAR` — 2.** 07-11, 08-04: the
  variable stayed inert and the hook ran `$CLAUDE_PROJECT_DIR`'s gates.
  Live (re-grepped 2026-12-30), `40-maintenance.md` §1 hook row: "Write
  the absolute path LITERALLY in any command containing a commit, never
  via a variable."

## CLOSED COUNTERS (promotion executed — reopen rules only)

- **A read-only instruction is not a control — CLOSED at 4** (promoted
  08-26). 4th, 08-27: grok's brief, `--cwd`, `--disallowed-tools` and both
  `--sandbox` names leaked 5/5; only `--tools` held, and it fails OPEN on
  one unknown name. Live (re-grepped 2026-12-30): routing map R-D, "verify
  the boundary by attempting an escape, never by reading the flag name";
  `workflow_grok_subordinate.md` §CONTAINMENT; routing map :103 quotes
  "Classify an agent by the TOOLS IT HOLDS, never by what its brief asks
  for" — absent from its cited home, `delegation-and-review/SKILL.md`.
  A mechanism none of these cover starts a NEW counter at 1.

## 2026-09-19 — `git checkout -- <file>` in a probe reverted my uncommitted edit
- What happened: a tamper probe "restored" a helper with `git checkout`; on
  a dirty tree that also discarded the pending edit. A `cp` backup saved it.
- Root cause: `git checkout -- <path>` restores HEAD, not the pre-probe state.
- Rule change needed: NONE. Practice: on a dirty tree restore by COPY, check hash.
- Status: noted

## 2026-09-23 — frozen letter body edited to remove private names (`9b9f6a3`)
- What happened: one line of frozen `50-letter-to-future-sessions.md` changed.
- Root cause: the repo is PUBLIC; freezing does not outrank keeping names out.
- Rule change needed: NONE. The edit stands; future redactions get an entry.
- Status: noted

- 2026-09-24 (moira P3): NIM via opencode 0/3 — two stalls, one 410 EOL model
  still in `opencode models`. Catalog listing ≠ callable; rerouted to luna.

## 2026-10-16 — frozen harness replayed on a newer CLI: argv drift killed control
- What happened: opencode 2.0.x dropped `--dir`; every cell rc=1 in 0.0 s. VOID.
- Root cause: a frozen harness pins its own code, not the CLI it calls.
- Rule change needed: NONE. Practice: run ONE control cell first; rc≠0 <1 s = drift.
- Status: noted

## 2026-10-16 — a dead primary hid behind a fallback chain for 18 days
- What happened: `nimroute.py` FAST returned 410 since 09-28; calls fell
  through unseen. Fixed in claude-code-technique PR #30 (`c4b92c6`).
- Root cause: a fallback chain turns a permanent failure into silent latency.
- Rule change needed: proposed — `nimroute-operations` /
  `reference_nim_via_opencode.md`: a 404/410 on any chain entry is logged
  loudly and fails the probe. Needs the owner's go.
- Status: noted

## 2026-10-17 — "the pack" named three different texts; a rebench measured the wrong one
- What happened: a rebench asserted the WORKING `AGENTS.md` sha; the route
  uses the pinned commit's text, and a third bench used a third text.
- Root cause: a path was treated as a prompt's identity; it is commit + sha.
- Rule change needed: NONE. Practice: each arm names and asserts its sha.
- Status: noted

## 2026-10-17 — zsh `"$r:astra-pack/…"` ate the path: `:a` is a modifier
- What happened: zsh read `$r:a` as a modifier; every commit hashed empty input.
- Root cause: zsh applies `:a :h :t :r :e` to `$var:x`; bash does not.
- Rule change needed: NONE. Practice: write `"${r}:path"`; `e3b0c442…` = failed read.
- Status: noted

## 2026-10-17 — a GREEN selftest hid an analyzer that crashed on its own report
- What happened: the selftest skipped `report()`, which crashed on Python 3.9.6.
  Two review rounds missed it; one end-to-end fixture run found it.
- Root cause: the selftest covered decisions, not the entry point that prints.
- Rule change needed: NONE. Practice: run real entry points on fake data first.
- Status: noted

## 2026-12-14 — `git stash` in a scratch worktree popped the user's parked stash
- What happened: a failed `stash push` made `pop` consume the user's stash;
  recovered via `git fsck --unreachable` and `git stash store`.
- Root cause: `refs/stash` is shared by every worktree of a repo.
- Rule change needed: NONE. Practice: no `git stash` in scratch worktrees.
- Status: noted
