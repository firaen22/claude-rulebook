# operational-rigor · references: data-path integrity, degraded fallbacks, external schemas

**Load this file when** you handle missing, conflicting or unmatched values, add a fallback, or parse data whose shape you have not sampled.

Full text of rules whose short form is in `../SKILL.md`, moved verbatim on
2026-12-29. If the two disagree, this file wins; report the conflict.
"§N" with no skill name means section N of `../SKILL.md`. "Above", "below" and
"this section" refer to the pre-split order, so the rule named may now sit in a
sibling file: search this skill's own folder (not your working directory) for the rule name. `references/...`
paths are relative to the skill folder. "Provenance" is `provenance.md`.

## From §4

- **Data-path integrity — fail loud on *unspecified* ambiguity, never emit a
  silently-wrong value.** Honor an explicit, documented contract (a declared
  default, precedence, or freshness window); what is forbidden is *silently*
  inventing one. When the value is unavailable and no contract covers it, stop,
  blank, or block loudly — don't substitute:
  - a missing input is not silently `0`/default (carry the unknown through, and
    an estimate stays labelled estimated, not exact);
  - conflicting values fail fast or apply a *declared* precedence, never
    insertion order;
  - an unmatched record is surfaced, not silently dropped;
  - an unreadable/unknown reading is not a positive verdict — fail closed; never
    infer "fresh/healthy/present/safe" from inability to check.
  - ✅ blank / `—` when genuinely unknown. ❌ "null rate → show 0% so the chart
    still renders."
- **Never ship a *silent* degraded fallback; a sanctioned degraded mode
  announces its degradation.** When a full-quality path is unavailable, a
  graceful fallback is legitimate only if it labels what was reduced (coverage,
  freshness, source) so a downstream reader cannot mistake it for the full
  result — and where the reduction lowers how much the value can be trusted, its
  confidence is downgraded too (a narrowed-but-exact result keeps its confidence;
  an estimated one does not). A fallback that silently substitutes and reads as
  complete is fallback-rot (the external-systems dead leg), not resilience. This
  is the sanctioned counterpart to the fail-loud rule above: fail loud, or
  degrade *visibly* — never degrade silently. (`unprobed` — see Provenance.)
- **A clue about external data is a map, not a schema.** A field shape learned
  from docs, a blog, another repo's code, or memory tells you where to look,
  never what is there — sample the real shape on a real instance before writing a
  parser/adapter (the failure is a mis-imagined storage format, not merely a
  wrong path). A third-party field's NAME is not its contract: verify its
  semantics on real output before branching, and keep enough evidence to
  re-derive a value you compute from it — a redacted or protected sample, not raw
  third-party values by default (they may carry secrets/PII; security-architect
  minimize-by-type).
