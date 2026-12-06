---
id: ALG-004
name: Eligibility traces
disposition: Experimental
filed_by: Claude Code (claude-opus-5-5), 2026-12-06
blind: no
---

# ALG-004 · Eligibility traces

**Current disposition:** Experimental (proposed in the [master directive](../journal/2026-12-06-master-directive.md) §9).

*The formulation and precedent below are a textbook-level starting point written at filing, from general knowledge, not checked against the sources. Correct them freely.*

| | |
| --- | --- |
| **Mathematical formulation** | e_ij(t) = γ·e_ij(t−1) + a_i(t)·a_j(t). The trace marks recent co-activation, not causal contribution. |
| **Scientific precedent** | Sutton & Barto (TD(λ)); Klopf 1982; synaptic tagging in neuroscience. |
| **Intended function** | Bridge the delay between activation and outcome. |
| **Implementation complexity** | O(|E|) state |
| **Computational complexity** | see formulation |
| **Dependencies** | ALG-003 |
| **Known limitations** | γ is a free parameter; traces over many edges dilute credit. |
| **Simpler alternatives** | Credit only the final retrieval set. |
| **Hypotheses** | H-003 |
| **Experimental evidence** | None yet. |
| **Ablation results** | None yet. |

## History

- 2026-12-06 · Registered from the directive's initial candidates.
