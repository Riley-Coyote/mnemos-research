---
id: H-007
status: Exploratory
serves: Primary, secondary research question
proposed_by: Astra (ChatGPT), founding plan, 2026-12-06
filed_by: Claude Code (claude-opus-5-5), 2026-12-06
blind: no
---

# H-007 · The architecture can improve its own learning mechanisms.

> **Statement.** `[HYP]` The architecture can improve its own learning mechanisms.

**Status:** Exploratory · **Serves:** Primary, secondary research question

## Supporting evidence

None recorded yet.

## Contradicting evidence

None recorded yet.

## Proposed mechanism

`[SPC]` Meta-plasticity (G-04 v5): the parameters of learning (decay rates, link thresholds, what gets promoted) adapt to what has proved useful. This is where the work meets recursive self-improvement, and where it is most important to separate a system that tunes itself from one that merely drifts.

## Competing explanations

- Apparent self-improvement is overfitting to the evaluation distribution.
- Self-tuning is unstable: positive feedback on what gets recalled entrenches early memories and starves new ones (a rich-get-richer failure).
- The gains are within the range a one-off hyperparameter search would give, so nothing about the *ongoing* adaptation matters.

## Falsification criteria

`[HYP]` Draft, to be fixed in a protocol before any data is collected.

Exploratory. Candidate: refuted for a given mechanism if a v5 system with adaptive learning parameters does not beat the best fixed-parameter v4 system found by search, on held-out environments, under a preregistered comparison.

## Experiments

G-04 (v5), later

## Open questions

- *(add questions here)*

## History

- 2026-12-06 · Proposed in the founding plan ([journal](../journal/2026-12-06-founding-plan-astra.md)). Mechanism, competing explanations and falsification draft written by Claude Code at filing; all of it is `[SPC]` or draft until challenged and revised.
