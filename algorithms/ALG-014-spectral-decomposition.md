---
id: ALG-014
name: Spectral decomposition
disposition: Initially diagnostic
filed_by: Claude Code (claude-opus-5-5), 2026-12-06
blind: no
---

# ALG-014 · Spectral decomposition

**Current disposition:** Initially diagnostic (proposed in the [master directive](../journal/2026-12-06-master-directive.md) §9).

*The formulation and precedent below are a textbook-level starting point written at filing, from general knowledge, not checked against the sources. Correct them freely.*

| | |
| --- | --- |
| **Mathematical formulation** | Eigen-decomposition of the graph Laplacian L = D − W; low eigenvectors reveal communities and smooth structure. |
| **Scientific precedent** | Chung 1997; von Luxburg 2007. |
| **Intended function** | Diagnose organization (communities, differentiation) without claiming it causes competence. |
| **Implementation complexity** | O(N³) dense, less sparse |
| **Computational complexity** | see formulation |
| **Dependencies** | — |
| **Known limitations** | Diagnostic only; organization ≠ learning (§12). |
| **Simpler alternatives** | Modularity scores. |
| **Hypotheses** | H-002, H-009 |
| **Experimental evidence** | None yet. |
| **Ablation results** | None yet. |

## History

- 2026-12-06 · Registered from the directive's initial candidates.
