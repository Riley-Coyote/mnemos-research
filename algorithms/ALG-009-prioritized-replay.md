---
id: ALG-009
name: Prioritized replay
disposition: Compare with uniform replay
filed_by: Claude Code (claude-opus-5-5), 2026-12-06
blind: no
---

# ALG-009 · Prioritized replay

**Current disposition:** Compare with uniform replay (proposed in the [master directive](../journal/2026-12-06-master-directive.md) §9).

*The formulation and precedent below are a textbook-level starting point written at filing, from general knowledge, not checked against the sources. Correct them freely.*

| | |
| --- | --- |
| **Mathematical formulation** | Sample memory i with probability ∝ priority_iᵅ (e.g. |TD error|, or Mattar & Daw's gain × need). |
| **Scientific precedent** | Schaul et al. 2016; Mattar & Daw 2018. |
| **Intended function** | Spend consolidation on the experiences that most change future behavior. |
| **Implementation complexity** | Moderate |
| **Computational complexity** | see formulation |
| **Dependencies** | Priority signal |
| **Known limitations** | Bias; priority estimates can be wrong. |
| **Simpler alternatives** | ALG-008. |
| **Hypotheses** | H-003, H-011 |
| **Experimental evidence** | None yet. |
| **Ablation results** | None yet. |

## History

- 2026-12-06 · Registered from the directive's initial candidates.
