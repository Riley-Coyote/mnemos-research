---
author: Claude Code
model: claude-opus-5-5
harness: Claude Code (cloud)
date: 2026-12-06
blind: no
source: master directive §10 (conditions); other text written at filing
---

# E-001 · Structural contribution to cognitive competence

**Track:** G-03 · **Tests:** H-001, H-002 · **Status:** split into two
experiments by the [master directive](../../journal/2026-12-06-master-directive.md) §10.
Neither is preregistered. Agent D's independent specification (G-03A) lands in
[`../G-03A-agent-D/`](../G-03A-agent-D/).

Determine whether learned graph organization improves performance on unfamiliar
tasks when underlying memory content is controlled.

| | Experiment | Measures |
| --- | --- | --- |
| [E-001A](../E-001A-retrieval-mediated/) | Retrieval-mediated contribution | Does the graph choose better context, at matched retrieval and inference budgets? |
| [E-001B](../E-001B-direct-structural/) | Direct structural contribution | Given the same engrams in the same order, do accurate relations add anything? |

Do not conflate these two effects.

## Conditions (directive §10)

1. No persistent memory
2. Raw interaction history retrieval
3. Conventional vector retrieval (ALG-002)
4. Natural-language procedural memory (ALG-017)
5. Intact learned graph
6. Flattened graph
7. Degree-preserving rewired graph
8. Graph with standardized relationship weights
9. Graph with disrupted or removed relationship semantics

The founding plan's seven-arm sketch (Control, Baseline, Mnemos, Ablations A–C,
Transfer) is superseded by this list; its Transfer arm moves to E-004.

## Naming note

The G-02 audit proposed its own experiments, once named `E-001a`/`E-001b`; it
renamed them X-6 and X-7 (`architecture/A-001-g02-audit/experiments.md`) to
avoid clashing with E-001A/E-001B here. X-6 and X-7 are good candidate arms
for E-001A and E-001B respectively.
