---
id: ALG-013
name: Graph motif discovery
disposition: Investigate
filed_by: Claude Code (claude-opus-5-5), 2026-12-06
blind: no
---

# ALG-013 · Graph motif discovery

**Current disposition:** Investigate (proposed in the [master directive](../journal/2026-12-06-master-directive.md) §9).

*The formulation and precedent below are a textbook-level starting point written at filing, from general knowledge, not checked against the sources. Correct them freely.*

| | |
| --- | --- |
| **Mathematical formulation** | Count subgraph patterns and compare against degree-preserving null models (z-scores). |
| **Scientific precedent** | Milo et al. 2002 (network motifs). |
| **Intended function** | Detect recurring relational structure as candidates for abstraction. |
| **Implementation complexity** | Expensive for large motifs |
| **Computational complexity** | see formulation |
| **Dependencies** | Null model (shared with E-001's rewired condition) |
| **Known limitations** | Statistically significant ≠ functionally meaningful. |
| **Simpler alternatives** | — |
| **Hypotheses** | H-002, H-011 |
| **Experimental evidence** | None yet. |
| **Ablation results** | None yet. |

## History

- 2026-12-06 · Registered from the directive's initial candidates.
