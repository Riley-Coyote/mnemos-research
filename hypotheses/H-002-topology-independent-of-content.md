---
id: H-002
name: Structural contribution
status: Untested for competence · mechanism verified in Mnemos · contradicting evidence at Mnemos defaults
proposed_by: Astra (ChatGPT), founding plan, 2026-12-06; restated by the master directive
filed_by: Claude Code (claude-opus-5-5), 2026-12-06
blind: no
---

# H-002 · Structural contribution

## Definition

`[HYP]` The learned relational organization of a memory graph contributes to cognitive performance beyond the informational content of its individual memories.

## Proposed mechanism

`[SPC]` Edges formed by co-use encode which experiences belong together; retrieval that follows edges brings back a *structure* (a procedure, a pattern, a cluster) that similarity search over the same content would split apart. The relational pattern is information no single memory holds.

## Supporting literature

- L-001 Mark et al. 2020 (level `exists`): structural knowledge reused as a basis set in new environments, in humans. Precedent for structure-as-knowledge, not for Mnemos. Not yet read.

## Contradictory literature

None recorded yet.

## Alternative explanations

- Edges are a proxy for semantic similarity, so a good embedding search recovers the same neighbourhoods (E-001A Baseline vs Mnemos).
  `[OBS]` The docstring of `mnemos/consolidation/connection_discovery.py` (mnemos-mcp@c54faa8) says link candidates are found "by meaning as recall does", alongside full-text search.
- Benefit from degree (hubs recalled more), not from which edges exist (degree-preserving rewiring).
- Benefit from edge weights, not edge existence (standardized weights).
- Retrieval-mediated vs direct contribution: the graph may only choose *which* memories arrive (E-001A) without the relations adding anything once they have (E-001B).

## Operational measurements

- E-001A: held-out task score with graph-driven selection at matched retrieval tokens.
- E-001B: held-out task score given identical engrams in identical order, with accurate, absent or perturbed relations.

## Falsification criteria

`[HYP]` Draft, to be fixed in a protocol before any data is collected.

Refuted if the intact graph does not beat the flattened graph (same content, no learned edges) on held-out generalization by the preregistered margin in E-001A, **and** accurate relations add nothing over absent ones in E-001B. Weakened to "degree, not structure" if degree-preserving rewiring matches the intact graph.

## Associated experiments

E-001A, E-001B, E-008

## Current evidential status

**Untested for competence · mechanism verified in Mnemos · contradicting evidence at Mnemos defaults.**

*Evidence in Mnemos* (kept apart from published precedent; a related capability in another architecture never confirms this hypothesis):

- `[OBS]` (run, not evidence for competence) Learned edges do change *what* recall returns: on a throwaway store, a cue matching one memory by its words returned 4 more through links formed by one earlier recall, and none with the links removed; uniform weights reordered them. Mechanism exists; benefit unmeasured. [A-001 audit.md, probe 3](../architecture/A-001-g02-audit/audit.md#6-verified-in-this-audit-probes) (mnemos-mcp@c54faa8). Added by Claude Code (claude-opus-5-5), G-02, 2026-12-06.
- `[EVD]` contradicts H-002 *for Mnemos at its defaults*: lab entry L21 (mnemos-lab, 2026-11-07) replayed a month of 616 real searches with linking and upkeep on, on copies of one store (2,959 active memories, 65,040 links). Results reached through links: 5–27 rows across 165 searches; 12.7–12.8 of 13 rows were the same with or without the month's links; links alone changed whether 3 of 9,717 memories stayed awake. Record: [results/imported/mnemos-lab-L05c-L06-L15-L21.md](../results/imported/mnemos-lab-L05c-L06-L15-L21.md). See [A-001](../architecture/A-001-g02-audit/README.md).
- `[OBS]` The default graph is mostly co-exposure: without a configured model only `co_activated` (and `distilled_into`) edges are written, and edges formed by co-return link what the ranker already chose together (mnemos-mcp@c54faa8, `retrieval/reconsolidation.py: reconsolidate`, `consolidation/connection_discovery.py: run_connection_discovery`). This strengthens the "edges are a proxy for similarity" competitor. Test: A-001 E-001b.
- `[EVD]` In L15 (2026-10-11), plain memory files beat Mnemos 8–0 head to head on lesson-transfer facts. Record: [results/imported/mnemos-lab-L05c-L06-L15-L21.md](../results/imported/mnemos-lab-L05c-L06-L15-L21.md).

*These four entries came from the G-02 audit (PR #12); they are carried here so the two changes agree. If PR #12 lands first, its version of this file is superseded by this one with the same entries.*

## Unresolved questions

- Is the non-redundant part of the graph concentrated in `distilled_into` and low-similarity `co_activated` edges? (A-001 E-001b, E-001a arms D and E)
- Edges never weaken in the default (A-001 audit.md); weights saturate toward 1.0, so a mature intact graph may converge on the standardized-weights ablation by itself.

## Revision history

- 2026-12-06 · Sections expanded to the directive's list (§6); definition restated in the directive's words. The founding plan's wording was: *Learned graph topology contributes to cognition independently of stored content.* By Claude Code (claude-opus-5-5).
- 2026-12-06 · Proposed in the founding plan ([journal](../journal/2026-12-06-founding-plan-astra.md)). Mechanism, alternatives and falsification draft written by Claude Code at filing; all `[SPC]` or draft until challenged.
