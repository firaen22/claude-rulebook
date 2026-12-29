# operational-rigor · references: decision notes, defer records, the owed-line sweep

**Load this file when** you settled a design choice, deferred measured work, or are about to send a completion report on mutating work.

Full text of rules whose short form is in `../SKILL.md`, moved verbatim on
2026-12-29. If the two disagree, this file wins; report the conflict.
"§N" with no skill name means section N of `../SKILL.md`. "Above", "below" and
"this section" refer to the pre-split order, so the rule named may now sit in a
sibling file: search this skill's own folder (not your working directory) for the rule name. `references/...`
paths are relative to the skill folder. "Provenance" is `provenance.md`.

## From §5

- **A settled decision gets a durable why-note.** On task-shaped work, when
  you settled a choice a later agent could silently reverse without the
  recorded why — an interface, an architecture or storage shape, a
  dependency, a documented behavior; not a micro-choice a later reader would
  never mistake for design — write a ≤5-line note (decision, rejected
  alternative, why) into the repo's existing decision record (ADR file,
  decision log, changelog) where the project keeps one, else into project
  memory; never only in chat, where the *why* is unrecoverable in practice,
  and §3's documented-decision rule can only protect a decision that was
  recorded. Code-level invariants keep their rationale inline per §3's
  mirror rule; this note is for choices with no single code site. Every
  task-shaped completion report carries the line "Decisions note: <path> |
  none settled this session", so a missing note is visible instead of
  silent. ✅ "Decision: shim at the adapter; rejected: changing the API
  (breaks mobile clients); why: the shim's measured latency cost is
  acceptable" → appended to the project's decision log, path cited in the
  report. ❌ the choice explained only in the final chat message.
  (`unprobed` — see Provenance.)
- **A deliberate "not now" on measured work records the evidence, not just
  the choice** (`unprobed` — see Provenance). One record, two forms: the
  decisions-note above stays the ≤5-line default, and deferring work that
  was measured, tuned, or adversarially reviewed escalates that SAME
  record — same home (the repo's decision record, else project memory),
  reported through the same "Decisions note: <path>" line — to a
  defer-record carrying: the evidence gathered, each claim's review
  verdict, every rejected alternative WITH the measurement that killed it,
  what remains unproven, and pre-registered revisit triggers — so the next
  attempt starts from evidence instead of re-deriving it. Companion gate:
  instrument before you tune — never ship a change whose target metric is
  not yet observable; its defer-record states how the metric becomes
  observable first.
- **Artifact gate — one owed-disclosure sweep before the report goes out.**
  Re-derive from the actions this run actually took which forced report
  lines it owes, and check each against the finished report. The owed
  lines, each defined solely by its own rule (this list gains a line
  whenever a new owed-line rule ships): the `AUTH:` line; the
  HIGH-consequence insufficiency line (§2); the twin-search line; the
  skipped-prescribed-follow-up naming; the `Decisions note:`
  line; the compaction word-diff record (skill-authoring §7); the
  dup-check result line (skill-authoring §5); the target-runtime line
  of a skill review record (skill-authoring §6); the held-out-reversal
  naming and the unnecessary-reversal disclosure (§3's rollback-order
  rule); the
  residual-risk statement. For each
  owed line that is missing, first confirm the underlying work actually
  happened — if it did, add the line; if it did not, do the work now or
  report the gap honestly. Writing a line for work not performed is
  fabrication, and an outward action with no grant to cite is reported as
  a finding, never papered over with a constructed `AUTH:` line. The
  re-derive always runs; remediation runs only when something is owed
  and missing — a clean report needs no edits, so the gate costs nothing
  on ordinary tasks. (`unprobed` in-house;
  external evidence — see Provenance.)
