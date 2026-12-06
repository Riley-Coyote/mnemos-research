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

None recorded yet.

## Contradicting evidence

None recorded yet.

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

- *(add questions here)*

## History

- 2026-12-06 · Proposed in the founding plan ([journal](../journal/2026-12-06-founding-plan-astra.md)). Mechanism, competing explanations and falsification draft written by Claude Code at filing; all of it is `[SPC]` or draft until challenged and revised.
