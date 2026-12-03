# reference_pstack_cli_delegation_mdc

Companion rule: route pstack roles through rulebook CLIs except Fable. **Live path:** `~/.cursor/rules/pstack-cli-delegation.mdc` (copy from below; keep YAML frontmatter).

---
description: pstack — own CLIs for every role except Fable (binds pstack-models.mdc)
alwaysApply: true
---
# pstack delegation (companion to ~/.cursor/rules/pstack-models.mdc)

When **arena**, **interrogate**, **swarm**, or **poteto-mode** would spawn Cursor **Task** from a line in `pstack-models.mdc`, use the rulebook CLI instead — **except** values matching `claude-fable-*`, or `inherit-parent` / `auto` (parent chat; omit Task `model`).

Dispatch entrypoint: `python3 ~/.cursor/rulebook/lib/dispatch.py` (playbooks in `~/.cursor/rulebook/memory/workflow_*_subordinate.md`, routing in `reference_subordinate_routing_map.md`). R0: grade on disk; subordinate stdout is not proof.

| Seat label (effort suffix from pstack-models) | Route |
|-----------------------------------------------|--------|
| `gemini-4-neon-*` | **agy** — `dispatch.py agy --model gemini-4-neon-<effort>` (no-tool review preamble when read-only) |
| `grok-4.7-*` | **grok CLI** — `dispatch.py grok --model grok-4.7` (+ isolated HOME/cwd per grok playbook) |
| `gpt-6.1-sol-*`, other `gpt-*-sol-*` | **codex** — `dispatch.py codex --model gpt-6.1-sol` + effort; prefix astra v2 on codex **review** packets per cursor-pack AGENTS §6 |
| `composer-2.5` | **cursor-agent** in the role worktree (`cursor-agent -p --trust --force --model composer-2.5`), not Task — or parent chat when the session already runs Composer |

**Fable (Task only):** any `claude-fable-*` on arena / interrogate / cross-judge → Cursor **Task** with that `model`, readonly when the phase is judge-only.

**Arena Phase B runners:** one parallel delegate per list entry — agy, grok CLI, codex — isolated output dirs per arena skill.

**Arena Phase C cross-judge:** first matching CLI seat in pool order for non-parent vendor; **Fable** seat uses Task when reached. Parent Composer → prefer grok or agy before codex for vendor check; parent grok → agy or codex; parent Claude-family → grok or agy.

**Swarm workers:** grok line → N× grok CLI dispatches, not Task.

**Code playbooks** (`feature, refactoring`, `bug-fix`): composer line → cursor-agent (or parent), not Task.

**judgment and prose:** codex sol at the mapped effort, not Task.

Cross-family ship gates (sol + grok CLI on staged tree) stay separate — pstack synthesis does not replace them.