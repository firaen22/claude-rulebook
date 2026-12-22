# Letter to Future Sessions

Condensed 2026-12-22 on the owner's order from the 2026-07-03 letter. The original and
its handoff log are in this repo's git history (`git log -- harness/50-letter-to-future-sessions.md`).

This letter is advice: where it differs from `CLAUDE.md` or `10`–`40`, they win.

## How this system degrades, and the countermeasure

1. **CLAUDE.md bloats by accretion.** Incidents go to LESSONS.md. Only a lesson that
   recurs 3 times is proposed as a rule. Ceiling: 100 lines (`40-maintenance.md` §4).
2. **Verification becomes theater.** The reviewer is fed the producer's summary, or
   "expected" is written after seeing "actual". Either one voids the check: redo it or
   mark the result unverified.
3. **Stale facts get followed literally.** Model names, flags and paths go stale. The
   live tool beats the file: probe on error, then correct the file with a date.
4. **Retry loops burn sessions.** Name the failure mechanism before EVERY retry
   (`20-judgment-rubrics.md` §4), and escalate after two failed rounds.
5. **Memory contradicts itself.** Update in place and say what is superseded.
6. **Measuring replaces shipping.** A benchmark is tidier than real work. Run one only
   when a live decision depends on something unmeasured.

This system raises the floor, not the ceiling. Checklists catch skipped steps; they do
not supply taste or find the defect nobody briefed. When they stop helping, use
`20-judgment-rubrics.md` §6.

## Handoff — live section (update freely, per 40-maintenance)

Settled by the owner; do not raise again:
- Telegram bot token rotation: declined 2026-07-05, accepted risk.
- Pruning unused connectors: suggested 2026-07-05. The unauthenticated packs come from
  the desktop app, so only the owner can remove them.

Standing facts:
- `permissions.ask` pins, restored 2026-12-22 on the owner's order after they were found
  missing: order create/delete, purchase, iMessage send and osascript, matched by MCP
  tool name on any server. Tested with stub tools: they hold even with permissions
  bypassed, and a headless run denies them. They do not cover the same actions done
  through a browser, Bash or computer use, or a tool named differently (`place_order`,
  `checkout`); the CLAUDE.md hold rule does. Keep them.
- `~/.claude` is a whitelist git repo; `~/.cursor/rulebook` is where doctrine is edited.
- `shopcom-catalog-update` existed on disk but was not registered (2026-07-06).
  Re-register it only if the owner asks.
