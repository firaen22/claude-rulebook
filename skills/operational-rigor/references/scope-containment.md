# operational-rigor · references: documented decisions, pins, bounded ship, interface sweeps, field meaning, pattern order

**Load this file when** you want to "fix" something that may be a decision, rely on a pin or comment, ship while a review finding is open, change an interface or identity, wire up a dangling field, or edit an ordered pattern chain.

Full text of rules whose short form is in `../SKILL.md`, moved verbatim on
2026-12-29. If the two disagree, this file wins; report the conflict.
"§N" with no skill name means section N of `../SKILL.md`. "Above", "below" and
"this section" refer to the pre-split order, so the rule named may now sit in a
sibling file: search this skill's own folder (not your working directory) for the rule name. `references/...`
paths are relative to the skill folder. "Provenance" is `provenance.md`.

## From §3

- **A documented decision is load-bearing — do not "fix" it.** Before removing an
  inconsistency or hardening a limitation, check whether it is a recorded decision
  (ADR, changelog, an inline rationale comment). If so, changing it *reverses a
  decision* — the owner's call, not an engineering tidy; a re-proposal ("adding X
  is easy now") is already-adjudicated information until its recorded re-entry
  criteria are met, not new information. Mirror rule when you write the odd-looking
  code: a counterintuitive-but-correct invariant carries its rationale +
  reproducing-test name inline, or a later agent "helpfully" reverts it.
  ❌ "I'll just fix this naming inconsistency while I'm here" — the inconsistency
  was the design.
- **A cited pin is only evidence of intent if it discriminates the disputed
  axis.** "Don't change this — it's pinned by a golden snapshot" or "the
  comment says this is deliberate" is not itself the verification: check
  what the citation actually binds. A snapshot pins only the region its
  inputs exercise — a snapshot whose inputs happen to make two candidate
  behaviors coincide constrains nothing about which one is intended, no
  matter how firmly the brief asserts it. A rationale comment can also be a
  factual claim rather than a decision, and factual claims decay — verify
  the premise still holds before treating the comment as binding.
  Procedure: enumerate every artifact alleged to pin the behavior, check
  each one's actual inputs or premises against the specific axis in
  dispute, not just its existence, then close three ways per artifact.
  Discriminates → admissible pin evidence; honoring it is the
  load-bearing-decision rule above applied under §4's authority order —
  and discrimination alone is not decision status: an artifact that
  merely captures current behavior (a generated snapshot, a factual
  comment) pins drift, not intent. Does not discriminate — inputs make
  the candidates coincide, or the premise is false or its path
  unreachable → that citation alone loses evidentiary force on that
  axis, and only that: it neither proves nor disproves drift, revokes no
  recorded decision, authorizes no change — the axis stays open on
  whatever grounds still bind (contract, owner, any other enumerated
  artifact). Cannot tell → treat the citation as binding for now:
  preserve the state, then escalate or gather the targeted evidence that
  would settle it — "could not verify" is never read as "not binding",
  though a higher authority in §4's order (an explicit user statement,
  the spec) can still decide the axis while the citation stays
  unresolved. Companion to the load-bearing-decision rule above: that
  rule says HONOR a real decision; this one says run the three closes
  above before treating a citation as one — and never read "could not
  verify" as free rein.
  ✅ "the brief says the golden snapshot pins this basis choice, but the
  snapshot's inputs make the two candidate bases numerically identical —
  this citation does not bind the choice; deciding it needs contract or
  owner grounds." ❌ "the comment says this is the compatibility path, so
  leaving it alone" — without checking whether anything still reaches
  that path. (`unprobed` — contributor sessions as
  shape; see Provenance.)
