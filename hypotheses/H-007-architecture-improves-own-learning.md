---
id: H-007
name: Recursive cognitive development
status: Exploratory
proposed_by: Astra (ChatGPT), founding plan, 2026-12-06; restated by the master directive
filed_by: Claude Code (claude-opus-5-5), 2026-12-06
blind: no
---

# H-007 · Recursive cognitive development

## Definition

`[HYP]` A persistent architecture may eventually support bounded improvements to the mechanisms through which it learns and develops.

## Proposed mechanism

`[SPC]` Meta-plasticity (G-04 v5): learning parameters (decay rates, link thresholds, what gets promoted) adapt to what has proved useful. This is where the work meets recursive self-improvement, and where it matters most to separate a system that tunes itself from one that drifts.

## Supporting literature

None recorded yet.

## Contradictory literature

None recorded yet.

## Alternative explanations

- Apparent self-improvement is overfitting to the evaluation distribution.
- Positive feedback on what gets recalled entrenches early memories (rich-get-richer).
- Gains are within what a one-off hyperparameter search would give.

## Operational measurements

- Held-out performance of a v5 system vs the best fixed-parameter v4 found by search; stability over long runs.

## Falsification criteria

`[HYP]` Draft, to be fixed in a protocol before any data is collected.

Exploratory. Refuted for a mechanism if v5 with adaptive learning parameters does not beat the best fixed-parameter v4 on held-out environments under a preregistered comparison. The model that proposes an improvement may never be the sole judge of it (§12).

## Associated experiments

G-04B v5 (later); no E-### yet

## Current evidential status

**Exploratory.**

*Evidence in Mnemos* (kept apart from published precedent; a related capability in another architecture never confirms this hypothesis):

None recorded yet.

## Unresolved questions

- What bounds keep self-modification corrigible and reversible?

## Revision history

- 2026-12-06 · Sections expanded to the directive's list (§6); definition restated in the directive's words. The founding plan's wording was: *The architecture can improve its own learning mechanisms.* By Claude Code (claude-opus-5-5).
- 2026-12-06 · Proposed in the founding plan ([journal](../journal/2026-12-06-founding-plan-astra.md)). Mechanism, alternatives and falsification draft written by Claude Code at filing; all `[SPC]` or draft until challenged.
