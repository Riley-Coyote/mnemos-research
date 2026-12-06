---
title: "E-001: statistical analysis plan"
id: G-03A / ANALYSIS-PLAN
author: Claude Code (Agent D, track G-03A)
model: claude-opus-5-5
harness: Claude Code (cloud)
date: 2026-12-06
blind: no (see README.md)
status: draft, to be frozen into the preregistration
---

# E-001 · statistical analysis plan

## 1. Units and structure

- **Independent unit: the world.** 40 test worlds. Two acquisition orders
  are nested in each world; items are nested in (world, order); every
  condition sees the same items (fully paired).
- Item scores are binary (exact match, plan success) or bounded
  (per-entity accuracy, plan efficiency).

## 2. Hypotheses and primary contrasts

Four primary contrasts, one family, Holm-corrected at familywise α = 0.05,
two-sided. Outcome: exact match on Predict *far* items (E-001A) or on
Predict *near ∪ far* items with ≥ 1 induced edge (E-001B).

| ID | Contrast | `[HYP]` if positive |
| --- | --- | --- |
| P1 | C4 intact − C5 flattened | learned edges improve what gets retrieved, beyond the records |
| P2 | C4 intact − C6 rewired | *which* edges matter, not only how many or how they are distributed |
| P3 | C4 intact − C2 vector | the graph beats a standard store over the same records |
| P4 | B2 accurate − B3 shuffled targets | the model uses explicit relations directly, records held fixed |

**Test.** For each contrast, the per-world difference in mean accuracy
(averaged over both orders), paired t-test across 40 worlds. Reported with a
world-cluster bootstrap 95% interval (10,000 resamples, percentile).

**Confirmatory model** (reported beside the test, does not replace it):

```
correct ~ condition * split + order + (1 | world) + (1 | world:order) + (1 | item)
```

logistic GLMM, contrasts by estimated marginal means on the probability
scale.

## 3. Smallest effect of interest and equivalence

`[DEC-proposed]` SESOI = **6 percentage points** of exact-match accuracy on
*far*. For any primary contrast that is not significant, TOST with bounds
±6 pp at α = 0.05 decides between "equivalent within 6 pp" and
"inconclusive". Saying "no effect" is allowed only after a passed TOST.

`[INF]` 6 pp, not 5, because of the power below: 5 pp at 0.9 power needs
about 60 worlds. A finer claim needs more worlds, not more items, because
the world × condition variance dominates.

## 4. Power

`[OBS]` `python reference/power_sim.py` (2,000 simulations; logit model with
world sd 0.6, item sd 1.2, world × condition sd 0.25; base and treated
accuracies calibrated on the marginal scale, i.e. averaged over all random
effects, so Δ is the mean difference the test measures; 80 far items per
world over both orders; α = 0.05/4):

| Worlds | Δ = 5 pp | Δ = 6 pp | Δ = 8 pp | Δ = 10 pp |
| --- | --- | --- | --- | --- |
| 24 | 0.46 | 0.65 | 0.92 | 0.99 |
| 32 | 0.65 | 0.83 | 0.98 | 1.00 |
| **40** | 0.77 | **0.92** | 1.00 | 1.00 |
| 48 | 0.84 | 0.95 | 1.00 | 1.00 |
| 64 | 0.95 | 0.99 | 1.00 | 1.00 |

`[INF]` 40 worlds gives ~0.9 power at 6 pp. The variance parameters are
guesses `[SPC]`; the pilot (§8) re-estimates them on dev worlds and the
preregistration fixes N from the re-run simulation, never from test data.

## 5. Secondary analyses (BH-FDR q = 0.10 within each block)

1. Every other E-001A condition against C4 on *far*; all conditions on *rep*,
   *near* and *plan* (success and efficiency).
2. Every other E-001B variant against B2; the B0/B1 pair (does padding
   matter?); E-001B on C9's selection.
3. Principle generalization: (far − near) gap per condition, against
   S-TAB-kind's gap.
4. Structural transfer: C4 − C11 on *xfer*. Negative transfer: C4 − C0 on
   *neg*. Their difference in a condition × split interaction.
