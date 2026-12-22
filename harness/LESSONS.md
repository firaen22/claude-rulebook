# LESSONS — write-backs after mistakes (format: 40-maintenance.md §3)

Append-only between compressions. Compress at >150 lines / >20 entries.

**Moving an entry here closes nothing. Before writing "applied", grep the
destination and quote the operative SENTENCE — a "compiled into §N" reference, a
line number, or a paraphrase all decay, and nothing re-checks them.** Method for
doing that correctly, including when a zero-hit grep means the rule moved rather
than died: `skills/delegation-and-review/references/discovery-sweep.md`
§"A failed grep is not evidence of absence".

**Looking for an entry that is not here?** Every compressed entry is in
`LESSONS-archive.md`, verbatim, under a dated banner — grep THAT file before
concluding a lesson was never written or re-adding it. A heading absent from this
file is not evidence the lesson does not exist.

## Compression ledger

Narrative detail for each pass — what moved, what was verified, what was dropped
and why — lives in that pass's banner in `LESSONS-archive.md`. One line each here.

| Pass | Size at trigger | Moved | Note |
|---|---|---|---|
| 2026-07-12 | — | 6 applied entries | Named no destinations; 5 of 10 prescriptions later found not live as written. |
| 2026-08-25 | 243 lines / 19 entries | all 19 | Named destinations for only 9 of 19; 4 failures among the 10 it never named. Dropped one unsupported claim. |
| 2026-08-27 | 196 lines / 7 items | 5 objects | First pass to grep every destination and quote its sentence. Homed one orphaned order. |
| 2026-08-29 | 181 lines / 4 entries + 3 counters | 4 entries | All 10 destinations re-grepped: all resolve, but 3 line numbers drifted, 1 paraphrase never matched, 1 sentence had been REPLACED by a rule that inverts it. Homed the failed-grep order in discovery-sweep.md. |
| 2026-09-06 | 247 lines / 5 entries | all 5 | 30 destinations re-grepped whitespace-normalised: 29 resolve. 1 REPLACED (`41-file-registry.md` "prospective (new/edited lines only" — that section now records the 09-02 migration instead); the ≤150 rule itself is live in `40-maintenance.md` §4, so the prescription stands and only the citation rotted. Reverse-sweep found no pointer to any moved heading. Nothing dropped. |
| 2026-09-23 | 174 lines / 5 entries | 2 applied (09-11) | Both destinations re-grepped in `10-orchestration.md`: resolve. No back-reference to either heading. 3 counter line citations had drifted; re-pointed. 3 `noted`/no-status entries stay. |

⚠️ **CORRECTED 2026-08-26.** The 07-12 and 08-25 passes used to claim every moved
entry "was verified applied by grepping its rule in the destination cache before
the move." That was false. Read the archive's banners, never a `Status:` line.
Evidence: `claude code technique/experiments/lessons-applied-audit-2026-08-26/`.


## RECURRENCE COUNTERS (applied rules that are climbing toward promotion)

Kept as counters only — full text in `LESSONS-archive.md`. At 3, §3 says draft
the rule edit and ask in-session.