- **Bounded ship with a live broader-review finding requires
  delta-independence.** A bounded delta may proceed under its existing §2
  authorization while a broader review stays live only on positive evidence
  that the delta neither depends on nor can invalidate any live finding
  bearing on its load-bearing assumptions, dependencies, invariants, or
  execution boundary. A finding is live while unresolved at the relevant
  scope — deferred, pre-existing-but-applicable, or administratively
  scope-frozen all still count as live; administrative labels (`defer`,
  `scope-freeze`, "outside this packet") do not establish independence. A
  finding that is fixed, or evidence-backed `rejected-with-reason` /
  invalidated by the canonical review process, is no longer live — do not
  call that closure "independence", and a bare label is insufficient: the
  disposition must itself be evidence-backed. If a live finding is directly
  or indirectly load-bearing for the delta, the bounded-independence path is
  blocked — filename/path disjointness is not independence. Proceeding
  despite that dependency is not a delta-independence claim at all: it needs
  a separate explicit owner exception naming the live dependency and the
  accepted residual risk, and it is never inferred from those administrative
  labels, ordinary reconciliation, or generic waiver language. Such an
  exception remains subordinate to higher-priority and independently
  mandatory constraints: it accepts residual risk only within authority
  that can actually be waived, and does not override the `Priority when
  rules collide` order or any otherwise non-waivable requirement. Shipping
  an independent delta leaves the broader finding live at its actual scope.
  Evaluate cumulative/aggregate dependency across related bounded packets, so
  salami-slicing cannot implement a disputed plan piecemeal. Freshness and
  applicability are resolved by the canonical review process; deterministic
  self-tests establish harness state, not reviewer judgment
  (`cross-model-review §5b`); Planning may record dispositions and residual
  state but does not grant shipment (`plan-reconciliation INV-1`).
- Changing a schema, enum, status value, or interface: sweep every call site
  before editing (grep every touchpoint), leave no site on the old shape,
  and report any sibling defect found per log-don't-fix — a partial sweep
  ships a half-migrated shape. **Interfaces include observable output text and
  names** — error-message strings, test-assertion copy, output filenames,
  upstream column names (even a misspelled one), route/command names — each has
  hidden downstream consumers, so changing one is an interface change to sweep,
  not cleanup to tidy. **Changing WHO performs an action** (a token, service
  account, bot identity) is a behavior change with no code diff: it can add or
  drop downstream triggers, permissions, and rate-limit buckets — after any
  credential/identity swap, enumerate what keys off that identity and verify each.
- **The same field name can mean different things at different layers — a
  "defined but never wired" field is not automatically a wiring bug.**
  Before connecting a dangling input through, verify the identifier means
  the same thing at every layer it touches: a UI layer may already be
  compensating for the missing wire (folding the value into another field
  it does update), so wiring the dangling field through on top of that
  compensation double-counts it rather than fixing anything. Reproduce
  the numeric or behavioral consequence of wiring it before recommending
  the wire, then close by what you found. Same semantics at every layer,
  no compensation, and a reproduction showing the intended result → that
  licenses the wire (the call-site-sweep rule above still governs any
  shape change); a reproduction that does not show the intended result
  falsifies the claimed same-semantics reading — route it to the differ
  or cannot-resolve close, and do not wire. A compensation exists →
  check whether it is a recorded decision (a rationale comment, an ADR
  line, a cited pin); if it is, the documented-decision and pin rules
  above bind — owner's call, not an engineering tidy — and that close
  takes precedence over the rest. Semantics that differ with no recorded
  compensation, or a compensation that is not a recorded decision →
  resolve the intended semantics under §4's
  authority order, from evidence outside either layer's own reading that
  actually discriminates the disputed semantics (an explicit user
  statement, the spec, a parity fixture built against the external
  artifact — not either layer's current behavior), and move every layer
  to the resolved semantics in one change — never wire through while a
  compensation stays in place. Semantics you cannot resolve → wire
  nothing and remove nothing: report each layer's reading and any
  compensation locus, and escalate.
  ✅ "the sidebar folds this value into `budget` before the engine ever
  sees it; wiring it through separately would double-count it — resolving
  intended semantics from the parity fixtures first." ❌ "this field is
  declared but never passed to the engine — wiring it through" without
  checking what already reads or compensates for its absence. (`unprobed`
  — see Provenance.)
- **In a first-match classifier or sequential-replace chain, pattern ORDER is a
  load-bearing invariant.** More-specific must precede broader — a broad pattern
  placed first shadows the specific one silently (a generic digit-run redactor
  running before the token pattern once left a secret half-exposed; a
  wording-based error classifier that checked auth before quota permanently
  removed healthy keys, because the provider's quota errors carried auth
  wording). When touching such a chain, re-check every ordering constraint and
  pin each one with a regression case.
