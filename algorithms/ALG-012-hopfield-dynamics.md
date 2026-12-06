---
id: ALG-012
name: Hopfield dynamics
disposition: Exploratory
filed_by: Claude Code (claude-opus-5-5), 2026-12-06
blind: no
---

# ALG-012 · Hopfield dynamics

**Current disposition:** Exploratory (proposed in the [master directive](../journal/2026-12-06-master-directive.md) §9).

*The formulation and precedent below are a textbook-level starting point written at filing, from general knowledge, not checked against the sources. Correct them freely.*

| | |
| --- | --- |
| **Mathematical formulation** | Classical: E = −½ Σ w_ij s_i s_j, asynchronous updates descend E to stored attractors. Modern: ξ_new = X·softmax(β·Xᵀξ). |
| **Scientific precedent** | Hopfield 1982; Ramsauer et al. 2021 (modern Hopfield networks). |
| **Intended function** | Attractor-based completion: a partial cue settles into a stored pattern. |
| **Implementation complexity** | O(N²) classical |
| **Computational complexity** | see formulation |
| **Dependencies** | — |
| **Known limitations** | Capacity limits (classical); attention-equivalent (modern) may add nothing over retrieval. |
| **Simpler alternatives** | ALG-002. |
| **Hypotheses** | H-008, H-010 |
| **Experimental evidence** | None yet. |
| **Ablation results** | None yet. |

## History

- 2026-12-06 · Registered from the directive's initial candidates.
