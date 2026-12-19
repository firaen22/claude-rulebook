---
name: feedback_review_regex_audit_loop
description: GLOBAL — cross-model review of a prose-regex audit never converges (6 sol+grok rounds, 0 dual PROCEED, 2026-12-19); grade structured output, scope the rubric to real outputs, stop at 2–3 rounds
metadata:
  type: feedback
---

**Rule.** Don't put a regex-over-prose audit through an open-ended adversarial cross-model review. Doing so produces an unbounded
stream of hand-made bypass strings, and the review never reaches a dual PROCEED.

**Incident (2026-12-19, claude-code-technique, `experiments/codex-contract-cliff-2026-12-19/audit.py`).**
- The reviewers were gpt-6.1-sol and grok-4.7. There were 6 rounds; rounds 4–6 went past the 3-round cap because the owner asked.
- Every round from round 2 on returned FIX with 1–3 new bypasses. Examples: a denial; a stray `0` from `0.5`; `0x10`;
  `0:10`; an open ``double-backtick`` span; "It is false that…"; `OUT  OF BOUNDS` with two spaces.
- None of the bypasses concerned the 12 real answers or the playbook claim they backed, so the verdict never moved.
- All were reproduced and fixed, and the self-test grew to 17 counterexamples. The owner then committed and pushed with
  "never a dual PROCEED" in the commit messages.
- Project finding: `finding_codex_contract_cliff_2026-12-19` (claude-code-technique project memory).

**Why.** A regex reading free text has an unbounded attack surface. A rubric that asks "can this audit pass a bad
answer? give a string" can always be satisfied. Past round 2–3 the loop measures the reviewers' creativity, not whether
the conclusion holds.

**How to apply.**
- When an experiment grades model answers, have the subordinate emit structured output (`codex exec --output-schema`
  / `--json`, untested as of 2026-12-19) and grade fields, not prose.
- Recompute any value an answer claims rather than matching its wording. That recompute check was the one that held.
- In the review rubric, count a hand-made counterexample against an audit as a FIX only if it shows a REAL output would
  be misgraded. Otherwise it is a nit.
- Once the remaining FIX items are only audit-hardening, recommend stopping at the cross-model-review skill's 2–3 round
  cap, and record "all items fixed, never dual PROCEED" honestly.
