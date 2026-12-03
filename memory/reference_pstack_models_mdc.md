# reference_pstack_models_mdc

Canonical pstack per-role model map. **Live path:** `~/.cursor/rules/pstack-models.mdc` (copy this file; keep YAML frontmatter).

---
description: pstack per-role model choices (overrides skill defaults)
alwaysApply: true
---
# pstack model configuration. One line per role. Delete a line to fall back to the skill default.
# Execution: non-Fable seats use rulebook CLIs per ~/.cursor/rules/pstack-cli-delegation.mdc (agy / grok / codex / cursor-agent). Only `claude-fable-*` uses Cursor Task `model`.
# `inherit-parent` or `auto` as a value: the role runs on the parent chat model (omit Task `model` and spawn `generalPurpose`). Alias entries in a panel list still count toward its fan-out.
# defaults: 3
# budget: medium (high)
feature, refactoring: composer-2.5
bug-fix: composer-2.5
perf-issue: grok-4.7-high
hillclimb: grok-4.7-high
judgment and prose: gpt-6.1-sol-medium
arena runners: gemini-4-neon-high, grok-4.7-high, gpt-6.1-sol-medium
arena cross-judge pool: gpt-6.1-sol-medium, claude-fable-5-2-medium
swarm workers: grok-4.7-high
interrogate reviewers: gemini-4-neon-high, grok-4.7-high, gpt-6.1-sol-medium