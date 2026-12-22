# Delegation Prompt Templates

Copy the template, fill every `{{field}}`, delete nothing except clearly-marked
optional blocks. Each template already embeds the three-part package (goal+why /
acceptance criteria / reporting format) and the reporting contract from
`10-orchestration.md` §3–§4. Executor choice: `10-orchestration.md` §2.

Rules baked into every template; keep them when filling one in:
- The "report failure honestly" line and the edge-case spec.
- Long output → a file, returning its path.
- Subagents do NOT inherit your scratchpad path, env or shell cwd: write literal
  absolute paths into the prompt.
- Deliverable IS a scanner, checker or guard → the criteria MUST include running it on
  one known-positive and one known-negative input, with both outputs in the report. The
  usual failure is a scan that never executes. An injected failure must be REACHABLE (a
  failing line after `exit` reports green).

---

## T1 — SEARCH / codebase exploration
Executor: Agent `Explore`, model sonnet (haiku if single-fact).

```
GOAL: Find {{what — e.g. "every place user-facing currency amounts are formatted"}}.
WHY: {{decision this feeds — e.g. "we will change rounding; I need the blast radius"}}.

SCOPE: Search under {{paths}}. Also check {{naming variants / synonyms / conventions
to try — e.g. "format, fmt, toFixed, Intl.NumberFormat"}}. Breadth: {{"medium" |
"very thorough — multiple locations and naming conventions"}}.

ACCEPTANCE CRITERIA:
- Every match listed as file:line + one-line description of what happens there.
- Explicitly state which directories/patterns you searched and which you did NOT.
- Distinguish definite matches from possible ones.

REPORT FORMAT: A list of file:line entries grouped by {{grouping}}, then a 3-line
summary (count, clusters, surprises). No file contents. If >30 matches, write the
full list to {{scratch path}} and return the path + the summary.
If you find nothing, say "nothing found" and list what you tried — do not pad.
```

## T2 — IMPLEMENTATION (spec'd)
Executor: per the routing map (`10-orchestration.md` §2).

```
GOAL: Implement {{feature/fix}} in {{files/module}}.
WHY: {{user-visible reason}}.

SPEC:
- Before your first edit: git status --porcelain. If it lists paths, copy those that
  exist to {{baseline dir, outside the repo}} keeping relative paths (rsync -aR), and say
  so in the report.
- Behavior: {{exact input → output pairs, at least 2 normal cases}}.
- EDGE BEHAVIOR (mandatory, be explicit): empty input → {{...}}; zero → {{...}};
  negative → {{...}}; null/undefined/NaN → {{...}}; oversized → {{...}}.
- Do NOT touch: {{files/behaviors out of bounds}}.
- Match existing conventions in {{reference file}}.

ACCEPTANCE CRITERIA:
- {{test command, e.g. "pytest tests/x_test.py"}} exits 0.
- New behavior covered by tests that FAIL without the change (state which test).
- No changes outside {{allowed paths}} (verify with git diff --stat, or against
  {{baseline dir}} if you filled it).

REPORT FORMAT: files changed (paths only) + git diff --stat output + test command
with exit status + any criterion NOT met, stated plainly. Do not claim success you
did not observe: a truthful "blocked because X" is a good report; a fabricated
"all tests pass" is the worst possible report.
```
Dispatcher note: YOU then rerun the test command yourself and read the diff before
accepting (R0). Then fresh-context review (T5) for anything non-trivial.

## T3 — REFACTORING
Executor: Agent `general-purpose` opus (convention judgment) or codex (mechanical,
pattern proven first). Parallel agents ONLY on disjoint files.

```
GOAL: Refactor {{what}} from {{current shape}} to {{target shape}}.
WHY: {{pain it removes}}.

BEHAVIOR CONTRACT: zero observable behavior change. The proof is {{test suite /
golden output file / before-after command outputs to diff}}.
WORKED EXAMPLE: {{one instance already converted, shown before→after — mandatory
for batch refactors; do the first one yourself}}.

ACCEPTANCE CRITERIA:
- {{proof command}} identical/green before and after.
- All {{N}} instances converted; list any instance you judged different and
  SKIPPED, with reason (skip-with-reason beats forced conversion).
- git diff contains only the refactor pattern — no drive-by edits, no comment or
  formatting churn outside converted lines.

REPORT FORMAT: instance list (file:line → done/skipped+reason), proof-command
output summary (exit status + counts), git diff --stat. Full diff to a file if
>30 lines; return the path.
```
Dispatcher note: after the batch returns, spot-check ~20% of instances (minimum 2,
chosen at random) plus every instance flagged skipped/unusual — expected-before-
actual on each. Any spot-check failure → verify 100% of the batch.

## T4 — RESEARCH (web/docs)
Executor: Agent `general-purpose` sonnet.

