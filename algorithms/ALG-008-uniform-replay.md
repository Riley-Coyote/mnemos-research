---
id: ALG-008
name: Uniform replay
disposition: Mandatory baseline
filed_by: Claude Code (claude-opus-5-5), 2026-12-06
blind: no
---

# ALG-008 · Uniform replay

**Current disposition:** Mandatory baseline (proposed in the [master directive](../journal/2026-12-06-master-directive.md) §9).

*The formulation and precedent below are a textbook-level starting point written at filing, from general knowledge, not checked against the sources. Correct them freely.*

| | |
| --- | --- |
| **Mathematical formulation** | During consolidation, sample stored experiences uniformly at random for reprocessing. |
| **Scientific precedent** | Lin 1992; experience replay in DQN (Mnih et al. 2015). |
| **Intended function** | Baseline for any prioritized replay or consolidation scheme. |
| **Implementation complexity** | Low |
| **Computational complexity** | see formulation |
| **Dependencies** | — |
| **Known limitations** | Wastes compute on uninformative memories. |
| **Simpler alternatives** | No replay. |
| **Hypotheses** | H-011 |
| **Experimental evidence** | None yet. |
| **Ablation results** | None yet. |

## History

- 2026-12-06 · Registered from the directive's initial candidates.