- **Subordinate holding write access reverts/wipes concurrent work — 2 instances**
  (2026-07-14 codex constraint-enforcement wiped files silently; 2026-07-28 codex
  deliberately reverted my landed fix and then TRUTHFULLY reported "no other file
  was modified", because it had put it back). Rule is applied at
  `skills/delegation-and-review/SKILL.md:557` — "While ANY subordinate holds
  write access to a tree, land nothing in it yourself: stage in scratch, merge
  after it exits" (re-grepped 2026-09-23; was cited :444, then :449); the counter matters because the two
  instances had different mechanisms and neither was caught by reading the
  report as specified.
- **`gate-before-commit` cannot resolve `cd $VAR` — 2 instances** (2026-07-11,
  2026-08-04; same hook, same shlex-inert-variable mechanism, both times it fell
  through to `$CLAUDE_PROJECT_DIR` and ran the wrong repo's gates). Applied in
  40-maintenance §1's hook rows + `~/.claude/projects/-Users-yauch-Documents-claude-code-technique/memory/feedback_hook_block_read_the_repo_line.md`
  (PROJECT memory, not global `~/.claude/memory/` — path corrected 2026-08-26
  after the bare `memory/` prefix sent an audit searching the wrong tree).
  Write literal absolute paths in any commit-adjacent `cd`.

## CLOSED COUNTERS (promotion executed — reopen rules only)

The at-3 promotion duty above does NOT apply to entries here.

- **A read-only instruction is not a control — CLOSED at 4 instances.** Promotion
  executed 2026-08-26 (3rd instance had landed 2026-07-28); 4th instance
  2026-08-27: grok — prose brief, isolated `--cwd`, `--disallowed-tools`, and
  both `--sandbox` names all uncontained (5/5), only the `--tools` allowlist held
  (2/2), and the NEW mechanism is that `--tools` FAILS OPEN on one unrecognised
  name (rc=0, no warning). Live at FOUR destinations:
  `skills/delegation-and-review/SKILL.md:537` — "Classify an agent by the TOOLS
  IT HOLDS, never by what its brief asks for" (quote corrected 2026-08-29: the
  earlier citation paraphrased it, and the paraphrase matched no text in the
  file) — and `:544` (worktree/enforced-copy boundary; cited :423/:431 before the
  08-29 re-grep, :429/:436 before the 09-23 one), routing-map rule R-D
  ("verify the boundary by attempting an escape, never by reading the flag
  name"), and `workflow_grok_subordinate.md` §CONTAINMENT. Full history in
  `LESSONS-archive.md` (08-27 compression). Reopen procedure: if a new
  incident's mechanism is covered by NONE of those four, append a new dated
  LESSONS entry as instance 1 of a NEW counter — never silently increment this
  closed one. (CLOSED here is counter-section vocabulary, not a `Status:`
  value.)


## 2026-09-16 — codex v0.154.0 silent no-assistant-turn + grok idle; cross-family review gate blocked
Running the cross-model-review gate on 3 opus-pack doctrine ports (~12KB inline
packet, well under the documented ~30KB codex cliff), BOTH cross-family CLIs failed
all 3 rounds — a tooling degradation, not a packet problem:
- **codex v0.154.0**: no or partial assistant turn. Round 1 (gpt-6-astra) stdout ended
  at the echoed prompt (no `codex` marker, no `tokens used`, `-o` never written); round 2
  (astra) emitted only a `[assumed]` preamble line then stopped; round 3 (gpt-5.6-luna,
  effort=high) again produced NO assistant turn at all. This is the "preamble-only → fully
  silent" degradation the codex playbook documents for >~30KB packets, now firing at 12KB
  on v0.154.0 — the cliff MOVED. Re-measure the inline-packet boundary on this version
  before trusting a codex review; check for the `codex` marker, never read an empty answer
  as a verdict.
- **grok-4.6**: classic multi-step IDLE — narrated its plan ("I'll read the brief, then
  the three files, then write the report") and exited without executing, 0–170 bytes, on
  BOTH the staged-files recipe AND an inline-judgement packet. Neither shape cured it this
  session.
- **Consequence (cross-model-review §6):** could not assemble ≥2 working families → cross-
  family gate UNMET, recorded as a gap; fell back to same-family fresh-context floor (my
  own re-derivation + one general-purpose agent, both PROCEED). Did NOT fake a dual-family
  PROCEED. Retry the CLIs next session; if codex stays silent at small packets, treat
  v0.154.0 as regressed and pin/roll back or re-probe the boundary.

## 2026-09-19 — `git checkout -- <file>` inside a probe reverted my own uncommitted edit on a dirty tree
- What happened: during a tamper-detection probe in a private project I appended a byte to
  a helper script, confirmed the guarded command refused, then "restored" with
  `git checkout -- <file>`. The tree was dirty: that command also discarded the uncommitted
  feature edit to the same file. Recovered only because a `cp` backup had been taken
  seconds earlier; re-verified by sha256 == the observed record's `helperSha256`.
- Root cause: `git checkout -- <path>` restores HEAD, not "the state before my probe" — on a
  dirty tree the two differ, and the probe's own edit and the pending work are indistinguishable
  to git.
- Rule change needed: NONE (existing rule covers it — operational-rigor §2 "baseline before you
  mutate" / repo-baseline). Practice: on a dirty tree, restore a probe by COPY (`cp file file.bak`
  → probe → `cp file.bak file`, verify hash), never by `git checkout`/`git restore`.
- Status: noted

## 2026-09-23 — frozen letter body edited to remove private names (`9b9f6a3`)
- What happened: `9b9f6a3` (2026-09-22) changed one line of the frozen body of
  `50-letter-to-future-sessions.md` (§"Three things the user did not ask for") to replace
  private project names. 40-maintenance §1 says the letter body is frozen like the diagnosis.
  Found 2026-09-23 while auditing the skill-authoring `unchanged-body-override` lock.
- Root cause: the rulebook repo is PUBLIC; the frozen body carried private names. Freezing
  protects history from rewrites, but it does not outrank keeping private data out of a
  public repo.
- Rule change needed: NONE. The edit stands; reverting it would republish the names. Record
  of the exception: this entry. Any future redaction of a frozen file gets its own entry here.
- Status: noted

- 2026-09-24 (moira P3): NIM via opencode 0/3 in one session — nemotron-3-super-120b 0-byte/rc0 stall; nemotron-3.5-lightning "socket closed" (60 s gateway); deepseek-v4-flash 410 EOL 2026-08-07 while still in `opencode models`. Catalog listing ≠ callable (again); rerouted twin to codex luna.

## 2026-10-16 — frozen harness replayed against a newer CLI: control arm died on argv drift
- What happened: sub-rebench lane C1 and the 08-23 five-way re-run replayed frozen harnesses that call
  `opencode run --auto --dir <cwd>`. opencode 2.0.x dropped `--dir`, so the control printed usage, rc=1 in 0.0 s
  on every cell → both lanes VOID. Found only after the full battery ran (claude-code-technique
  `experiments/sub-rebench-2026-10-16/RESULT.md` Lane C).
- Root cause: a frozen harness pins its own code, not the CLI it shells out to; a flag removal turns every
  cell into the same instant failure, which reads like a model result until the raw `__out.txt` is opened.
- Rule change needed: NONE (experiment-protocol Rule 2's driver gate covers it). Practice: before replaying a
  frozen harness on a newer CLI, run ONE control cell and open its raw output; rc≠0 in <1 s = argv drift.
- Status: noted

## 2026-10-16 — a dead primary hid behind a fallback chain for 18 days (nimroute FAST)
- What happened: `nimroute.py` PARITY[0]/FAST was `mistralai/mistral-nemotron`, HTTP 410 since its 2026-09-28
  EOL. Every routed call fell through to the next model, so callers saw answers and nobody saw the 410.
  Found by the 10-16 rebench's liveness probe; fixed in claude-code-technique PR #30 (`c4b92c6`).
- Root cause: a fallback chain converts a permanent failure of its first entry into silent extra latency;
  "catalog listing ≠ callable" (09-24 entry above, `reference_nim_via_opencode.md` "Catalog LIES") is the
  same family, but here the id was hard-coded, so no catalog read was involved at all.
- Rule change needed: proposed — `nimroute-operations` skill / `reference_nim_via_opencode.md`: a
  permanent status (404/410) on any chain entry is logged loudly and fails the probe, not fallen through.
  Needs the owner's go (code change in nimroute.py + doc line).
- Status: noted

## 2026-10-17 — "the pack" named three different texts; a rebench measured the wrong one
- What happened: 10-16 A2 labelled gpt-6-sol "+pack" DOWN (45/50). Its wrapper asserted the WORKING
  `astra-pack/AGENTS.md` (sha `bec8c00a`), but the live route prefixes the pin `67eb3ce` (sha `55941cca`);
  the 09-30 bench used a third text (`4a15952a`). Caught 10-17 while freezing the v1-vs-v2 PREREG, and
  TypeSafe's premise gate scored the "v1 was silent in both benches" claim 0.21 for the same reason.
- Root cause: a file path was treated as the identity of a prompt prefix; the route's identity is a commit +
  sha, and the working file drifts from it by design ("editing AGENTS.md changes no route").
- Rule change needed: NONE. Practice: every pack arm names its sha in the PREREG and the runner asserts that
  sha; an arm meant to measure a route pulls the text from the pinned commit, never the working file.
- Status: noted

## 2026-10-17 — zsh `"$r:astra-pack/…"` ate the path: `:a` is a history modifier
- What happened: `git show "$r:astra-pack/AGENTS.md"` in a zsh loop expanded `$r:a` (absolute-path modifier)
  → `fatal: ambiguous argument '/Users/…/67eb3cestra-pack/AGENTS.md'`; with `2>/dev/null` it silently hashed
  empty input (sha `e3b0c442…`) for every commit.
- Root cause: zsh applies `:a`, `:h`, `:t`, `:r`, `:e` modifiers to `$var:x`; bash does not.
- Rule change needed: NONE. Practice: brace every variable before a colon (`"${r}:path"`), and treat
  `e3b0c44298fc…` (sha256 of empty input) as a failed read, never a hash.
- Status: noted

## 2026-10-17 — a GREEN selftest hid an analyzer that crashed on its own report
- What happened: `analyze.py --selftest` (21 → 44 checks, mutation-tested) only called `score()`/`decide()`;
  `report()` formatted `Fraction` with `:.2f`, which raises on Python 3.9.6. The bench would have crashed on the
  real results. Two cross-family review rounds missed it; an end-to-end fixture run (fake results → handread →
  merge → analyze) found it in one try.
- Root cause: the selftest covered the decision logic, not the entry point that prints it.
- Rule change needed: NONE (experiment-protocol Rule 2's driver gate already covers it). Practice: before a freeze,
  run the real entry points end to end on fake data (driver + analyzer), and include the print path in the
  selftest.
- Status: noted

## 2026-12-14 — `git stash` in a scratch worktree popped the user's parked stash
- What happened: to prove regression tests fail on the original code, I ran `git stash push -- <files>` then
  `git stash pop` inside a detached scratch worktree. zsh did not word-split `$M`, so the push failed; the pop then
  applied the repo-global `stash@{0}` (the user's 2026-09-25 parked `compare-full-board.ts`) into the scratch tree
  and DROPPED it. Recovered via `git fsck --unreachable` → matched the untracked-parent tree → `git stash store`.
- Root cause: `refs/stash` is shared by every worktree of a repo; a pop in any worktree consumes the user's entry.
  Compounded by zsh no-word-split on unquoted vars.
- Rule change needed: NONE. Practice: never use `git stash` in a delegate/scratch worktree — swap originals in with
  `git show HEAD:<path> > <path>` from a bash script, and restore from a backup copy.
- Status: noted
