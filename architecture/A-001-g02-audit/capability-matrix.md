---
id: A-001
part: capability matrix
author: Claude Code
model: claude-opus-5-5
harness: Claude Code (cloud), Garden Initiative project thread
date: 2026-12-06
blind: no
mnemos-mcp: c54faa8 (0.7.0, main on 2026-12-06)
---

# A-001 · Capability matrix

Tags follow [AGENTS.md §1](../../AGENTS.md). `[OBS]` alone is read in the code at `mnemos-mcp@c54faa8`, with file and symbol; `[OBS] (run)` was also run against a throwaway store (probes in [audit.md §6](audit.md#6-verified-in-this-audit-probes)); `[EVD]` is an existing measured result.

## 7. Capability matrix

Legend: **I** implemented and on by default · **P** partial (exists but gated, weak, or one-sided) · **O** off by default (exists; needs config, a model, or opt-in) · **A** absent · **U** unverified.

| capability (Astra's G-04 ladder in bold) | status | where | note |
|---|---|---|---|
| **v0 static graph** (control) | n/a | — | reproducible by freezing `reinforce` + discovery |
| **v1 associative plasticity** | **I** (one-sided) | `reconsolidate`, `add_connection` | potentiation only; no depression |
| **v2 outcome-modulated plasticity** | **A** | — | "shown is not used"; no use/helpfulness signal is read |
| **v3 structural adaptation** (nodes/edges form, reorganize, weaken) | **P** | discovery, decay, softening | nodes form/fade/archive; edges form but never weaken |
| **v4 consolidation into reusable abstractions** | **P** | `softening._teach`, lessons, returning ideas → beliefs | real, but agent-gated and not ranked above instances |
| **v5 meta-plasticity** | **A** | — | all rates are constants/config; nothing adapts them |
| dual-trace memory (strength/stability/accessibility) | **P** | `engram.py`, `decay.py` | strength inert; accessibility acts only via thresholds |
| lived-time forgetting | **I** | `lived.py` | |
| spreading activation | **I** | `reactive.retrieve` | 2 hops, fan 5; effect small at default (L21) |
| typed semantic relations | **O** | `llm_classifier`, `_RELATION_WEIGHTS` | needs a model; default writes `co_activated` |
| temporal sequence edges | **A** on default path | `_discover_connections` | session id not passed (probe 4) |
| surprise-weighted encoding | **P** | `_structural_novelty` | lexical novelty; only stability share matters |
| belief formation and revision | **I** (agent-gated) | `_apply_belief_reflection`, `_apply_reaffirmation` | |
| belief-guided attention/retrieval | **A** | — | beliefs shown, not used to select |
| emotional/mood modulation | **O** (dormant) | `emotional_state.py`, retrieval bias | nothing creates state |
| self-model from topology | **P** | `run_identity_pass` | computed, not read by the product |
| proactive surfacing (cue) | **I** (Claude Code) | `cue.py` | never reinforces |
| outcome / use logging | **P** (logged, unused) | `memory_trace`, cue `SeenFile` | the latent v2 input |
| cross-scope transfer | **O** | `shared_memory.py` | ≤3 rows, no lessons/questions |
| cross-model portability of content | **I** | SQLite, text | |
| cross-model portability of *function* | **U** | — | voice shifts to guest; untested |
| protection against runaway reinforcement | **I** | session claim, 15-link cap | |
| isolation of experiments from live stores | **I** (by convention) | scratch `HOME`, lab copies | lab practice is good; keep it |
| offline rehearsal (quiet hours: the agent works through its fading memories, ideas, beliefs) | **O** (off since 0.7.0; Claude Code only) | `life.py`, `_dream_material` | the agent's own session, walled in |
| usage-driven promotion (note → memory) | **I** (rare) | `_promote_candidates` | revision + recall in ≥ 2 sessions: closer to "use" than exposure |
| developmental continuity across model **versions** | **I** | `model_line`, `same_mind` | `[OBS] (run)` probe 5 |
| developmental continuity across model **lines** (beliefs, impacts in the wake) | **A** by design | `_beliefs_for`, `_changing`, `reader_voice` | `[OBS] (run)` probe 5; see [migration.md](migration.md) |
| graph export in a neutral format | **A** | — | only SQLite backup; `mnemos export` is lossy, one-way |
| identity model feeding behaviour | **A** | `run_identity_pass`, `identity_diff.py` | computed or manual; not read by the wake |
| functional memory (working set) | retired on the default path | `mnemos_functional_*` | 9d22fc9 |

