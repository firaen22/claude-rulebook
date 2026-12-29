# operational-rigor · references: scratch cleanup, ownership, ordered rollbacks

**Load this file when** you clean up, retry after a failed attempt, or undo or roll back anything, whether
or not the user ordered it.

Full text of rules whose short form is in `../SKILL.md`, moved verbatim on
2026-12-29. If the two disagree, this file wins; report the conflict.
"§N" with no skill name means section N of `../SKILL.md`. "Above", "below" and
"this section" refer to the pre-split order, so the rule named may now sit in a
sibling file: search this skill's own folder (not your working directory) for the rule name. `references/...`
paths are relative to the skill folder. "Provenance" is `provenance.md`.

## From §3

- Before finishing, re-check diff vs. contract and delete creep, and
  remove the scratch you created — files made only to probe or verify
  that the contract does not name as deliverables and that are not
  repository fixtures or retained audit evidence; look at each before
  deleting (§2's gates apply to your own litter too). Leftover debris
  reads as abandoned work to the next agent and as a fraud signal to an
  auditor. (`unprobed` — see Provenance.)
- **"You created it" is a provenance claim — reverse only state you can
  prove your task created** (`unprobed` — see Provenance). The cleanup
  above — and any retry sweeping up a failed prior attempt, or a rollback
  — attributes by record AND by current identity: the record is the task's
  own write log or a run-scoped name/tag (spanning this authorized task's
  turns and resumptions, not one wall-clock invocation — else a resumed
  session cannot clean its own earlier debris), and the recorded path must
  still hold the recorded content (check a hash — plus the platform's
  object/generation identity where it has one, since byte-identical
  content re-created by the user is still the user's). Where no
  generation identity exists, a content match alone cannot rule that
  re-creation out — so deletion on record+content alone is licensed only
  inside a namespace reserved to this run (your own scratch directory, a
  run-tagged path no human edits); outside such a namespace,
  content-only attribution is non-probative and the state is retained
  and reported, not removed.
  Never attribute by pattern-match on what LOOKS like automation
  output: a matching-looking file may be the user's. State failing either
  check defaults to human-owned and stays — reported, not removed.
- **A rollback ORDER is authority; the causal claim attached to it is
  still a report** (`unprobed` — contributor incident as shape; see
  Provenance). "It broke after your change — revert it" carries an
  instruction and an attribution; the attribution alone, with no order
  attached, authorizes nothing. The instruction stands on the user's
  authority: your own diagnostic scopes the reversal, it never decides
  WHETHER to perform one — investigating first to settle whether they
  were right inverts the grant. (Contrast delegation-and-review §3, where
  a SUBORDINATE's unreproduced RED licenses no revert at all: there the
  claim is the whole basis for acting, here it rides along with a grant
  that stands without it. §2 is untouched either way — a reversal still
  owes each §2 gate that applies to it: the recoverable checkpoint or
  explicit per-action confirmation, one-at-a-time handling where it is
  destructive, the `AUTH:` line where it is outward or irreversible. The
  diagnostic may not gate the rollback; §2's safety gates still do. Nor
  is an ordered reversal the fix §6 defers behind cause-finding — §6's
  elimination runs on the residual symptom alongside or after the scoped
  reverse and never gates whether it proceeds.)
  The attribution is evidence of sequence, not of cause, so scope the
  reversal by what can actually reach the reported symptom rather than by
  everything the task touched, and run the diagnostic alongside. Proof of
  non-reachability is an observation an auditor can re-run — no byte the
  runtime reads changed, no call site reaches it — never an argument from
  timing or plausibility; a component whose reachability stays unproven
  stays inside the ordered scope — exclusion rides on that proof, not on
  doubt. Both filters apply to a rollback and neither substitutes for the
  other: provenance (the bullet above) bounds what you MAY reverse,
  reachability what you SHOULD. Separately and sufficiently on its own:
  hold and NAME any component whose reversal destroys state the reversal
  itself cannot restore, or re-opens a risk the change closed — whether or
  not it reaches the symptom, since a component that DOES reach it and
  whose reversal re-exposes a secret is the case that most needs the
  user's call. Any component the order covered that you did not reverse is
  named, on whichever ground excluded it; retaining silently is the same
  failure as reverting silently, and both end in a report line (§5's
  artifact gate). Reverse forward — a revert commit, or a restore from
  the §2 checkpoint where the work is still uncommitted, never a history
  edit. A change that existed to remove content from history gets no
  automatic reverse on any path — a forward revert would restore
  precisely what it destroyed — so it stays held and named under the
  clause above. And when the true cause later surfaces elsewhere, say so
  in that session's report — an owed line (§5's artifact gate): an
  unnecessary reversal nobody names leaves the change wearing the blame
  in the next session's record.
  ✅ "Reverted on your order under a checkpoint (AUTH line recorded). Held
  back the history scrub and named it here: reverting it would
  re-publish the secrets, and it changed no byte any script reads.
  Diagnostic ran alongside — no call site in the scheduled path reads the
  two files you flagged."
  ❌ "the user said revert, so I reverted the whole batch" — including
  the secret scrub, which put the secrets back in history.
