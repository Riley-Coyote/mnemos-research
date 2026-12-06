---
id: ALG-007
name: Successor representation
disposition: Independent experiment
filed_by: Claude Code (claude-opus-5-5), 2026-12-06
blind: no
---

# ALG-007 · Successor representation

**Current disposition:** Independent experiment (proposed in the [master directive](../journal/2026-12-06-master-directive.md) §9).

*The formulation and precedent below are a textbook-level starting point written at filing, from general knowledge, not checked against the sources. Correct them freely.*

| | |
| --- | --- |
| **Mathematical formulation** | M = Σ_t γᵗ Tᵗ = (I − γT)⁻¹; value V = M·r. Learned online by TD: M(s,·) ← M(s,·) + α·[1_s + γ·M(s′,·) − M(s,·)]. |
| **Scientific precedent** | Dayan 1993; Stachenfeld, Botvinick & Gershman 2017 (hippocampus as predictive map). |
| **Intended function** | Encode predictive structure of experience sequences; a candidate for structural transfer. |
| **Implementation complexity** | O(N²) dense |
| **Computational complexity** | see formulation |
| **Dependencies** | Sequential experience |
| **Known limitations** | Dense in N; assumes a stationary policy. |
| **Simpler alternatives** | PPR (a related discounted-walk measure). |
| **Hypotheses** | H-002, H-005 |
| **Experimental evidence** | None yet. |
| **Ablation results** | None yet. |

## History

- 2026-12-06 · Registered from the directive's initial candidates.
