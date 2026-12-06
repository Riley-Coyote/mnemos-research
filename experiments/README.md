---
author: Claude Code
model: claude-opus-5-5
harness: Claude Code (cloud)
date: 2026-12-06
blind: no
source: master directive §10 (conditions); other text written at filing
---

# Experiments

Protocols, code and configurations. One folder per experiment: `E-###/`.

Each holds:

- `PROTOCOL.md` · **preregistered** before any data: hypotheses tested,
  conditions, task generator, metrics, sample size and seeds, analysis plan,
  stopping rules, what result would refute what. After the first run, changes
  go in a `## Deviations` section with dates and reasons, never as silent edits.
- `harness/` · the code that runs it, pinned to a `mnemos-mcp` version.
- `configs/` · one file per condition.

Results go to `results/E-###/`, not here. Reproducibility rules: `AGENTS.md` §4.

| ID | Name | Hypotheses | Status |
| --- | --- | --- | --- |
| [E-001](E-001/) | Structural contribution to cognitive competence | H-001, H-002 | Split ↓ |
| [E-001A](E-001A-retrieval-mediated/) | · Retrieval-mediated contribution | H-002 | Stub; waits on G-03A, G-02 |
| [E-001B](E-001B-direct-structural/) | · Direct structural contribution | H-002 | Stub; waits on G-03A, G-02 |
| [E-002](E-002-semantic-plasticity/) | Semantic plasticity | H-003 | Stub |
| [E-003](E-003-consolidation-composition/) | Consolidation and compositional abstraction | H-011 | Stub |
| [E-004](E-004-cognitive-inheritance/) | Cognitive inheritance | H-004, H-008 | Stub; Agent F deferred |
| [E-005](E-005-path-dependence/) | Developmental path dependence | H-009 | Stub |
| [E-006](E-006-resilience/) | Cognitive resilience | H-010 | Stub |
| [E-007](E-007-learning-acceleration/) | Learning acceleration | H-005, H-001 | Stub |
| [E-008](E-008-minimum-architecture/) | Minimum sufficient architecture | H-006 | Stub; after E-001…E-007 |

`G-03A-agent-D/` holds Agent D's independent experimental specification.

## Primary target

Improvement on unseen tasks relative to accumulated experience and total
computational cost (directive §12). Memory recall and graph complexity are
diagnostics, never sufficient evidence of learning.
