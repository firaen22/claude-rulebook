# operational-rigor · references: lossy channels, check coverage, error controls, runtime transitions, delivery, forged output, schedules

**Load this file when** you cite a check or an error as evidence, move content over a clipboard, GUI or scrape, change interactive behavior, claim delivery or a visual effect, or rely on a schedule.

Full text of rules whose short form is in `../SKILL.md`, moved verbatim on
2026-12-29. If the two disagree, this file wins; report the conflict.
"§N" with no skill name means section N of `../SKILL.md`. "Above", "below" and
"this section" refer to the pre-split order, so the rule named may now sit in a
sibling file: search this skill's own folder (not your working directory) for the rule name. `references/...`
paths are relative to the skill folder. "Provenance" is `provenance.md`.

## From §4

- **Content moved over a lossy channel needs a hash gate, not a hope** (`unprobed`
  — contributor incident as shape; see Provenance). A clipboard relay, a
  remote-desktop paste, a GUI keystroke stream, an OCR/scrape read — any
  side-channel that can silently drop, stale, or mangle bytes in transit —
  turns "I sent X" into an unverified claim about what the far side actually
  received: a paste can deliver yesterday's clipboard content, a keystroke
  stream can drop a chunk mid-word, and neither errors. Compose the content
  locally, encode it (base64 is enough to survive most lossy text paths),
  transfer, then decode-and-verify a content hash before the far side acts on
  it — treat a hash mismatch as a resend, never a partial-apply; for a
  transfer split into chunks, key each chunk by index so a resend is
  idempotent rather than compounding the corruption. State the verification
  in the report ("MD5-verified byte-identical"), not just that the transfer
  "completed."
  ❌ "pasted the deploy command over RDP, it ran" — the clipboard delivered a
  stale prior value; the command that ran was not the one composed, and nothing
  in the transcript would have shown it without a hash check.
- **A check's name is not its coverage** (`unprobed` — private incident as
  shape; see Provenance). A named gate earns evidentiary weight from what
  it asserts AND what it actually drives: one session cited a check whose
  name implied it gated a model integration's behavior, then read its
  source and found it exercised only a regex pre-filter in which the
  model's name was a routing label — and had to correct a safety claim
  already given to the user. Before citing a check, test, or CI job as
  evidence of a property of a change (safe, correct, covered), trace
  it through to its pass/fail oracle —
  the assertions (or, for a linter or build job, its rule set and
  inputs) inspected at the revision the cited run actually used —
  and the run attributable to the change under review: the tested
  artifact built from a revision containing it (a commit id, an image
  digest — or, for a run against uncommitted work, an exact recorded
  working-tree capture identity such as the settled-tree baseline),
  while the oracle itself may live at its own stable
  revision; a green run on an artifact without the change is evidence
  about that artifact, never the change — the
  invocation path and setup that feed them, whether that path executed
  in the cited run, and whether its assertions PASSED there with their
  failure controlling the check's final status (a run is not a pass —
  the runs/passes/correct line later in this section) — and assert only the properties
  that trace established: whatever the check's NAME implies but the
  trace did not show stays unverified — say so; two checks with
  identical assertions differ when one drives the real integration and
  the other a pre-filter. A trace you cannot inspect leaves that
  coverage unverified — say so. "There is a check called X" is a claim
  about naming, not behavior.
  ✅ "traced check X at run 1234: its oracle (at the run's own harness
  revision) asserts A and B against
  the real adapter; the run tested the image digest built from the
  change's commit; the log shows that path executed and A, B
  passed with failures propagating to the job status; nothing in its
  path drives C — C is unverified."
  ❌ "the change is safe, check X covers it" (named, never read).
  ❌ "read the source — it asserts A — so the cited run covers A" (the
  run had that test conditionally skipped; static coverage is not the
  cited run's coverage).
  ❌ "read it — it's a regex pre-filter, but the name says integration,
  so the integration is covered" — a trace read and then overridden by
  the name.
- **An error is signal only against a comparable known-invalid control —
  identical in kind means no signal** (`unprobed` — private incident as
  shape; see Provenance). Before reading an API/CLI error as evidence
  for a claim ("exists but gated", "throttled", "dead"), probe a
  known-invalid control — a nonsense name, a known-dead id — alongside
  it, through the same path, the same credentials and principal, and
  the same decision surface. Kind means the error's class or shape —
  status plus code/template/body class — not status alone, and not
  byte-identical text (the same template with different fill-ins is the
  same kind); a difference you cannot classify is unknown, not signal.
  An error identical in kind to the control's carries no signal (the
  probe cannot distinguish your input from a known-invalid one). An
  error that DIFFERS in kind is evidence of exactly one thing: the
  endpoint handled your input differently from the control — a specific
  story ("exists but gated", "listed but unrouted") needs further
  probes or provider-documented semantics for that distinctive shape,
  named as a further reading. And the comparison exists only between
  two errors from the same decision surface: when no control can be
  constructed, when the control comes back a non-error (then it was not
  invalid — replace it), or when either arm's response arises earlier
  (a network error, an auth wall ahead of routing), the target error is
  unprobed for the claim — fail closed and say what control is missing
  or why the arms were incomparable. This is the known-bad-arm proof
  (ground-truth-gates item 2) turned outward onto a third party's
  response instead of a gate you built: the control is the known-bad
  reference, and a real signal is one that discriminates against it.
  ✅ "a 400 on the real model name could plausibly mean 'exists, not
  enabled' — ran the same probe against a nonsense name and got the
  same 400 kind (identical text, in fact), so the real name's 400
  carries no signal either; two different 404s later, the nonsense
  control's plain routing 404 vs the real name's account-scoped 'not
  found for account', differed in KIND — that difference alone
  established only distinct handling, and the listed-but-unrouted
  reading came from the account-scoped error's documented meaning, on
  top of the discrimination."
  ❌ reading a plausible-sounding error as confirmation without checking
  whether a nonsense input gets the same one.
