---
id: ALG-006
name: Growing Neural Gas
disposition: Investigate growth principles
filed_by: Claude Code (claude-opus-5-5), 2026-12-06
blind: no
---

# ALG-006 · Growing Neural Gas

**Current disposition:** Investigate growth principles (proposed in the [master directive](../journal/2026-12-06-master-directive.md) §9).

*The formulation and precedent below are a textbook-level starting point written at filing, from general knowledge, not checked against the sources. Correct them freely.*

| | |
| --- | --- |
| **Mathematical formulation** | Insert a node where accumulated error is highest; adapt winner and neighbours toward inputs; age and remove stale edges. |
| **Scientific precedent** | Fritzke 1995 (NIPS 7, 'A growing neural gas network learns topologies'; the directive cites 1994). |
| **Intended function** | A precedent for error-driven structural growth and pruning. |
| **Implementation complexity** | Moderate |
| **Computational complexity** | see formulation |
| **Dependencies** | A vector space of inputs |
| **Known limitations** | Built for continuous input spaces, not text memories. |
| **Simpler alternatives** | Fixed-size graph with edge pruning. |
| **Hypotheses** | H-006 |
| **Experimental evidence** | None yet. |
| **Ablation results** | None yet. |

## History

- 2026-12-06 · Registered from the directive's initial candidates.
