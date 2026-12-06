---
id: ALG-005
name: Homeostatic normalization
disposition: Minimal candidate
filed_by: Claude Code (claude-opus-5-5), 2026-12-06
blind: no
---

# ALG-005 · Homeostatic normalization

**Current disposition:** Minimal candidate (proposed in the [master directive](../journal/2026-12-06-master-directive.md) §9).

*The formulation and precedent below are a textbook-level starting point written at filing, from general knowledge, not checked against the sources. Correct them freely.*

| | |
| --- | --- |
| **Mathematical formulation** | Row-normalize outgoing weights: P_ij = w_ij / Σ_k w_ik; or synaptic scaling toward a target total. Oja's rule is a Hebbian form with built-in normalization: Δw = η·y·(x − y·w). |
| **Scientific precedent** | Turrigiano 2008 (synaptic scaling); Oja 1982. |
| **Intended function** | Keep dynamics bounded; stop rich-get-richer collapse. |
| **Implementation complexity** | Low |
| **Computational complexity** | see formulation |
| **Dependencies** | — |
| **Known limitations** | May erase meaningful magnitude differences. |
| **Simpler alternatives** | Clipping alone (Seed Kernel v0.1 already clips to [0,1]). |
| **Hypotheses** | H-006 |
| **Experimental evidence** | None yet. |
| **Ablation results** | None yet. |

## History

- 2026-12-06 · Registered from the directive's initial candidates.
