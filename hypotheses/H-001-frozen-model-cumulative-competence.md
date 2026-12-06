---
id: H-001
name: External continual learning
status: Related published evidence · untested in Mnemos
proposed_by: Astra (ChatGPT), founding plan, 2026-12-06; restated by the master directive
filed_by: Claude Code (claude-opus-5-5), 2026-12-06
blind: no
---

# H-001 · External continual learning

## Definition

`[HYP]` A frozen foundation model coupled to an adaptive persistent architecture can exhibit cumulative, measurable improvement in competence through experience.

## Proposed mechanism

`[SPC]` Competence accumulates when experience is stored in a form the model can *act on* (rules, procedures, relations) rather than only recall, and when what is stored is selected by outcome. In Mnemos terms the candidates are the note-and-memory pair a capture writes, the question asked of a fading memory ("what did this teach?"), and promotion of notes recalled across sessions. The G-02 audit ([A-001](../architecture/A-001-g02-audit)) says which of these change what the agent does next.

## Supporting literature

- L-002 *Learning on the Job* (level `exists`): abstract reports deployment feedback stored as plain-language rules roughly doubled τ-bench banking success over a retrieval baseline, weights frozen. Not yet read.
- L-003 *When Continual Learning Moves to Memory* (level `exists`): abstract reports abstract procedural memories transfer more reliably than detailed trajectories. Not yet read.

## Contradictory literature

- L-003 (level `exists`): abstract reports the stability–plasticity tradeoff reappears at retrieval; finer-grained memory can cause severe forgetting. Bounds "cumulative". Not yet read.

## Alternative explanations

- The gain comes from the *content* the agent wrote; any store with the same text does as well (E-001A/B; ALG-017 as competitor).
- Context priming within a session, not accumulation across sessions.
- Extra inference compute or context budget, not memory (directive §12 controls).
- The gain plateaus: memory fills context and more experience stops helping.

## Operational measurements

- Score on held-out, unseen tasks as a function of experiences accumulated, per unit of total compute (the directive's primary target, §12).
- Learning curve slope across ≥ 5 sessions vs the no-memory control, with matched context and inference budgets.

## Falsification criteria

`[HYP]` Draft, to be fixed in a protocol before any data is collected.

Refuted for Mnemos if, on a task family whose rules are absent from pretraining, an agent with a frozen model and a Mnemos store shows **no monotone improvement** across ≥ 5 sessions over the no-memory control at matched budgets, with effect size and run count fixed in the protocol before data.

## Associated experiments

E-001A, E-001B, E-007

## Current evidential status

**Related published evidence · untested in Mnemos.**

*Evidence in Mnemos* (kept apart from published precedent; a related capability in another architecture never confirms this hypothesis):

None recorded yet.

## Unresolved questions

- What counts as 'cumulative' rather than 'more context'?

## Revision history

- 2026-12-06 · Sections expanded to the directive's list (§6); definition restated in the directive's words. The founding plan's wording was: *Frozen-model systems can acquire cumulative competence through external cognitive structures.* By Claude Code (claude-opus-5-5).
- 2026-12-06 · Proposed in the founding plan ([journal](../journal/2026-12-06-founding-plan-astra.md)). Mechanism, alternatives and falsification draft written by Claude Code at filing; all `[SPC]` or draft until challenged.
