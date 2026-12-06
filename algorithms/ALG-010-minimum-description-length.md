---
id: ALG-010
name: Minimum description length
disposition: Investigate
filed_by: Claude Code (claude-opus-5-5), 2026-12-06
blind: no
---

# ALG-010 · Minimum description length

**Current disposition:** Investigate (proposed in the [master directive](../journal/2026-12-06-master-directive.md) §9).

*The formulation and precedent below are a textbook-level starting point written at filing, from general knowledge, not checked against the sources. Correct them freely.*

| | |
| --- | --- |
| **Mathematical formulation** | Prefer the model H minimizing L(H) + L(D | H): an abstraction is kept when it shortens the total description of experience. |
| **Scientific precedent** | Rissanen 1978; Grünwald 2007. |
| **Intended function** | Decide which abstractions consolidation keeps (Seed Kernel v0.1's representational-cost term). |
| **Implementation complexity** | Depends on the code |
| **Computational complexity** | see formulation |
| **Dependencies** | A coding scheme |
| **Known limitations** | Description length of text memories is hard to define well. |
| **Simpler alternatives** | Validation-task improvement alone. |
| **Hypotheses** | H-006, H-011 |
| **Experimental evidence** | None yet. |
| **Ablation results** | None yet. |

## History

- 2026-12-06 · Registered from the directive's initial candidates.
