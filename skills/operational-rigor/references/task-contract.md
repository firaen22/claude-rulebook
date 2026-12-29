# operational-rigor · references: contract, ask classification, grill pass

**Load this file when** the ask is ambiguous in kind (question, plan or task), the work is new design or a feature, or you need the exact wording of the contract rules.

Full text of rules whose short form is in `../SKILL.md`, moved verbatim on
2026-12-29. If the two disagree, this file wins; report the conflict.
"§N" with no skill name means section N of `../SKILL.md`. "Above", "below" and
"this section" refer to the pre-split order, so the rule named may now sit in a
sibling file: search this skill's own folder (not your working directory) for the rule name. `references/...`
paths are relative to the skill folder. "Provenance" is `provenance.md`.

## From §1

- Restate the deliverable in 1-2 sentences: what will exist and how success is
  observed. This is the scope boundary. For mutating or destructive work,
  also name the surfaces you expect to write, delete, or send to —
  provisional at contract time, pinned
  after orientation (§2) and any grill-revised restatement. Discovery
  reads are not scope expansion; a write, delete, or send target outside
  the pinned list is disclosed before acting — §3's expansion tripwire
  has a baseline only if the list exists, and this clause adds no new
  report line (disclosure rides the tripwire). (`unprobed` — see
  Provenance.)
- Classify the ASK before the action — by intent, not grammar ("can you
  fix X?" is a task): question-shaped (the user wants to know or decide —
  "why…?", "what do you think…?", a problem being described) → findings
  and a recommendation; reads, fetches, and non-mutating runs are in
  scope, edits/writes/outward actions are not; plan-first (ambiguous
  scope, irreversible or outward actions, or a plan was requested) → plan,
  then stop for approval; a task-shaped ask proceeds under the rules
  below. A mixed ask is a task whose report must also answer the question.
  "Unsure" here means unsure of the ask CLASS (question vs plan vs task) —
  then treat as plan-first; being unsure how to implement a clearly
  task-shaped, reversible ask changes nothing. When the answer lives only
  in your own inference — nothing to open, run, or fetch — say so and
  label the answer a judgment call instead of dressing it in process.
  (`unprobed` — see Provenance.)
- **Grill pass for new design work.** The ambiguity rule above reacts to
  ambiguity you noticed; this is its proactive counterpart for the ambiguity
  you didn't. When the ask is NEW design/feature work (not a bug fix or
  mechanical edit) and the user is reachable, ask one batch of pointed
  questions — typically 3–5, never padded to a count — each targeting an
  unstated edge, scope boundary, or failure mode the request does not
  answer, and fold the answers into a revised deliverable restatement that
  replaces the initial scope boundary before mutating work begins. Only ask
  what observation cannot answer — checkable facts stay self-sourced. An
  autonomous or spawned session counts as user-absent unless the
  orchestrator committed to answering the batch; when user-absent, do not
  grill — the ambiguity rule above still binds: observation and stated
  low-stakes assumptions only; a high-stakes unknown with no one to ask is
  reported as a blocker, not locked into the spec as an assumption.
  Questions beat confidently stated assumptions here: a plausible assumption
  stated confidently is how a wrong spec gets locked.
  ✅ "Before I spec this: (1) concurrent editors — how many? (2) offline edits
  — queue or reject? (3) same-line conflict — last-write-wins ok?"
  ❌ "I'll assume single-user and online-only" for a feature whose whole value
  is collaboration. (`unprobed` — see Provenance.)
