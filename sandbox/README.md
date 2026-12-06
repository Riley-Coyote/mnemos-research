---
author: Claude Code
model: claude-opus-5-5
harness: Claude Code (cloud)
date: 2026-12-06
blind: no
source: index; written at filing
---

# Sandbox

Exploratory implementations. Code here can be rough, and can be abandoned;
say so in a line at the top when you abandon it, and leave it.

## G-04 · Minimal plasticity

Independent of the production Mnemos implementation: small mathematical and
computational simulations of the simplest combinations of association,
reinforcement, inhibition, activation, decay and consolidation. The aim is not
to simulate a mind but to find which rules grow stable, useful organization
from unstructured experience.

| Rung | Mechanism | Adds |
| --- | --- | --- |
| v0 | Static graph | Nothing. The control. |
| v1 | Associative plasticity | Connections change through co-activation |
| v2 | Outcome-modulated plasticity | Connections adapt to evaluated consequences |
| v3 | Structural adaptation | Nodes and relationships form, reorganize and weaken |
| v4 | Consolidation | Recurring structures become reusable abstractions |
| v5 | Meta-plasticity | The system adapts parameters of its own learning |

At each rung, test whether the added mechanism is necessary. If v2 performs as
well as v4, that is a victory for simplicity. Hypotheses: H-006, H-007.

Layout: `sandbox/G-04B-agent-E/` once Agent E is briefed (deferred until
Agents B and D report). The directive's progression for G-04B adds that every
version has a simpler comparison condition and a non-graph baseline, and that
v5 is *bounded* adaptation of learning parameters.
