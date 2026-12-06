# E-001 · Structural Contribution to Cognitive Competence

**Track:** G-03 (cognitive geometry) · **Tests:** H-001, H-002, H-004
**Status:** sketch from the founding plan. **Not preregistered.** Design
waits on G-01 (methods from the literature) and G-02 (what Mnemos's graph
actually is), per the plan's order.

## The question

Does learned graph structure improve *generalization*, not merely retrieval?

If the intact graph offers no advantage over the simpler alternatives, we need
to know that. If it does, we then investigate precisely which properties
produce that advantage.

## The environment

Synthetic, with unfamiliar rules, relationships and problems that a model
cannot solve by recalling pretraining. Identical agents accumulate experience,
then are compared under different memory conditions. Built in `datasets/`.

## Conditions (from the founding plan)

| Condition | Configuration | Separates |
| --- | --- | --- |
| Control | No persistent memory | Any memory vs none |
| Baseline | Conventional vector retrieval | Mnemos vs a standard store |
| Mnemos | Intact learned graph | — |
| Ablation A | Identical memory content, no learned edges | Edges vs content (H-002) |
| Ablation B | Degree-preserving randomized edges | Which edges vs how many |
| Ablation C | Intact edges, uniform weights | Weights vs existence |
| Transfer | Learned graph coupled to another model | H-004 |

## Questions the protocol must settle

- How are the ablations built from one Mnemos store without touching anything
  but edges? (Needs G-02.)
- Is "generalization" measured on held-out problems with the same rules, new
  rules of the same structure, or both?
- How many agents per arm, how many sessions of experience, which models,
  which seeds, what effect size counts?
- Does Mnemos form edges by co-use at all, or mostly by semantic similarity
  (see H-002)? If the latter, Baseline vs Mnemos is the decisive comparison.
