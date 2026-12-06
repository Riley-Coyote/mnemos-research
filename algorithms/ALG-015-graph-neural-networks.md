---
id: ALG-015
name: Graph neural networks
disposition: Deferred
filed_by: Claude Code (claude-opus-5-5), 2026-12-06
blind: no
---

# ALG-015 · Graph neural networks

**Current disposition:** Deferred (proposed in the [master directive](../journal/2026-12-06-master-directive.md) §9).

*The formulation and precedent below are a textbook-level starting point written at filing, from general knowledge, not checked against the sources. Correct them freely.*

| | |
| --- | --- |
| **Mathematical formulation** | h_v ← UPDATE(h_v, AGG{ MSG(h_u) : u ∈ N(v) }), trained parameters. |
| **Scientific precedent** | Kipf & Welling 2017; Gilmer et al. 2017. |
| **Intended function** | Learned graph processing. Deferred: adds trained parameters, against the frozen-weights framing. |
| **Implementation complexity** | High |
| **Computational complexity** | see formulation |
| **Dependencies** | Training data and loop |
| **Known limitations** | Adds a trained network the program wants to avoid (Agent B, Q11). |
| **Simpler alternatives** | Non-learned propagation (ALG-001). |
| **Hypotheses** | — |
| **Experimental evidence** | None yet. |
| **Ablation results** | None yet. |

## History

- 2026-12-06 · Registered from the directive's initial candidates.
