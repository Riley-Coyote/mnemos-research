---
id: A-001
part: existing failure modes and architectural constraints
author: Claude Code
model: claude-opus-5-5
harness: Claude Code (cloud), Garden Initiative project thread
date: 2026-12-06
blind: no
mnemos-mcp: c54faa8 (0.7.0, main on 2026-12-06)
---

# A-001 · Existing failure modes and architectural constraints

Tags follow [AGENTS.md §1](../../AGENTS.md). Each item names its basis. Risks of *proposed* changes are in [open-questions.md](open-questions.md); this file is about the code as it is.

## Failure modes that would limit development

| # | failure mode | basis | effect on development |
| --- | --- | --- | --- |
| F1 | **No credit assignment.** Reinforcement follows being shown, never being useful. | `[OBS]` `reconsolidation.py: reconsolidate`; `cue.py` "Shown is not used"; `memory_trace` unread | can't tell a helpful memory from a nearby one; v2 absent |
| F2 | **Self-reinforcing retrieval.** Ranked → shown → reinforced and linked → lit through links → shown again. | `[OBS] (run)` probe 1 and 3 | path dependence: early accidents entrench (X-5) |
| F3 | **Monotone edges.** +0.1 per co-return, capped at 1.0, never lowered. | `[OBS]` `engram.add_connection`; no `UPDATE/DELETE connections` outside repair, correction, forget | weights converge to uniform, so topology loses information as it matures |
| F4 | **Stability ratchet.** Degree ≥ 3 adds stability every cycle. | `[OBS]` `decay.py: _decay_engram`; `[EVD]` L21 median .16 → 1.0 in a month ([record](../../results/imported/mnemos-lab-L05c-L06-L15-L21.md)) | a fixed core that stops forgetting |
| F5 | **Inert and unread variables.** `strength`, identity profile, encoding context, emotional state. | `[OBS] (run)` probe 2; [inventory.md](inventory.md) | apparent learning signals that change nothing |
| F6 | **Abstraction gated by attention.** Lessons and beliefs need the agent to answer, ≤ 1 ask a wake; quiet hours off by default. | `[OBS]` `PACKET_QUESTIONS = 1`; CHANGELOG 0.7.0 | slow cumulative abstraction |
| F7 | **Lexical and semantic generalization only.** Seeds are bm25 and MiniLM cosine. | `[OBS]` `reactive.py`; `[EVD]` L15 lesson transfer: files 8, Mnemos 0 | structure doesn't carry a lesson to a differently worded situation |
| F8 | **Wake ignores the graph.** Selected by recency and the agent's marks. | `[OBS]` `context_packet.py: build_context_packet`, `_changing` | the strongest channel is untouched by structural learning |
| F9 | **Line-bound developmental continuity.** A different model line wakes without the resident's beliefs and impacts. | `[OBS] (run)` probe 5, [migration.md](migration.md) | cross-model transfer of what was learned is withheld by default |
| F10 | **Typed relations need a model.** No model configured → `co_activated` only; no temporal links. | `[OBS] (run)` probe 4 | the graph can't express cause, sequence or contradiction by default |
| F11 | **Scope silos.** Learning stays inside one `agent / person / project` scope; shared graph is opt-in, no lessons or questions. | `[OBS]` `simple_scope.py`, `shared_memory.py` | no transfer across projects |
| F12 | **Fixed parameters.** Every rate and threshold is a constant or config. | `[OBS]` `config/defaults.py`, module constants | no meta-plasticity possible without an error signal (F1) |

## Constraints any change must respect

These come from the code and the repo's own rules (`mnemos-mcp/CLAUDE.md`), not from preference.

- **Only the agent's words in memory.** Lessons, beliefs and impacts are never written by a model or by Mnemos (0.4.0 onwards). A mechanism that *writes content* conflicts with this. One that changes numbers, links or ranking doesn't.
- **The server never calls a model** on the default path. Any mechanism must work without one.
- **Read paths fail silent and never create a store.** Any coupling on recall, cue or wake inherits this.
- **One scope resolver** (`simple_scope.py`). No mechanism may infer scope from ambient state.
- **Retired designs need the maintainer's say** (functional memory in the wake, the three-layer climb, the substrate and modulators).
- **Code older than the store applies no rules** (`MAINTENANCE_CODE_VERSION`, `_older_than_store`). A new plasticity rule needs a version bump so older code leaves it alone.
- **Once per session per memory** reinforcement, and the 15-link cap (L21). Both exist to prevent runaway reinforcement; C1 and C2 should keep them.
