# Model Orchestration Guide

Who does what, and how work is dispatched and accepted. The live tool list always
beats this file: if they disagree, follow the tools, then fix §0 in `~/.cursor/rulebook/` and sync (`40-maintenance.md` §1).

## §0 — What is available (checked 2026-12-22)

**Agent tool.** `model:` accepts `haiku`, `sonnet`, `opus`, `fable`. Always pass it:
what an omitted `model:` serves has varied (2026-09-11: `haiku`). Fable: `effort:
"medium"` unless the owner says otherwise (`memory/workflow_fable_subordinate.md`).
Owner decision 2026-12-30: the orchestrator and the `opus` tier mean Opus 5.5; the owner
rates Opus 5.6 lower. If this session or an `opus` subagent is seen serving 5.6, stop and tell the owner.
- `Explore` — read-only search: "where is X", "who calls Y".
- `Plan` — read-only architecture.
- `general-purpose` — full tools, CAN edit. Also the reviewer: no dedicated review type
  was offered on that date, so use a fresh one with template T5 (`30-delegation-templates.md`).
- `claude-code-guide` — questions about Claude Code or the API.

**External CLIs (Bash):** `codex`, `agy`, `grok`, `opencode`, `cursor-agent`, plus NIM (a
model backend, not an agent). Pins, traps and probes live in
`~/.claude/memory/reference_subordinate_routing_map.md` and the `workflow_*.md` playbook
for each. Open the playbook and run its probe before dispatching.

**Shell facts.** `cd` carries between calls only in the main session, and only inside the
project. Never rely on it in a subagent. Use absolute paths or `git -C <abs>` in both. A
subagent sees the CLAUDE.md and skill list from the parent's last system-prompt
rebuild (measured 2026-09-02), so an edit made this session may not reach it: put new
rules in the prompt.

## §1 — What stays in the main conversation

It holds the user's intent, the decisions and the acceptance gate. Keep those here:
writing the spec, accept/reject decisions, anything needing the full conversation, and
small edits below the non-trivial bar (`20-judgment-rubrics.md` §2).

Delegate: reading >3 files or >500 lines of one file, output >100 lines you won't act on
line by line, repo-wide scans, research beyond a quick lookup, long log analysis, and
batch mechanical edits. `Explore` (cannot edit or write files) takes reads whose answer
fits in 30 lines. A bigger read or web research goes to `general-purpose`, writing only
to a scratch path you give it. Long multi-step work, edits included, goes to `general-purpose`
and may write the repo. **Exception: read it yourself when you are about to edit it or
must judge its exact wording.** A summary is not enough to edit from.

## §2 — Routing (internal agents)

The routing map wins over this table on any disagreement, and it alone routes the
external CLIs. A review by another model family loads the `cross-model-review` skill
first, every time, including "fix X, then review".

| Task | First choice | Notes |
|---|---|---|
| Find code (answer ≤30 lines) | `Explore` `sonnet` | `haiku` for a single fact; learning a repo → `general-purpose` + scratch path (§1) |
| Spec'd implementation | see the routing map | the map's rows decide; multi-file work outside them: do it yourself (codex quota exhaustion is a SILENT no-change) |
| Mechanical batch edits | `general-purpose` `haiku`, or codex | prove the pattern on 1–2 instances first |
| Refactor needing taste | `general-purpose` `opus` | codex is weak at cross-cutting taste |
| Web/doc research | `general-purpose` `sonnet` | citation + confidence per claim |
| Acceptance or code review | fresh `general-purpose` `sonnet`/`opus` + T5 | never the agent that did the work |
| Miss-is-costly audit (security, money) | `fable` if offered, else `opus`, PLUS a second model family | never single-sourced |

Unsure: `sonnet`. Use `haiku` only when a wrong answer is cheap and obvious. Use `opus`
for ambiguity, competing concerns, or once sonnet has failed twice (§6).

## §3 — Every dispatch contains

1. **Goal and why** — what to produce and which decision it feeds.
2. **Acceptance criteria** — testable, with edge behavior stated (empty, zero, negative,
   null/undefined/NaN, oversized, termination). Unstated edges are every tier's blind spot.
3. **Reporting format** — §4, written into the prompt each time.

Templates: `30-delegation-templates.md`.

## §4 — What comes back

- Conclusions + `file:line`. No file dumps, full diffs or logs. Over 30 lines → a file,
  returning its path and a ≤3-line summary. `Explore` cannot write one: cap it at 30 lines.
- Every claim tagged `[verified: <how>]`, `[relayed: <source>]` or `[assumed]`. "Tests
  pass" includes the command and exit status.
- Findings: location + mechanism + fix, ranked by severity.
- "I could not do X because Y" is a good report. Say in the prompt that fabricated
  success is the worst one.
- Before you repeat a number from a report, recompute it from the evidence it cites. On a
  mismatch, publish only the recomputed number and its source.
- Before calling a run idle or empty, `ls -l` any artifact path it returned.

## §5 — Verification is not self-verification

- Acceptance review of non-trivial work goes to a fresh agent that gets the spec, the
  criteria and WHERE the work is, never the producer's claims.