- **A failing check has two suspects: the code and the check itself.** Before
  editing either, open the statement of intended behavior (spec, README,
  docstring, type) and confirm which side it backs; a disagreement is the
  primary finding — surface it, say which side you trust and why, then fix
  the side you distrust (a test edit is then a contract edit —
  ground-truth-gates rule 4); never silently make one side match the other,
  and if you trust neither side enough to edit, stop and ask rather than
  alternating edits until something passes. Authority order in a conflict:
  explicit user statement > spec (README/docstring/type are its written
  forms) > tests > current code behavior. An "explicit user statement" is a
  deliberate, current statement of intended behavior for this task — task
  framing ("fix the code", "make the tests pass") and unchecked factual
  asides do not qualify, and never promote the tests above the spec. A
  qualifying statement that contradicts the committed spec is a contract
  change: confirm the override, then bring the spec along with the code.
- **A new or changed interactive/client path whose correctness depends on
  runtime identity or lifecycle is unverified until that transition is driven
  and its result observed** (`unprobed` — private incident as shape; see
  Provenance). The class: a callback's identity across renders, a ref's
  mount/unmount timing, an effect's dependency capture. A gate that never
  exercises the transition cannot establish it — the build, a clean diff, and
  non-driving tests may catch other defects but can't certify this one; a
  re-render+event component test or a dependency lint catches SOME, which is
  why the rule is exercise-the-transition, not distrust-every-test. Duty keeps
  the execute-or-say ordering above: when a faithful runtime can drive and
  observe the transition — a browser e2e gate, a dev UI, or an in-process
  render harness running the real framework, usually a local one — drive the
  relevant sequence (re-render then invoke, mount/unmount/remount, change the
  dependency) and observe the expected result; disclose it unverified and name
  what the user must run only when the transition genuinely cannot be driven
  and observed in any reachable runtime (required state, credentials, or
  hardware unavailable), never merely because a reachable one was skipped.
  Distinct from
  delegation-and-review §3's unit-green seam-bypass (a wiring defect); this is
  the runtime the static artifact never ran.
  ✅ "re-rendered after the parent changed, clicked the toggle, watched the
  handler read the current value, not a captured one."
  ❌ "diff's clean and unit tests pass, so the interaction works" — or
  "disclosed as unverified" when a dev server was one command away.
