# operational-rigor · references: finding a root cause by elimination

**Load this file when** a failure has no confirmed root cause.

Full text of rules whose short form is in `../SKILL.md`, moved verbatim on
2026-12-29. If the two disagree, this file wins; report the conflict.
"§N" with no skill name means section N of `../SKILL.md`. "Above", "below" and
"this section" refer to the pre-split order, so the rule named may now sit in a
sibling file: search this skill's own folder (not your working directory) for the rule name. `references/...`
paths are relative to the skill folder. "Provenance" is `provenance.md`.

## From §6

**When a failure's root cause is not yet named — a bug, a silent failure, an
unexpected output — search for the cause by elimination before you change
code to fix it; guess-and-patch is the slowest path and it regresses.** Probes
that only OBSERVE — a log line, a trace, a byte count — are part of the
search, not the fix this defers (an assertion that aborts or a guard that
changes control flow is not observe-only — isolate it in a diagnostic harness).
§4 verifies a
KNOWN claim by running it; this is the upstream act of finding the claim, and
it extends §2's two-failure rule (which says *when* to stop and rediagnose)
with *how*. (`unprobed` — see Provenance.)

- **Enumerate the live hypotheses; don't fixate on the first.** List the causes
  consistent with the symptom before touching anything.
- **Design the single most-discriminating probe** — the observation whose
  outcome rules out the largest share of live hypotheses, not the one that only
  confirms the likeliest. A probe that can only confirm teaches little; prefer
  one that can *falsify*. Cheap structural checks precede expensive internal
  ones (§2: log what the action actually resolved to before theorizing about
  internal state).
- **Before you run the probe, write what EACH live hypothesis predicts it will
  show** — an outcome→hypothesis map, not a single guess. Run it, then eliminate
  every hypothesis whose prediction the result contradicts. Without those
  pre-committed per-hypothesis predictions an unexpected result just gets
  rationalized onto whichever cause you favor — the failure this step exists to
  stop. A result that contradicts your favored hypothesis is data, not noise.
- **Name a root cause only when a probe has positively confirmed it by
  execution** — "consistent with" is not "confirmed." Then, if a fix is in scope
  — a diagnosis-only ask stops at the named cause (§1's question-shaped
  classification) — fix and verify it per §4: the symptom is gone AND the
  mechanism explains why.
- **Escalate on stalemate, stagnation, or an exhausted budget.** Stalemate — two
  or more hypotheses survive your best discriminating probe equally — widen
  instrumentation or ask; don't guess between them. Stagnation — a full round
  adds no new information — stop and replan (§2's two-failure rule); don't re-run
  the same probe louder. And cap the search up front: after a set number of
  rounds with no confirmed root cause, stop and escalate with the trail even if
  each round still yields new information — productive-but-unconverging is its own
  stop, or the loop never ends.
- **Anti-patterns:** changing several things at once (you cannot attribute the
  fix), re-running a probe with no new angle, ignoring a contradictory result,
  and not recording each round's hypothesis → probe → outcome.
- Done: the root cause is confirmed by at least one executed probe; any in-scope
  fix is verified per §4; and the discriminating probes are recorded so the next
  failure of this class is cheaper.
  ✅ "empty output only on unicode inputs; hypotheses — encoding, a filter
  dropping them, a truncation. One probe, the byte length logged at each stage,
  discriminates all three at once; ran it — the drop is at the filter."
  ❌ "added a retry, a null-check, and an encoding cast together and it passes
  now" — three changes, cause unknown, no probe: it will regress.