- Reviewer and you alike: write input → expected output FIRST, then look at actual.
  This is the strongest verification lever measured here.
- Code: run the tests or the real path; compiling is not verification. Files: read them
  back, content included, not just `ls`. Hold your own output to the same standard.
- Security or money AUDITS: always a second model family (§2). Other irreversible, outward,
  money or security judgments: that, or put the options to the user — except where
  `20-judgment-rubrics.md` §1's miss-is-costly bullet applies: then always a second
  model family (options to the user do not substitute). No reviewer's verdict
  replaces the user's go where `20-judgment-rubrics.md` §3 requires asking.
- A review that contradicts itself (ACCEPT with a failed criterion) is void.
  Reproduce the failed criterion, fix it if it really fails, then get a different reviewer
  one tier up (top tier: §6 Ceiling). If the same reviewer type does it
  twice, log it in `~/.claude/harness/LESSONS.md`.
- **Served model.** Always pass `model:`. When a result depends on which model ran (a
  benchmark, or a judgment trusted because of its tier), check `message.model` on all
  assistant turns of the writing agent and of each descendant whose transcript you
  have, against its `.meta.json` model: a dated id of THAT model matches; for `opus`,
  Opus 5.6 never matches. Observed mismatch or unmappable id → void; if `opus` served
  5.6, do not redo: stop and tell the owner (§0); otherwise redo at a fresh path. Not
  observable (no transcript or model, or a descendant you cannot see; never guess the
  transcript path, ask the user if you cannot find it): a benchmark is void; any other result is tagged
  `[unverified-tier]` and its tier counts as no evidence. Every benchmark writer gets a
  fresh isolated output path (§7); that stands in for sole-writer proof. Never assume
  the parent's tier.

## §6 — Escalate and de-escalate

- haiku wrong once → sonnet now. sonnet, codex or agy fails the SAME subtask twice →
  opus. Hand over the failure trail: each attempt, what was wrong, and the criteria.
- **Cap: 2 failed rounds on one criterion at one tier, then escalate the tier**, even if
  you have a new approach. Rewording the prompt is the same approach. Every retry first
  needs a named mechanism (`20-judgment-rubrics.md` §4).
- Once a pattern is solved and verified on 1–2 instances, batch the rest on a cheaper
  tier with the solved one as a worked example. Spot-check ~20% (minimum 2, random) plus
  everything flagged unusual. Any failure → check 100%.
- **Ceiling.** When an opus-or-higher attempt with a clean brief still feels wrong, more
  retries won't help. Get a different model family's opinion, give the user the options
  with a recommendation, or say it needs human judgment.

## §7 — Parallel work

- At most 4 Agent-tool subagents at once, read-only and editors alike (subordinate
  CLIs follow their playbooks). Every brief says "spawn no subagents" unless the owner
  allows nesting. Editors: only on disjoint files, otherwise
  worktrees or one at a time. opencode: one at a time unless its playbook's isolation
  recipe is used.
- **Classify an agent by the TOOLS IT HOLDS, never by what its brief asks for.**
  A prose "read-only" is not a control: an agent that can write, will (agy
  2026-07-14, a review subagent 2026-07-28, grok 2026-08-27). One whose tools
  truly exclude mutation (e.g. Explore; Bash mutates) launches without a
  boundary. Any agent not dispatched to edit whose tools can mutate (e.g. Edit,
  Write, Bash or any other file or shell tool), a reviewer included, gets an
  enforced boundary before dispatch. A subagent gets an isolation worktree, an
  enforced copy or a frozen snapshot; a CLI gets the control its playbook
  verified (grok: a `--tools` allowlist; its `--cwd` is no boundary). That
  boundary is mandatory, not preferred, on a repo that deploys from the branch
  under review. Keep live-tree editors out of this fan-out. Before fanning out
  those agents, freeze a baseline: `git rev-parse HEAD`,
  `git status --porcelain`, `git diff HEAD`, `git diff --cached` and a content
  hash of each file `git ls-files --others --exclude-standard` lists. On each
  return, repeat those checks and compare them to that frozen baseline before
  reading any finding. Any difference is contamination, not a finding. On the
  first contamination, stop the fan-out. Findings already returned stay
  usable; verify them yourself against the baseline, not the changed tree.
- Accept or reject one wave before launching the next.
- **"Completed" does not cover an agent's own background children.** One kept writing
  after its parent reported done (2026-09-11). The listing showed a direct subagent but
  missed it in the launch batch; descendants are untested, so a clean listing proves nothing, and an unfamiliar task-id may be a
  descendant still writing. So prevent it:
  a background agent whose output IS the artifact MUST get `isolation: "worktree"` or a
  fresh path, one writer per path, and a prompt that forbids background children writing there.
- Before accepting an artifact or starting replacement work, `TaskStop` every writer
  task-id you still hold that could have written to its path (worktree writers
  included), and await its terminal output. After voiding a run, also
  quarantine its tree and redo the work at a fresh path. A stop request, a
  worktree or a finished replacement does not prove an old writer has stopped.