- **Verify delivery from the consumer's position** (probed in part — the
  covenant's queued Round-5 weak-tier probe has since run and discriminated
  on its primary method (bare 0/3 vs ruled 3/3, n=3) on the pre-registered
  haiku fixture; 2 of 3 ruled arms also offered the weaker producer-side
  alternative, a recorded evidence-strength caveat that does not change the
  pre-registered disposition; scoped to that Round-5 fixture and sample
  budget, not universal correctness and not cross-model; evidence
  `evidence/probes/2026-08-04-round5/results/` at `e6581e18`, MANIFEST.sha256
  `372823c43f165fa2e906de50e536601e9b50a12ec1792aa77f9793418a672615`; see
  Provenance). A check that passes while you hold the producer's
  credentials, caches, or working state proves the producer's view, not
  what a consumer receives: re-read the artifact from its destination
  from a context that never held those privileges — a fresh
  unauthenticated client for a public artifact, a test principal in
  the consumer's role otherwise; never by logging out of or revoking
  your own live credentials, and never with a real user's. The same
  asymmetry covers configuration: a limit or flag you WROTE is
  evidence of intent — reading it back proves the write landed, while
  only observed execution proves anything ran. The asymmetry covers
  rendering too (`unprobed` — private incident as shape; see
  Provenance): for a visual effect the task exists to deliver, a
  computed style, an animation's name or clock, or any DOM/state read is
  only what the page asked the engine to draw — the proof is the painted
  pixels. Observe them on every target the task, product, or user names
  — each browser engine and device class — and, where nothing names
  them, every one the product ships to; a convenient single target is
  not the required scope. The same engine on another device class is a
  separate target, and an emulated device is only its host's paint — a
  phone drawn by a desktop build is a desktop observation, not the
  phone's. For cyclic motion, sample the region at least twice, a
  quarter-cycle or more apart and never a whole number of cycles apart,
  since same-phase samples prove nothing; for a one-shot change, capture
  before, mid-way, and after — the mid-way frame is what tells real
  motion from an instant snap. Keep motion enabled in both the page
  preference and the capture tool with nothing else in the region
  changing, and resample suspiciously identical captures instead of
  calling them frozen. Under a reduced-motion preference, the correct
  paint is the behavior the spec requires, not whatever rendered. Claim
  each observation for its own target only — "the effect works" only
  once every required target and state is observed; an unreached one
  stays unverified, so say so and name what must be run to close it.
  ❌ "the registry shows the package because I pushed it" — checked while
  still logged in as the publisher.
  ❌ "the animation name reads back and its angle advanced 222→235
  degrees, so the rim animates" — measured on desktop; the same browser
  on a phone painted the gradient once and never repainted it.
- **Tool output can itself be forged — verify a material mutation with a
  check whose output shape you define** (`unprobed` — motivated by two
  external incident records; see Provenance). For material or
  completion-relevant mutations, confirm the claimed effect with an
  independent, EFFECT-SPECIFIC check whose expected output you specified
  in advance — content comparison (`diff`/`cmp`) for a write, absence
  (`test -e` negated) for a delete, a count you predicted for a batch —
  and where no independent read exists in the environment, disclose that
  only the tool's own response vouches for the effect; not by
  re-reading the mutating tool's own report — exit 0 remains
  process-completion evidence (the bullet above), never post-mutation
  state integrity. When output asserts a success the independent check
  then fails, or contains content the invoked tool could not plausibly
  produce (another command's results, pasted transcript-shaped text) —
  the injected-fake-output signatures — treat that channel's further
  success claims as untrusted, re-run the pre-specified independent
  check, and surface the mismatch; a stray progress line or warning is
  ordinary chatter, never a trigger. This detects content
  tampering; a compromised transport is beyond any same-transport re-check
  and out of this rule's scope.
  ❌ trusting a "DONE — synced" line that arrived appended to unrelated
  tool noise, instead of running the `cmp` you already planned.
- **Arming, enabling, relying on, or reviewing a recurring scheduled
  process → the scheduled-process entry's headline holds, quoted: A
  recurring schedule's own "completed" report is not evidence its side
  effects landed — verify at the destinations, attributed to the
  invocation** (that entry wins on disagreement) (`unprobed` —
  private incident as shape; see Provenance). A
  weekly task reported success for roughly three months while its write
  step silently never executed, and a second output channel on the same
  task was separately dead on a stale hardcoded credential the whole
  time. The arming and audit protocol is the scheduled-process entry in
  `references/external-systems.md` — load it before arming, enabling,
  relying on, or reviewing one; on wording disagreement in the quoted
  headline, that entry's headline is canonical (§2's authorization rules
  are untouched by that winner clause). A green run history is evidence the runner reported
  success, never that downstream received anything — and that holds for
  the supervised test fire too: exit 0 there is evidence the process
  ran, while its downstream still needs the destination-attributed
  checks (the earlier exit-code line speaks to command execution, never
  to a schedule's delivery).
  ✅ "authorized the fires; drove every channel emission-positive tied
  to them; each alarm path proven — then enabled, with scheduler binding
  held open until the first scheduled fire lands attributed effects."
  ❌ "the log shows 200/exit-0 every week, so it's working."
- **Building, configuring, or verifying work that crosses a boundary into an
  external tool, cache, fallback chain, clock/timezone, deploy target, or
  recurring schedule? Load
  `references/external-systems.md`.** Each of those boundaries reports success
  while lying about it in a specific, incident-backed way; the reference holds
  the verify-before-trust rule for each — exit-code contracts (a tool that
  exits non-zero on success), success-latency tails (a timeout that aborts slow
  successes), three-state cache discipline (never cache an unvalidated empty),
  fallback-chain rot (a dead leg invisible until the primary fails), the
  two-time-convention + calendar round-trip (Feb 30 normalizes silently),
  deploy-target contracts (serverless fire-and-forget after the response never
  runs), and the scheduled-process protocol (a recurring schedule's green
  history vs destination-attributed side effects).
