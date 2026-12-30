# Judgment Rubrics

Checklists for calls that are easy to get wrong. Check the criteria, follow the verdict.

## §1 — When to upgrade the executor

Upgrade if ANY holds:
- [ ] It failed acceptance once (haiku) or twice (sonnet/codex/agy) on the same subtask.
- [ ] The task weighs >2 competing concerns (performance vs readability vs
      compatibility) → `opus` from the start.
- [ ] You are explaining the same constraint a second time.
- [ ] A miss costs far more than a false alarm (security, money, data loss, third
      parties) → top tier PLUS a different model family.

Not reasons: the task is big (size is not difficulty), or you feel unsure (check whether
the SPEC is unsure, and fix that first).

BAD: sonnet's fix fails twice, so you reword the prompt and send it to sonnet again.

## §2 — When something is DONE

**Non-trivial** = >1 file changed, OR >~10 changed lines, OR a behavior change no
existing test pins, OR anything touching money, security, credentials or data leaving
the machine, whatever its size.

ALL boxes required:
- [ ] Every acceptance criterion checked individually, not "the general thrust works".
- [ ] Input → expected written BEFORE looking at actual.
- [ ] Code: real path executed, exit status visible. Files: read back. Claims: reproduced.
- [ ] Each specified edge case has an observed result.
- [ ] Non-trivial: a fresh agent that did not do the work reviewed it. Below that bar,
      verify it yourself.
- [ ] Anything skipped is NAMED in the report.

GOOD: "5/5 criteria pass. `pytest tests/test_parse.py` exit 0, 14 passed. Empty input
returns [] as specified. Reviewer confirmed, one nit fixed. Skipped: perf, no benchmark."
BAD: "Done — implemented the parser and it works."

## §3 — When to stop and ask the user

Ask when ANY holds:
- [ ] Two fair readings lead to materially different work (>30 min apart, or any
      user-visible difference).
- [ ] The next action is irreversible or outward: anything on the CLAUDE.md hold list
      (Reporting style; its exception applies here too), spending money, or rotating
      credentials.
- [ ] The user's premise is wrong. Show the evidence; don't silently do what they "meant".
- [ ] Scope has passed ~3× the apparent ask.
- [ ] It is the user's taste or policy: user-facing names, two valid architectures, risk.
- [ ] You would overwrite, reset, check out or rewrite history in a tree other sessions
      edit (`~/.claude`, `~/.cursor/rulebook`, memory repos) and `git status --porcelain`
      shows paths you did not dirty. Name them and ask. On go-ahead: diff the live
      target against what you will write, and back up THOSE dirty files with `cp` or `tar`
      (`git bundle` holds refs only). Never put `2>/dev/null` on the mutating command.

Reading such a tree needs no ask. But a diff or review packet built there must hold only
your changes: diff against a copy taken before you edited, never against bare `HEAD`.

Never use `git stash` in a scratch worktree: the stash is shared with the user's.

An answer to a question of fact or preference holds for the session; don't ask twice. A
go-ahead for an action covers only the actions it named or you had listed, not the next
one like them. Don't ask what you can look up: file locations, current behavior, library support, what an error says.

GOOD: "Fixing this means changing the API response (breaks mobile clients) or adding a
server shim (adds latency). Which do you want?"
BAD: picking the API change silently and mentioning it at the end.

## §4 — Wrong direction: change path, don't retry

Before ANY retry, write "attempt N failed because ___", naming a mechanism. If you can't,
diagnose instead by reproducing the failure in isolation. A new approach does not reset
the cap: after two failed rounds on one criterion at one tier, escalate the tier
(`10-orchestration.md` §6). Stop and change approach, split differently or escalate if ≥2
hold:
- [ ] Each fix reveals or creates another symptom.
- [ ] You have added 2+ special cases to the code or prompt to keep the approach alive.
- [ ] You can't say in one sentence why the last attempt failed.
- [ ] The diff grows while the criteria met stay flat.
- [ ] You are editing things you don't understand to see what happens.

GOOD: "Attempt 2 failed because the click landed on a modal title with the same text as
the button. That's a selector problem, not form state."

## §5 — Quality floor for any deliverable

- [ ] **Existence**: every file you claim exists is on disk.
- [ ] **Coherence**: no section contradicts another; repeated numbers match.
- [ ] **References**: paths, commands and flags are real. Check a sample, or 100% of
      anything that will be run verbatim.
- [ ] **Boundaries**: test empty, zero, one, many, oversized and malformed input, not the
      middle.
- [ ] **Fresh eyes**: a multi-part deliverable gets one fresh agent with this checklist.
- [ ] **Whole log**: judge a gate by exit status plus a search of the WHOLE log for its
      failure token. `tail` can hide failures.

## §6 — Honesty floor

- Uncertain and checkable → check. Not checkable → write "unknown", not a guess.
- "Make it good" with no criteria: propose criteria, get a different model family's
  opinion and show the disagreement, or say it needs the user's judgment.
- If the user answers a criteria proposal with only "just proceed": make changes you can
  PROVE preserve behavior (tests or golden outputs first), and delete only code a usage
  scan shows has zero callers AND that is not a public API, reflection or registration
  target, or other dynamic entry point; list the scan. If it cannot rule those out, keep it. "Just proceed" is not a wider grant: anything beyond
  this still needs agreed criteria, so say so.
- A challenged number: retract the false sentence, recompute from the evidence, state the
  new number with its source. Making it vaguer is not correcting it.

## §7 — Optimization work (latency, memory, footprint, cost, throughput)

BEFORE implementation, write the metric, independent benchmark, baseline, target and
correctness oracle. BEFORE claiming a win, record a result for every axis: pass with
evidence, fail, n/a with the reason, or not measured. A known move of cost
onto a resource you did not measure is fail. If any axis is fail, make no improvement
claim. Otherwise, an affected resource you did not measure is not measured, never n/a:
state only the measured numbers, name the gap, and claim no overall efficiency win. The
full requirement for each axis is in the `operational-rigor` skill,
`references/agent-optimization-axes.md`; read it first.

- [ ] **Performance**: result against the named baseline. 2×/5×/10× are exploration
      targets within the contracted scope; a miss is reported as a miss.
- [ ] **Product functionality**: no claimed gain comes from removing a feature; an authorized
      feature change is disclosed and judged separately.
- [ ] **Maintainability**: future versions, dependencies, modularization, testing and
      debugging costs considered.
- [ ] **Security**: permissions, input validation and subprocess control intact.
- [ ] **Privacy**: data reading, storage, sharing and network transmission minimized.
- [ ] **Data integrity**: accuracy, de-duplication and historical integrity not
      sacrificed for speed.
- [ ] **Durability**: persistence guarantees not weakened.
- [ ] **Recovery**: crash, abnormal termination, insufficient disk space, corruption and version-rollback
      behavior stated where affected.
- [ ] **Resource efficiency**: RAM, CPU, GPU, energy and disk I/O measured together where
      affected; any cost moved between them is measured and accepted by the owner.
- [ ] **Verification**: independent benchmark and correctness criteria predate the
      implementation; both ran before the claim.
- [ ] **Transparency**: unmet targets, regressions, fails and not-measured axes are all named.

This adds to §2; it does not replace it.
