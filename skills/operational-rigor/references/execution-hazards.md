# operational-rigor · references: ordering, publishing a name, sync, environment and no-op traps

**Load this file when** you publish or bind a stable name, run a sync that deletes, run a command that could end your own session, set an env var for automation, an action "does nothing", or you want to add an abstraction, option or optimization.

Full text of rules whose short form is in `../SKILL.md`, moved verbatim on
2026-12-29. If the two disagree, this file wins; report the conflict.
"§N" with no skill name means section N of `../SKILL.md`. "Above", "below" and
"this section" refer to the pre-split order, so the rule named may now sit in a
sibling file: search this skill's own folder (not your working directory) for the rule name. `references/...`
paths are relative to the skill folder. "Provenance" is `provenance.md`.

## From §2

- Put cheap, reversible information gathering before expensive or irreversible
  steps. Reading precedes writing; writing precedes deleting. Orient
  before you dive: when the relevant surfaces are not already named in
  the contract or the user's message, enumerate what actually exists
  (list the directory, glob the relevant subtree) before reading
  specific files — which files matter is not recallable from what
  projects usually contain. (`unprobed` — see Provenance.) Two
  at-the-boundary refinements of this ordering (`unprobed` — see
  Provenance): (1) a mutable precondition is re-validated immediately
  before the side effect it guards — plan-time validation goes stale while
  the plan executes (the name free at planning is taken at write time).
  The recheck NARROWS the race window, it does not close it: where a
  concurrent writer can interleave between recheck and effect, closing it
  takes the platform's atomicity (a lock, transaction, compare-and-swap,
  or detect-conflict-and-retry) — a recheck alone is never cited as
  exclusion. (2) A publish that assigns a stable human-visible name runs
  name-LAST where the platform offers any intermediate identity: produce
  and verify under a content-addressed or staging identity, then bind the
  stable name and re-read it, confirming it resolves to the verified
  content. EVERY stable-name bind is non-clobbering — the final alias
  bind after staging just as much as a direct put: use the platform's
  create-if-absent / compare-and-swap / lock primitive where one exists
  (a plain overwriting bind destroys a concurrent or pre-existing foreign
  binding before any re-read can see it, and the post-bind digest then
  matches YOUR content while someone else's binding was destroyed). Where
  the stable name is the ONLY handle (a bare `put(name, content)` store,
  a registry's `name@version`), verify the artifact locally to a recorded
  digest first, then bind under the same discipline. With no such
  primitive on the bind path, a read-then-bind still overwrites whatever
  lands in the read-bind window — so proceed only under an established
  exclusive-writer or quiescence guarantee for that name (a registry only
  this task publishes to, a maintenance window); no primitive and no such
  guarantee → fail closed and report, or obtain explicit authorization for
  a labelled best-effort overwrite that names this exact risk. A name
  found holding foreign content is never overwritten. Then
  re-read AUTHORITATIVELY and compare against that digest — an
  eventually-consistent read can return stale bytes, so a non-authoritative
  mismatch is "uncertain", not a verdict. An authoritative mismatch is a
  FAILED PUBLISH to report with the observed digest — re-drive only under
  the same non-clobbering primitive with this task's recorded
  generation/object identity from its own earlier bind, or a durable
  idempotent request outcome; an authoritative "absent" alone, or bytes
  matching this task's prior content alone, licenses NO re-drive — absence
  on a mutable name is non-monotonic (another actor's bind may have come
  and gone), and byte equality does not establish ownership (§3's cleanup
  rule: identical content re-created by another actor is theirs) — either
  alone → report "uncertain", do not re-drive. A name that holds foreign
  content is never overwritten to make the check pass. A name-first write with no post-publish comparison
  never satisfies this; a name bound first with no comparison points
  consumers at an artifact whose verification can still fail.
- **A command that could sever your own control channel needs a recovery path or
  authorization before you run it.** Before an environment-mutating command, ask
  whether it can remove the runtime your own tool-channel rides on (a path/venv
  reset that unhooks your executor, a `restoredefaultpath` that drops an MCP
  server's own packages, a shell that ends your session). If it can and no
  independent path recovers it (a supervisor, a separate control channel, a
  service-level restart), an in-session retry cannot undo it — recovery is an
  external restart of the host or session. Default to avoiding that class; run it
  only under explicit user authorization that accepts the restart cost. Unlike
  destroyed data (restorable from a backup), what is risked here is your ability
  to act at all. (`unprobed` — see Provenance.)
- **A sync with delete semantics is a destructive action with its own traps**
  (`rsync --delete`, `rclone sync`): it is a MIRROR, not a backup — run after
  source-side destruction, it propagates the destruction to the destination.
  Before running: confirm the destination is the live mount — `ls` is not
  enough (an unmounted ordinary directory lists fine); check the mountpoint
  (`mountpoint -q`, `findmnt` — their exit status is the answer) or the
  device (`df` exits 0 on ANY existing path, so never gate on its exit code —
  read its output and confirm the reported device is the expected volume,
  not the system disk) or a sentinel file that
  exists only on the mounted volume (an auto-`mkdir -p` in the script otherwise
  masks an unmounted cloud drive and silently mirrors into a dead local
  directory), and dry-run first — in a non-versioned
  location, dry-run via a COPY of the script (a forgotten `-n` left in the
  original silently kills every future run).
  ❌ "it's just a backup script, run it."
- **An env var defined only in an interactive rc file is not loaded in a
  non-interactive shell** (`unprobed` — contributor incident as shape; see
  Provenance). `~/.bashrc`, `~/.zshrc`, and their equivalents load only for
  an interactive shell — a cron job, a launchd job, a hook, or a plain
  `sh -c`/`zsh -c` invocation never sources them, and unless a parent that
  DID load them handed the var down, the automation starts without it:
  `os.environ.get("THE_KEY")` returns `None` there and an unguarded shell
  `$THE_KEY` expands to empty (the bracket form raises KeyError; `set -u`
  fails loud). zsh has
  a non-interactive startup file (`~/.zshenv`) to move it to; bash has no
  default equivalent (only `$BASH_ENV`, itself opt-in) — where the shell
  offers no such file, put the var in the automation's own declared
  environment instead. Before trusting that a var is set where automation
  will actually run, read it back from that exact invocation shape, not
  from an interactive terminal.
  ❌ "exported the key to `~/.zshrc`, it works in my terminal, ship it" — a
  cron job invoking the same script gets an unset variable.
- **An append-style "run this once per credential" instruction is wrong for
  an env-var assignment line** (`unprobed` — contributor incident as shape;
  see Provenance). `KEY=a` followed by `KEY=b` appended below it leaves only
  the shell's last assignment live; the rest are silently discarded, with no
  error at write time or read time. Collect every value first and write the
  var exactly once, in the form its consumer expects (a serialized list, or
  distinct per-credential names) — never let the shell silently pick one;
  where values already landed as repeated assignments, resolve them into
  that form rather than trusting whichever one the shell resolves.
  ❌ "run `printf 'export KEY=%s\n' \"$k\" >> ~/.zshenv` once per key" —
  the file gains N lines, the shell keeps 1.
- When an automated action "does nothing", first log what the action actually
  **resolved to** — which element, file, or target id it acted on — before
  theorizing about internal state. Cheap structural checks precede expensive
  internal ones (five debugging rounds were once spent on framework-state
  theories while the click selector had simply matched a different element).
  The same cheap-before-expensive discipline applies on the input side
  (`unprobed` — private incident as shape; see Provenance): a live probe
  that ran its transition yet shows no failure can be explained as
  silence from an input that never left its staging layer — committed on
  blur, gated behind an apply button, debounced — so before recording an
  integration defect, verify the input actually reached the exercised
  path (read the state code the field feeds, or drive the exact action
  that commits it). Only a delivered-input silence is an integration
  finding; undelivered input is a staging fact, not an integration
  finding; and delivery you cannot establish stays unproven — file
  nothing, name the trace or committing action that would settle it.
- **Before building an element, name the evidence that it earns its place —
  absent that evidence, don't build it.** An abstraction needs ≥2 real consumers
  today (or one plus a non-reuse reason it must exist — a security/isolation
  boundary, an interface the platform requires, a test seam), not one imagined
  future one; an optimization needs a measured baseline,
  not "this could be slow"; a config flag or option needs a named stakeholder who
  wants a different value. "Might need it later" is not evidence — but a user or
  the contract naming the element IS: this gates flexibility you invent, never
  what was asked for. This is the
  plan-time counterpart of §5's over-engineering slop-pattern, which catches it
  only after the code exists. (`unprobed` — see Provenance.)