```
GOAL: Answer: {{specific question(s) — numbered}}.
WHY: {{decision this feeds}} — so prioritize {{what matters: recency / official
sources / real-world reports}}.

ACCEPTANCE CRITERIA:
- Each numbered question gets a direct answer, or "not determinable" with what
  was tried.
- Every factual claim has a source URL and a date.
- Each claim tagged with confidence: [confirmed — 2+ independent sources] /
  [single-source] / [inference].
- Prefer official docs > maintainer statements > blog posts > forums. Note when
  sources CONFLICT rather than averaging them.

REPORT FORMAT: per question — answer (≤3 sentences), then sources. Then one
"caveats" block: what's stale, what conflicts, what you'd verify by running code.
Anything long (comparison tables, quotes) → file, return path.
Do not fill gaps with your own knowledge silently — training-data claims get
tagged [inference] like any other unverified claim.
```

## T5 — REVIEW / acceptance verification
Executor: a FRESH `general-purpose` agent that did not do the work, explicit `model:`:
sonnet for briefed scope; for miss-is-costly surfaces the audit row of
`10-orchestration.md` §2. Give it the spec and WHERE the work is, never the producer's
claims. A reviewer from another model family → load the `cross-model-review` skill first;
it owns the packet, verdict and merge gate.

```
ROLE: Independent acceptance reviewer. The work is at {{paths/diff/branch}}.
The spec it must satisfy is below. You did not write this; assume nothing.
REVIEW ONLY: do not change the reviewed work by any means: no edits, no shell command
that alters it, no other tool or agent used to alter it. Reading and running checks are
fine. Report fixes; do not apply them.
If a test or build writes files, run it in a disposable copy under {{scratch path}}. If
that is not possible, report the check as not run.

SPEC + ACCEPTANCE CRITERIA: {{paste the original dispatch criteria verbatim}}.

REAL INPUT DISTRIBUTION: {{what the work actually receives in production: shapes, the
weird-but-common cases, volumes. If unknown, say so; do not invent one}}.

METHOD (follow exactly, in this order):
1. For each criterion, WRITE DOWN the input and the output you EXPECT if the work
   is correct — before looking at the actual code/output.
2. Then check actual against expected. Run {{test/build/run commands}} yourself;
   do not trust reported results.
3. Probe edges NOT in the criteria: empty/zero/negative/huge/malformed input,
   concurrent/repeated calls — whichever apply.
4. Check the diff for out-of-scope changes (git diff --stat vs allowed paths).
   Exclude only edits already in {{baseline dir, or "none"}}; with none, report them as
   unattributed, don't excuse them.

REPORT FORMAT: verdict first — ACCEPT / REJECT / ACCEPT-WITH-FIXES. Then findings,
severity-ranked, each as location (file:line) + mechanism (why it's wrong, with
the expected-vs-actual you observed) + suggested fix. Then: criteria checklist
with pass/fail each. "No findings" requires listing what you executed and probed —
an empty report with no evidence of work is a REJECT of the review itself.
```

---

## Dispatch checklist (30 seconds, every time)
- [ ] All {{fields}} filled — no template braces left.
- [ ] Edge behavior specced (T2), proof of no behavior change named (T3), or edge-probing required (T5).
- [ ] Every interface/signature/path in the spec was READ from source this
      session (quote file:line), not recalled — an imagined interface is how a
      plausible-but-wrong spec reaches the executor, which then fills the gap.
- [ ] Reporting contract present (conclusions + paths, long output → file).
- [ ] I know exactly what command I will run to verify the result myself.
- [ ] Executor per routing table; escalation state noted if this is a retry
      (attempt #, prior failure trail attached).
- [ ] REVIEW to a CLI: packet shape depends on the executor, and the wrong one looks like
      a useless model. **grok, opencode: STAGE files in `--cwd`** and tell it to read them.
      **codex, agy: INLINE** (`nl -ba`, so lines can be cited) and tell it to make no tool
      calls. ALWAYS retry an empty agy return. Any other: stage, and try
      one throwaway packet first. The brief must describe the delivery actually used.
      A no-tools reviewer cannot do T5's "run" steps: have it mark those checks NOT RUN,
      and run them yourself before accepting.
- [ ] codex packet under ~30KB. Larger ones have failed silently or returned a preamble
      with no findings; the limit varies by version (`workflow_codex_subordinate.md`), so re-probe with
      one oversized packet after a codex upgrade. If
      you split it, each chunk stands alone, ALL are sent, and verdicts are taken jointly.
- [ ] Schema/structured returns: check ENGAGEMENT, not just validity — compare
      `usage.reasoning_tokens` against input size. 43 reasoning tokens on a 15k-token
      input is a non-review that parses perfectly.