5. Portability ratio (DESIGN §5) with bootstrap interval.
6. Compute efficiency: accuracy per million total tokens (build + eval) and
   the Pareto frontier; C4 against C0-SC.
7. Order effect: order 0 − order 1 within C4.
8. Ceilings and floors: C9, C10, S-TAB-kind, identity.

## 6. Exploratory (labelled as such, no correction, no claims)

Moderation by snapshot properties (density, mean degree, mean weight, share
of items with induced edges); retrieval overlap with C4 as a predictor of
score difference; per-rule-family accuracy (gates, couplings,
transformations); the reference retriever against native retrieval.

## 7. Gates before the test run (on validation worlds)

The test run starts only when all pass. A failure is fixed on validation and
recorded; it never touches test worlds.

| Gate | Criterion | If it fails |
| --- | --- | --- |
| G1 | C10 (true rules in the prompt) ≥ 0.70 on *far* | the model can't apply rules even when told them: lower difficulty knobs |
| G2 | C10 − C0 ≥ 0.40 on *far* | the task is solvable without rules or not at all |
| G3 | C9 − C0 ≥ 0.15 on *far* | perfect selection does not help: the records carry too little; revisit the builder prompt |
| G4 | C0 on *unsupported* ≤ analytic floor + 0.05 | pretraining or the prompt leaks |
| G5 | SPEC §6.3 leakage checks pass | fix the leak |
| G6 | Realized memory tokens within ±5% across E-001A memory conditions | rebalance the fill rule |
| G7 | Invalid response rate ≤ 3% in C0 and C10 | fix the answer format |

## 8. Pilot

4 dev worlds, one order, conditions C0, C2, C4, C5, C6, C9, C10, no
replicates (3,360 calls). Purpose: measure realized token sizes,
invalid rates, the variance components for §4, and run G1–G7. Pilot results
are never pooled with test results.

## 9. Missing data and stopping

- An invalid response is wrong. API failures retry 3 times with backoff, then
  are marked missing; if any condition exceeds 2% missing, report it and
  rerun the missing items once, then analyse complete cases with a
  sensitivity analysis treating missing as wrong.
- N is fixed in the preregistration. No interim looks at test results, no
  optional stopping, no adding worlds after seeing data.

## 10. Interpretation

Read the pattern, not one contrast. `≈` means equivalent by TOST; `>` means
significant in the stated direction.

| Pattern | What it would mean |
| --- | --- |
| C4 ≈ C5 ≈ C6 ≈ C2, and C9 > C2 | Better selection would help, but the learned graph does not provide it. Structure adds nothing at read time. |
| C4 > C5, C4 ≈ C6 | Edges help because there are edges (density, hubs), not because the right ones were learned. |
| C4 > C6 > C5 | Learned topology carries specific information; part of the benefit is generic. |
| C4 > C7 | Weights carry information beyond existence. |
| C4 > C8b, C4 ≈ C8a | Wrong labels hurt more than no labels: the reader trusts them. |
| B2 > B3 | The model uses explicit relational information when given it. |
| B2 ≈ B3, C4 > C6 | Structure works through retrieval only; showing it to the model adds nothing. |
| C4 > C2 on *near* only | Better recall of seen instances, not learning: the brief's "just better recall". |
| C4 > C2 on *far* | Retrieval brings evidence for the principle: generalization supported. |
| C3 ≥ C4 | A written rulebook from the same experience does as well; a graph is not needed for this. |
| C0-SC ≥ C4 | The gain is bought by compute, not memory. |
| C11 ≈ C4 | The gain is from memory-shaped text, not its content. |
| C4 on *xfer* > C11, C4 on *neg* < C0 | Structural transfer and negative transfer from surface lures both present. |
| Portability ≈ 1 | The organization is readable by a foreign model. |

`[INF]` Only the *far* rows speak to learning in the brief's sense; *rep* and
*near* rows speak to memory. A positive E-001 says a graph built from
experience holds generalizable structure that a frozen model can use. It
does not say the system learns faster over time; that is E-002's question.
