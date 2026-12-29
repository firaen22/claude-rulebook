# operational-rigor · references: git baseline, staging, outgoing-patch audit, stale branches, worktrees

**Load this file when** you will commit, push, merge, clean up branches, or work in a linked worktree.

Full text of rules whose short form is in `../SKILL.md`, moved verbatim on
2026-12-29. If the two disagree, this file wins; report the conflict.
"§N" with no skill name means section N of `../SKILL.md`. "Above", "below" and
"this section" refer to the pre-split order, so the rule named may now sit in a
sibling file: search this skill's own folder (not your working directory) for the rule name. `references/...`
paths are relative to the skill folder. "Provenance" is `provenance.md`.

## From §2

- **First move on a live repo: baseline before you mutate.** Capture the
  starting state (`git status` + run the safe checks) and attribute every red to
  pre-existing-vs-your-change — never assume a clean baseline, and confirm intent
  before "restoring" a dirty tree (a deletion may be the user's deliberate
  migration). That attribution then binds how you COMMIT, not just how you
  read the tree: with pre-existing changes present that you did not author,
  stage by explicit pathspec — `git add -- <path>` for the files you
  touched (the `--` keeps a pathological filename from parsing as an
  option) —
  never a stage-everything form (`git add -A`/`--all`/`-u`/`--update`/`.`,
  `git commit -a`/`--all`), which sweeps that
  unreviewed state into your
  commit and publishes edits you have never read under your message. A
  touched file can itself carry hunks you did not author — or your own
  from another task — and the pathspec
  cannot see inside a file: on any tree whose changes exceed this
  commit's intent, read the staged diff
  (`git diff --staged`) before every commit and commit only when it
  contains solely the changes this commit
  intends. Unstage what YOU staged beyond that and leave it in the working
  tree; an index the baseline already carried staged is the user's
  arrangement — stop and surface it rather than unstaging their work or
  committing over it (stashing or committing foreign changes is likewise
  its own act, needing its own authorization). Only on a
  tree whose every change is yours and belongs in this commit is `-A`
  fine — any other state stages by pathspec; the baseline is what tells
  you which case you are in, so a baseline read and not applied at commit
  time was wasted. Verify before pushing: read every outgoing commit's
  patch, measured against the real push destination (`@{push}` where it
  resolves; `@{u}` only if it provably names the same destination; an
  explicit refspec or a new branch means resolving the destination — or
  the fork base — yourself; refresh it from the remote first — a
  tracking ref names the address, not its freshness, and a stale one
  omits commits the push will actually carry) and with merge
  diffs shown — e.g. `git log -p --diff-merges=first-parent
  <dest>..<source>`, where `<source>` is the ref the push actually
  sends (`HEAD` only when it is the refspec's source) —
  `git show HEAD` covers only the tip, and
  `--stat` alone lists files, not foreign
  hunks; confirm only changes you meant to make. This recipe audits what
  a fast-forward push ADDS — a non-fast-forward push deletes remote
  history and is a destructive action under this section's own gates,
  not covered here
  (`unprobed` — see Provenance). Then check you
  are not building on already-merged work — an orientation check that
  binds to the tip you BASELINED: run it before your first commit moves
  HEAD, or run it against the recorded starting tip: if that starting
  tip is an ancestor of the upstream default (often origin/main —
  `git merge-base --is-ancestor <baseline-tip> origin/main` succeeds,
  where `<baseline-tip>` is HEAD only pre-mutation), its unique work is
  already merged and continuing on it can silently revert merged work; the tell
  is your tree lacking a feature you know shipped. Being merely *behind* the
  default is normal for a feature branch — don't "fix" it by auto-merging or
  rebasing; if the task needs the latest base, disclose and update deliberately.
  Leftover branches, prunable worktrees, and closed do-not-merge PRs are usually
  **residue, not in-progress work** — verify against the project's history before
  adopting-and-finishing or cleaning them (cleanup mutates the user's workspace);
  note that squash merges defeat BOTH `git branch --merged` and `git cherry`
  (a multi-commit branch's per-commit patch-ids don't match the single squash
  commit) — the authoritative signal is the merged-PR/merge record; for a
  content check, compare the tips directly with a **two-dot**
  `git diff <base> <branch> -- <touched paths>` (empty ⇒ the base already
  carries the branch's net changes; non-empty is INCONCLUSIVE — the base may
  simply have moved on — so it never justifies re-applying the branch), NOT
  a three-dot `...` diff, which
  measures from the merge-base and still shows the work as unlanded — and
  never per-commit patch equivalence. A non-empty two-dot diff can still
  be READ — but never as a merge preview: a three-way merge applies the
  branch's changes from the MERGE-BASE, so base-side work the branch
  never touched survives the merge even though the two-dot shows it as
  deletions. Survives is not untouched — a branch-side rename of an
  enclosing directory still relocates such a file or conflicts on it.
  Those deletions materialize under `git reset --hard <branch>`, a
  DELETION-AWARE sync of the tip tree (`rsync --delete`; a plain
  recursive copy leaves base-only files in place), or piping the two-dot
  diff itself into `git apply` — which is why non-empty never justifies
  re-applying. They do NOT materialize under
  `git format-patch --stdout $(git merge-base <base> <branch>)..<branch>
  | git am` onto the base, which replays the branch's own commits and
  leaves base-only files alone (that pipeline is the runnable form:
  bare `format-patch` writes `*.patch` into cwd and bare `git am` then
  waits on stdin). Match the read to the action: a real merge preview is
  `git merge-tree --write-tree <base> <branch>`. Read its EXIT STATUS
  first — 0 clean, 1 conflicted, anything else an error whose output is
  unspecified (it refuses unrelated histories outright). On 0 and 1 its
  first stdout line is the OID of the merged tree, written either way,
  with conflicted-file info following on 1. Diff that OID against the
  base to read the merge's net change. `git diff
  $(git merge-base <base> <branch>) <branch>` is the branch's
  CONTRIBUTION,
  not the merge result — where a merge-base exists it is the same
  computation as the three-dot form rejected above, but only the
  longhand degrades: on unrelated histories `git merge-base` prints
  nothing, the substitution empties, and the command silently becomes a
  working-tree diff, which `<base>...<branch>` never does. What deleting
  the branch would lose is its unlanded work, and the two-dot ADDITION
  side does not measure it: once the base has moved on, that side also
  carries the branch's older copy of base-side edits, which deleting the
  branch does not lose — inconclusive for the same tip-to-tip reason as
  the deletion side. Use two COMPLEMENTARY reads instead, never as
  equivalents: `git log <base>..<branch>` enumerates the branch's unique
  COMMITS, and `git diff <base>...<branch>` shows its net CONTENT since
  the merge-base. They diverge — a commit plus its revert leaves the log
  non-empty and the three-dot diff empty. Mind the dots on the log: the
  two-dot `<base>..<branch>` (or `^<base> <branch>`) is the one you
  want; `git log <base>...<branch>` is the SYMMETRIC difference and
  lists base-side commits too, recreating the very over-report this
  paragraph exists to stop (the materialization set, the merge-tree
  preview and the merge-base longhand were verified against fixtures
  2026-08-28, the addition-side over-report and the complementary-read
  divergence against fixtures 2026-08-29; the squash and empty-two-dot
  claims above and the
  incident shape stay `unprobed` — contributor incident; see
  Provenance).
- **A torn-down worktree can make git act on the ENCLOSING repo instead
  of failing** (prune, repair, and the `--show-toplevel` rebind case
  verified against fixtures 2026-08-28; the incident shape stays
  `unprobed` — contributor incident; see Provenance). Teardown normally
  fails LOUDLY, in one of two ways: delete the worktree directory while
  it is still your cwd and git dies with "Unable to read current working
  directory" before it looks for a repository at all; delete only the
  `.git` pointer somewhere OUTSIDE the main checkout and the walk-up
  finds nothing, so it dies with "not a git repository". `git worktree
  prune` does not
  create the silent case below, but it does CLOSE the exit from it: it
  drops the admin entry of any UNLOCKED worktree whose `.git` pointer
  file is missing — its directory still fully present or not ("gitdir
  file points to non-existent location"); `git worktree lock` is what
  holds an entry through a prune. A bare `git worktree repair` run from
  the main checkout rewrites the missing pointer from that admin entry,
  so the exit works only until prune removes the entry; the
  `repair <path>` form also restores it but exits 1 with an `error:`
  line, so its status reads as a failure it is not. The
  silent case is narrower and worse: the worktree's `.git` pointer file
  is gone while its directory path still resolves INSIDE the main
  checkout's tree — git resolves its repository by walking up from cwd,
  so the walk-up lands on the main checkout and every subsequent git
  command silently rebinds to it: its branch, its index, its
  uncommitted files, possibly another session's work in progress. The
  staged-diff and outgoing-patch reads above audit WHAT a commit or
  push carries; this failure changes WHERE they act, through no action
  of yours — and the dangerous case is precisely the one you did not
  notice. So the trigger is positional, not observational: from any
  long-lived session working in a linked worktree that cleanup could
  have touched, before the first commit, push, or PR after a merge or
  cleanup event, re-verify identity. Decide it on `git rev-parse
  --show-toplevel` COMPARED against the worktree path you expect: it
  does not error in this failure, it succeeds and prints the enclosing
  checkout, so reading it without comparing proves nothing. And a
  rebound checkout can be sitting on the very branch name you expect,
  so `--abbrev-ref HEAD` alone can false-pass.
  ❌ a create-PR command issued from a session's own already-torn-down
  worktree directory would have acted on the main checkout — wrong
  tree, wrong branch — under this session's name; the staged-diff read
  above would have flagged the sibling session's dirty files, but only
  the identity check caught the wrong DESTINATION, before the commit
  rather than after.
