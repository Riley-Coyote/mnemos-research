---
id: H-002
status: Untested in Mnemos
serves: Primary, secondary research question
proposed_by: Astra (ChatGPT), founding plan, 2026-12-06
filed_by: Claude Code (claude-opus-5-5), 2026-12-06
blind: no
---

# H-002 · Learned graph topology contributes to cognition independently of stored content.

> **Statement.** `[HYP]` Learned graph topology contributes to cognition independently of stored content.

**Status:** Untested in Mnemos · **Serves:** Primary, secondary research question

## Supporting evidence

- `[OBS]` (run, not evidence for competence) Learned edges do change *what* recall returns: on a throwaway store, a cue matching one memory by its words returned 4 more through links formed by one earlier recall, and none with the links removed; uniform weights reordered them. Mechanism exists; benefit unmeasured. [A-001 audit.md, probe 3](../architecture/A-001-g02-audit/audit.md#6-verified-in-this-audit-probes) (mnemos-mcp@c54faa8). Added by Claude Code (claude-opus-5-5), 2026-12-06.

## Contradicting evidence

- `[EVD]` contradicts H-002 *for Mnemos at its defaults*: lab entry L21 (mnemos-lab, 2026-11-07) replayed a month of 616 real searches with linking and upkeep on, on copies of one store (2,959 active memories, 65,040 links). Results reached through links: 5–27 rows across 165 searches; 12.7–12.8 of 13 rows were the same with or without the month's links; links alone changed whether 3 of 9,717 memories stayed awake. Record: [results/imported/mnemos-lab-L05c-L06-L15-L21.md](../results/imported/mnemos-lab-L05c-L06-L15-L21.md). See [A-001](../architecture/A-001-g02-audit/README.md).
- `[OBS]` The default graph is mostly co-exposure: without a configured model only `co_activated` (and `distilled_into`) edges are written, and edges formed by co-return link what the ranker already chose together (mnemos-mcp@c54faa8, `retrieval/reconsolidation.py: reconsolidate`, `consolidation/connection_discovery.py: run_connection_discovery`). This strengthens the "edges are a proxy for similarity" competitor. Test: A-001 E-001b.
- `[EVD]` In L15 (2026-10-11), plain memory files beat Mnemos 8–0 head to head on lesson-transfer facts. Record: [results/imported/mnemos-lab-L05c-L06-L15-L21.md](../results/imported/mnemos-lab-L05c-L06-L15-L21.md).

## Proposed mechanism

`[SPC]` Edges formed by co-use encode which experiences belong together; retrieval that follows edges brings back a *structure* (a procedure, a pattern, a cluster) that similarity search over the same content would split apart. The relational pattern is information that no single memory holds. Where Mnemos forms and weights links (`mnemos/consolidation/connection_discovery.py` is the first place to look) is for G-02 to establish.

## Competing explanations

- Edges are a proxy for semantic similarity, so a good embedding search recovers the same neighbourhoods and topology adds nothing (E-001 Baseline vs Mnemos).
  `[OBS]` This competitor has teeth: the module docstring of `mnemos/consolidation/connection_discovery.py` (mnemos-mcp@c54faa8) says the pass finds link candidates "by meaning as recall does", alongside full-text search, then types them with a model. G-02 should establish how much of the graph is formed this way versus by co-use.
- Any benefit comes from degree (some memories are hubs and get recalled more), not from which particular edges exist (E-001 Ablation B, degree-preserving rewiring).
- Any benefit comes from edge weights, not edge existence (E-001 Ablation C).

## Falsification criteria

`[HYP]` Draft, to be fixed in a protocol before any data is collected.

Refuted if E-001's intact-graph arm does not beat Ablation A (same content, no learned edges) on held-out generalization tasks by the preregistered margin. Weakened to "degree, not structure" if Ablation B matches the intact graph.

## Experiments

E-001 (Mnemos vs Ablations A, B, C)

## Open questions

- Is the non-redundant part of the graph concentrated in `distilled_into` and low-similarity `co_activated` edges? (A-001 E-001b, E-001a arms D and E)
- Edges never weaken in the default (A-001 audit.md); weights saturate toward 1.0, so a mature intact graph may converge on Ablation C by itself.

## History

- 2026-12-06 · G-02 evidence added (supporting mechanism, contradicting results L21/L15) by Claude Code (claude-opus-5-5), from [A-001](../architecture/A-001-g02-audit/README.md).
- 2026-12-06 · Proposed in the founding plan ([journal](../journal/2026-12-06-founding-plan-astra.md)). Mechanism, competing explanations and falsification draft written by Claude Code at filing; all of it is `[SPC]` or draft until challenged and revised.
