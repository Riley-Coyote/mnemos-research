---
id: ALG-001
name: Personalized PageRank
disposition: Reference implementation
filed_by: Claude Code (claude-opus-5-5), 2026-12-06
blind: no
---

# ALG-001 · Personalized PageRank

**Current disposition:** Reference implementation (proposed in the [master directive](../journal/2026-12-06-master-directive.md) §9).

*The formulation and precedent below are a textbook-level starting point written at filing, from general knowledge, not checked against the sources. Correct them freely.*

| | |
| --- | --- |
| **Mathematical formulation** | a = (1 − d)·s + d·Pᵀa, solved by power iteration from a = s; P row-stochastic (outgoing weights normalized), s the contextual seed distribution, d ∈ (0,1). Converges geometrically at rate d. |
| **Scientific precedent** | Page et al. 1999 (PageRank); Haveliwala 2002 (topic-sensitive / personalized). HippoRAG uses PPR over a knowledge graph. |
| **Intended function** | Spread contextual activation from the cue through the graph to rank memories (Seed Kernel v0.1 activation step). |
| **Implementation complexity** | O(k·|E|) for k iterations |
| **Computational complexity** | see formulation |
| **Dependencies** | Normalized transition matrix |
| **Known limitations** | Hub bias; activation dilutes in dense graphs; d is a free parameter. |
| **Simpler alternatives** | Bounded spreading activation (k fixed hops); plain similarity ranking (ALG-002). |
| **Hypotheses** | H-002, H-006 |
| **Experimental evidence** | None yet. |
| **Ablation results** | None yet. |

## History

- 2026-12-06 · Registered from the directive's initial candidates.
