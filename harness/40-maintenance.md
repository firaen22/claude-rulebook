# Maintenance Protocol — how to update this system safely

Audience: future main-session models (sonnet/opus tier). The system's value decays
if it drifts from reality OR if it bloats. This file governs both.

## §1 — Edit permissions by file

**Standing rule only.** Port history, size ledgers, retarget maps and probe verdicts
moved to `41-file-registry.md` on 2026-08-26 (verbatim, word-checked) — read that
before a re-port or a size decision, not before an ordinary edit. On any disagreement
between the two, **this table wins**.

| File | May edit autonomously? | Rule |
|---|---|---|
| `~/.claude/harness/00-DIAGNOSIS.md` | NO (frozen) | Historical document. Never edit. If a diagnosis becomes stale, note that in LESSONS.md, don't rewrite history. |
| `~/.claude/CLAUDE.md` (global) | ASK USER first | Highest blast radius — every session loads it. Hard ceiling 100 lines (§4). Allowed autonomously: fixing a factually broken pointer (file moved/renamed) — fix it, tell the user in the same turn. Rules killed as redundant with a global R-rule are listed in `41-file-registry.md`; each verdict is TIER-BOUND and conditional on its R-rule surviving. |
| Project `CLAUDE.md` files | ASK USER first | Same rule as global. |
| `10-orchestration.md` | YES for §0 facts | Update tool/model availability when VERIFIED changed (a probe failed / harness offers different models). Routing-table strategy changes: ASK USER. |
| `20-judgment-rubrics.md` | NO thresholds; YES examples | Numeric thresholds (retry cap 2, ~3× scope, 20% spot-check) changed only with user sign-off. ADDING a good/bad example from a real session: autonomous, append-only. |
| `30-delegation-templates.md` | YES, append-only | Add a template or a field; never delete the "report failure honestly" or edge-case lines. Structural rewrite: ASK USER. |
| `50-letter-to-future-sessions.md` | Handoff section only | §Handoff is a live scratch area — update freely. The rest was condensed 2026-12-22 on the owner's order; further changes: ASK USER. |
| `40-maintenance.md` (this file) | YES wording; **ASK USER** for new standing orders / thresholds | Governs itself — the gap that let the 2026-08-27 compression add a §3 standing rule with no permission bit (found by me and independently by a cross-model review, 2026-08-28). Autonomous: rewording, fixing a broken pointer, correcting a demonstrated factual error, adding an incident to an EXISTING rule. ASK USER: any NEW standing order, any numeric threshold, any §1 row change. **Compression is not a rule-addition channel** — if a compression finds an order with no home, draft it, ASK USER in the same turn, and leave it unapplied until approved (row reworded 2026-09-02 on user sign-off; the old "add it and say so" contradicted this row's own ASK USER). |
| `41-file-registry.md` | YES, append/update per file | Evidence layer for this table: port history, size ledgers, probe verdicts. Update its entry in the SAME session as any port/extraction/probe touching a registered file. Never write an order here that isn't in §1. |
| `~/.claude/harness/LESSONS.md` | YES — this is YOUR file | See §3. Create it on first lesson. |
| `~/.claude/harness/LESSONS-archive.md` | YES, append/compression-target | Where applied/dead `LESSONS.md` entries move on compression (§4). Append-only — never rewrite an archived entry; re-point any back-reference in the SAME edit that moves an entry (§3). Line-ceiling-exempt (§4 closed list: this file + `41-file-registry.md`); the density twins still apply. |
| `~/.claude/memory/reference_subordinate_routing_map.md` | YES for facts; **ASK USER** for route-table strategy | Global CLAUDE.md routes THROUGH this file, so it WINS over `10-orchestration.md` §2 on executor choice — and must therefore carry at least that file's permission bar, not the blanket memory-file YES. Autonomous: model availability, measured scores, liveness (a pool churns hourly). ASK USER: changing which executor a task SHAPE routes to. (Row added 2026-08-29 after a cross-model audit found the winning table autonomously editable while the losing one was gated; approval recorded retroactively on user order the same day, after a review flagged the row as unclaimed.) |
| Memory files (`.../memory/*.md`) | YES | Existing memory rules apply (update-in-place, no duplicates, delete wrong ones). **Exception: the routing map has its own row above.** |
| `~/.claude/skills/delegation-and-review/SKILL.md` (+ `references/`) | YES | CACHE over `10-orchestration.md`, `30-delegation-templates.md` and the subordinate playbooks — not a source of truth. §5 write-back applies. Over the §4 soft ceiling by user approval; the next addition must EXTRACT, not grow. **`references/lenses/`** (router + per-artifact review lenses, built 2026-08-29) is governed by its own executable gate: run `bash references/lenses/check-lenses.sh` after ANY edit to a lens or to `ROUTER.md` — it enforces the 40-line cap, prose density, and router↔file reachability in BOTH directions. A new lens needs a MEASURED incident behind it, not a hunch. (`references/` row added 2026-08-29 on user approval; history in `41-file-registry.md`.) |
| `~/.claude/skills/operational-rigor/SKILL.md` (+ `references/`) | YES wording; NO thresholds | CACHE over global CLAUDE.md R0–R8 + `20-judgment-rubrics.md`. §5 write-back applies; numeric thresholds change only with the source (user sign-off). Next addition must extract. |
| `~/.claude/skills/ground-truth-gates/` (SKILL.md + scripts + references/) | YES | CACHE over the ground-truth-harness-pattern doc (claude-code-technique). **Any edit to `scripts/` re-runs the PASS *and* FAIL probes before claiming run-verified.** Next addition must extract. |
| `~/.claude/skills/skill-authoring/SKILL.md` (+ `references/`) | YES | CACHE over `00-DIAGNOSIS.md`, this file, and the letter's degradation modes. §5 write-back applies. Well past the tested no-dilution band: **the next addition to this file must EXTRACT, not grow — this order binds absolutely** (history behind it in `41-file-registry.md`). |
| `~/.claude/skills/cross-model-review/SKILL.md` | YES wording; NO lineup | Installed port of opus-pack; doctrine only, NOT a cache over anything local. **Never write machine-specific detail into it** (which CLIs, slugs, effort flags, pins) — that lives in `workflow_*_subordinate.md`; its own §1 forbids a hard-coded lineup. Ships three in-body `unprobed` markers — never cite them as measured here. Re-port remaps sections against the LIVE files, never from a stored map. |
| `~/.claude/skills/skill-vetting/SKILL.md` + `~/.local/share/opus-pack/skill_snapshot.py` | YES wording; NO verdict semantics | DRIVER over `operational-rigor` §2 + `references/install-gate.md` — that file is canonical and WINS on disagreement. **The digest tool is deliberately OUTSIDE `~/.claude/`** (§3 requires running it from a trusted copy outside the tree being vetted, and `~/.claude/skills/` is exactly such a tree) — do not "tidy" it inward; set `TOOL=~/.local/share/opus-pack/skill_snapshot.py`. Re-run `python3 test-skill_snapshot.py` after ANY edit to the tool. **KNOWN UNFIXED HAZARD:** a candidate's DIRECTORY NAME is attacker-chosen and `$`, backtick, backslash and `"` survive double-quoting — a name that is not `[A-Za-z0-9][A-Za-z0-9._-]*` goes in NO shell command at all; record BLOCK. |
| `~/.claude/skills/security-architect/SKILL.md` | YES wording; NO severity ladder | Installed port of opus-pack; loads on trigger only. TWO rules ship `unprobed` (capability triangle, guardrail/denial-of-wallet) — never cite either as measured. Its per-platform secret-storage table is capability-NEGATIVE content, the class that rots silently: re-verify yearly, and re-probe before acting on any "platform X can't do Y" line. |
| `~/.claude/hooks/gate-before-commit.sh` + `~/.claude/hooks/parse-commit-command.py` | YES script; ASK USER to remove/disable | Blocks `git commit` while the TARGET repo's `checks/run-all.sh` is red; inert in repos without gates. Requires BOTH files and `python3`. Re-verify after ANY edit: `bash ~/.claude/hooks/test-gate-before-commit.sh` (34 paths). Known false negative: a commit inside `bash script.sh` bypasses it. **Known false POSITIVE — the parser treats shell variables as inert text, so `git -C "$VAR" commit` resolves the target to the literal `$VAR`, fails the dir check, and silently falls back to `$CLAUDE_PROJECT_DIR`'s gates. Write the absolute path LITERALLY in any command containing a commit, never via a variable.** (2 recurrences: 2026-07-11, 2026-08-04.) |
| `~/.claude/hooks/observe-compaction-events.sh` | YES script; ASK USER to remove/disable, and **before it does anything but log** | PHASE 0 measurement hook. **Measurement only** — writes ONE file per event into the `~/.claude/session-state/observed/` DIRECTORY (`<ns>-<pid>.complete.json`, `.truncated.json`, `.error.txt`), advisory caps 5 MB / 2000 files, prints NOTHING on stdout (SessionStart stdout enters the session context), and **never deletes** (no `unlink`/`rename`/`ftruncate`, every file `O_EXCL|O_NOFOLLOW`). **Probe any `$HOME`-writing hook only with `HOME` set to a tempdir** — this hook's log lives under `$HOME`, and an un-isolated probe once wrote a synthetic record into the live log. **Turning this into a hook that preserves, injects, or recovers anything is a NEW design and goes back to ASK USER** — four reviewers rejected the version that did. History, install/version identity, the contract harness, matcher inventory, the three questions it answers, and the corrected `$1` rationale: `41-file-registry.md`. |
| `~/.claude/hooks/gate-credential-destruction.py` | YES script; ASK USER to remove/disable | Blocks destructive verbs (rm/unlink/shred/srm/truncate, git rm, incl. sudo/env wrappers and control-syntax prefixes) against credential-pattern paths (ssh keys, .env, .pem/.key, .ssh/.aws/.gnupg). Re-run `bash ~/.claude/hooks/test-gate-credential-destruction.sh` after ANY edit, and re-gate on any upstream update — a passed gate certifies the version read, not the path. **NB it is an accidental-destruction gate, NOT a security boundary** (newline-separated commands, `bash -c`/eval, redirect/var indirection are NOT caught — real protection is filesystem isolation). Override: `CRED_GATE_APPROVED=1` prefix, one command only, logged. Known false positive: it text-scans heredoc bodies, so docs QUOTING a destructive example trip it — write those via Write/Edit, not Bash heredocs. Blind spots: xargs rm, find -delete, `>` truncation, Write/Edit overwrites. |
| `~/.claude/hooks/harness/cache_gate/` (cachelib · build_cache · check_caches · check_catalog · check_density · cache_manifest.json · pre-commit) | YES script; ASK USER to remove/disable | The harness's own commit-time gates. `check_caches` (P1b): pins each distilled cache's SOURCE shas + its own BODY sha; exit 0 fresh / 1 drift / 2 error. `check_catalog` (P1a): §1↔41 completeness + verdict-parity. `check_density` (P1a): §4's two density twins — prose ≤13 w/l, any table row ≤150 fields — across `CLAUDE.md` + `harness/*.md`; exit 0/1/2. The committed `pre-commit` hook runs ALL THREE on the STAGED INDEX (`git checkout-index`); `scripts/run_all.sh` runs ALL THREE on the worktree. Re-verify after ANY edit: `bash ~/.claude/hooks/harness/scripts/run_all.sh` + the P1a/P1b batteries. Fail-closed idioms: ROOT-from-file-location, resolve-within-root, GateError→exit 2. `check_catalog` prints its governed-scope patterns + special-cased objects on every run; the §1 verdicts it checks are mirrored per-object in `41-file-registry.md`. |

**Before ANY edit to ANY harness file:**
1. Back up to a **path-derived** name — never the bare basename:
   ```
   r=<tree you will edit>   # ~/.cursor/rulebook or ~/.claude; back up each one you edit
   f=<file-relative-to-r>   # e.g. skills/skill-authoring/SKILL.md
   cp -n "$r/$f" ~/.claude/backups/"$(basename "$r" | tr -d .)-$(echo "$f" | tr / -).$(date +%Y-%m-%d-%H%M%S).bak"
   ```
   → `rulebook-skills-skill-authoring-SKILL.md.2026-08-26-155502.bak`. The timestamp alone is
   NOT collision-proof: `SKILL.md` is the most common filename in the tree, so two
   basename backups in the same minute silently clobber — it happened 2026-08-26,
   destroying `skill-authoring`'s pre-edit copy while `delegation-and-review`'s
   survived under the identical name. The path is what disambiguates, not the clock.
2. Make the edit.
3. Read the file back; check the edit landed AT THE LOCUS the diagnosis named (grep
   that bullet/row/identifier — unchanged means the fix missed, as the 2026-09-02
   CLAUDE.md patch did) and broke no adjacent text. After any edit to CLAUDE.md or
   `harness/*.md`, run `check_density.py` (§4) before reporting. For a table row in
   any other file: `awk '/^[[:space:]]*\|/ {print NF}' FILE | sort -rn | head -3` (limit 150).
4. If the file is referenced by CLAUDE.md and you renamed/moved it — you almost
   certainly shouldn't have. Restore from backup.

## §2 — Verify before you "fix"

A harness instruction that fails once is not necessarily wrong — reproduce first
(R0 applies to the harness itself). Example trap from the evidence base: a grader
once mislabeled 3 real bugs as false positives because its own reference data was
buggy. Before editing a rule because "it didn't work": run the probe twice, check
whether YOU deviated from the rule, and only then edit.

## §3 — Where lessons go: `~/.claude/harness/LESSONS.md`

After any mistake that cost >15 minutes, or any harness rule that misfired, append
an entry (this replaces scattering lessons across chat and random memory files):

```
## YYYY-MM-DD — <one-line title>
- What happened: <2–3 lines, concrete — commands, files, error text>
- Root cause: <one sentence with a MECHANISM, not "it failed">
- Rule change needed: NONE | <proposed edit + which file> 
- Status: noted | user-approved | applied-on <date>
- Destination (required for applied-on): <file:line> "<operative sentence, pasted from a grep hit>"
```

Rules for LESSONS.md:
- Append-only between compressions, except Status and the Destination line. A
  compression-log line in the header may be annotated when a later check falsifies it.
- A lesson proposing a CLAUDE.md or threshold change stays `noted` until the user
  approves. Mention pending ones when relevant, not every session.
- Recurs 3 times → draft the rule edit and ask the user in the current session.
- **Never write "applied" from memory.** Grep the exact file the claim names and paste
  the operative sentence (the imperative itself, not a heading) with the date. This
  binds logging a counter instance, setting `applied-on`, writing or updating a closed-counter stub,
  and moving an entry. A false "applied" silently disables promotion.
- **Zero hits has two causes:** the rule is absent, or the phrase spans a line wrap.
  Rule out the second before writing "NOT applied":
  ```
  python3 -c "import re,sys; print(re.sub(r'\s+',' ',open(sys.argv[1]).read()).count(sys.argv[2]))" <file> '<phrase>'
  ```
- Before moving an entry, find back-references and re-point them in the same edit, even
  ones that were already broken:
  `rg -n 'LESSONS\.md' ~/.claude/skills ~/.claude/harness ~/.claude/memory`

## §4 — Growth limits and compression

- LESSONS.md: compress at >150 lines or >20 entries. Merge duplicates, propose recurring
  ones as rules, move applied/dead entries to `LESSONS-archive.md`. Never compress away
  an unapplied `noted` entry.
- Global CLAUDE.md: hard ceiling 100 lines. If an addition would exceed it, move something
  out first.
- Harness files: soft ceiling ~200 lines. Past that, split, or cut history. Keep the
  examples that show how a rule is applied.
- Exempt from the LINE ceiling only, CLOSED list: `LESSONS-archive.md` and
  `41-file-registry.md`. Adding a file is a user decision. An evidence file carries no
  order that is missing from a rules file; if you find one, add it to the rules file.
- **Density twins, enforced by `check_density.py`:** prose averages ≤13 words per line
  across a file, any table row ≤150 fields. Wrapping to more lines is never the fix; move history out.
  `python3 ~/.claude/hooks/harness/cache_gate/check_density.py`
- MEMORY.md index: one line per memory; a new or edited line is ≤150 characters. Content
  lives in the memory file. Untouched older lines are separate debt.
- No scheduled maintenance, and no tidying as a side quest (R3). A restructure needs the
  user's order.

## §5 — Staleness and write-back

- A CLI or model route errors unexpectedly → probe it. If the probe shows the tool
  changed or vanished, update its playbook and, if §0 of `10-orchestration.md` names it,
  that section too, with the date and the probe output. Replace the stale line; git history keeps the
  old one.
- A change to a harness source or playbook that alters DISPATCH BEHAVIOR (syntax, a trap,
  model choice, a routing or verification rule) updates its skill cache (§1) in the
  same session, in the `Cache over` header (naming where the body differs) when the body
  is an upstream port: a stale cache loads first and hides the correction. On
  a live conflict the harness wins (R8).
