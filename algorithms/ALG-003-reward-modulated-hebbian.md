---
id: ALG-003
name: Reward-modulated Hebbian learning
disposition: Experimental
filed_by: Claude Code (claude-opus-5-5), 2026-12-06
blind: no
---

# ALG-003 · Reward-modulated Hebbian learning

**Current disposition:** Experimental (proposed in the [master directive](../journal/2026-12-06-master-directive.md) §9).

*The formulation and precedent below are a textbook-level starting point written at filing, from general knowledge, not checked against the sources. Correct them freely.*

| | |
| --- | --- |
| **Mathematical formulation** | Δw_ij = η·(r − r̄)·a_i·a_j; with traces, Δw_ij = η·δ·e_ij (see ALG-004). Seed Kernel v0.1: w ← clip[w + η·δ·e, 0, 1], δ = r − predicted r. |
| **Scientific precedent** | Three-factor learning rules (Frémaux & Gerstner 2016 review); Izhikevich 2007 (distal reward). |
| **Intended function** | Strengthen relations that were co-active when outcomes beat expectation. |
| **Implementation complexity** | Low |
| **Computational complexity** | see formulation |
| **Dependencies** | Independent outcome signal r; prediction r̂ |
| **Known limitations** | Credit assignment to incidental co-activation; runaway reinforcement without regulation. |
| **Simpler alternatives** | Plain Hebbian (no modulation); NL rule updates (ALG-017). |
| **Hypotheses** | H-003, H-006, H-007 |
| **Experimental evidence** | None yet. |
| **Ablation results** | None yet. |

## History

- 2026-12-06 · Registered from the directive's initial candidates.
