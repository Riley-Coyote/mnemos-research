---
id: ALG-002
name: Cosine similarity and hybrid retrieval
disposition: Mandatory baseline
filed_by: Claude Code (claude-opus-5-5), 2026-12-06
blind: no
---

# ALG-002 · Cosine similarity and hybrid retrieval

**Current disposition:** Mandatory baseline (proposed in the [master directive](../journal/2026-12-06-master-directive.md) §9).

*The formulation and precedent below are a textbook-level starting point written at filing, from general knowledge, not checked against the sources. Correct them freely.*

| | |
| --- | --- |
| **Mathematical formulation** | score(q,m) = λ·cos(e_q, e_m) + (1 − λ)·BM25(q,m), top-k under a fixed token budget. |
| **Scientific precedent** | Standard dense + sparse retrieval (Robertson & Zaragoza 2009 for BM25). |
| **Intended function** | The baseline every graph condition must beat at matched retrieval budget. |
| **Implementation complexity** | O(N·dim) or ANN index |
| **Computational complexity** | see formulation |
| **Dependencies** | Embedding model (a confound to control: §12) |
| **Known limitations** | No relations; no learning from use. |
| **Simpler alternatives** | — |
| **Hypotheses** | H-001, H-002 |
| **Experimental evidence** | None yet. |
| **Ablation results** | None yet. |

## History

- 2026-12-06 · Registered from the directive's initial candidates.
