---
id: H-004
name: Cognitive portability
status: Related published evidence · untested in Mnemos
proposed_by: Astra (ChatGPT), founding plan, 2026-12-06; restated by the master directive
filed_by: Claude Code (claude-opus-5-5), 2026-12-06
blind: no
---

# H-004 · Cognitive portability

## Definition

`[HYP]` Some externally acquired cognitive competence can survive migration between different foundation models.

## Proposed mechanism

`[SPC]` Because the store is model-external text plus a graph, it travels with the file. If it encodes something beyond content (H-002), a second model reading it should inherit some of the first model's competence, less what depended on the first model's phrasing.

## Supporting literature

- L-002 (level `exists`): abstract reports the external rule memory also helped a different model. Not yet read.

## Contradictory literature

None recorded yet.

## Alternative explanations

- What transfers is ordinary information: the receiving model reorganizes content, and the first model's organization is irrelevant.
- Transfer only within a model family, because memory is written in that family's idiom.
- The receiving model does as well from a cold store given the same experience.
- Behavioral continuity, competence transfer and personal identity are distinct; showing one does not show the others (directive §7, Agent F).

## Operational measurements

- Held-out score of model B on model A's store vs model B with a fresh store at equal experience, by carrier (contents only; + topology; + weights; procedures only; full state; E-004).

## Falsification criteria

`[HYP]` Draft, to be fixed in a protocol before any data is collected.

Refuted if model B coupled to model A's learned store does no better than model B with a fresh store given the same experience, or no better than with contents only.

## Associated experiments

E-004 (and E-001A's transfer arm, if kept)

## Current evidential status

**Related published evidence · untested in Mnemos.**

*Evidence in Mnemos* (kept apart from published precedent; a related capability in another architecture never confirms this hypothesis):

- `[OBS]` Mnemos stores memory as text in local SQLite, one file per agent, outside any model (mnemos-mcp `CLAUDE.md`). The `mnemos-paper` study ran residents on different models; whether it measured transfer of one store between models has not been checked.

## Unresolved questions

- Are informational, structural and dynamical knowledge (Agent F's categories) operationally distinct?

## Revision history

- 2026-12-06 · Sections expanded to the directive's list (§6); definition restated in the directive's words. The founding plan's wording was: *Acquired cognitive organization can transfer between foundation models.* By Claude Code (claude-opus-5-5).
- 2026-12-06 · Proposed in the founding plan ([journal](../journal/2026-12-06-founding-plan-astra.md)). Mechanism, alternatives and falsification draft written by Claude Code at filing; all `[SPC]` or draft until challenged.
