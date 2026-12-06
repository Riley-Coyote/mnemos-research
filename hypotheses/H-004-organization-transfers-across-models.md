---
id: H-004
status: Related empirical evidence
serves: Primary research question
proposed_by: Astra (ChatGPT), founding plan, 2026-12-06
filed_by: Claude Code (claude-opus-5-5), 2026-12-06
blind: no
---

# H-004 · Acquired cognitive organization can transfer between foundation models.

> **Statement.** `[HYP]` Acquired cognitive organization can transfer between foundation models.

**Status:** Related empirical evidence · **Serves:** Primary research question

## Supporting evidence

- `[EVD]` L-002's abstract reports that the external rule memory also helped a different model. Abstract only (fetched 2026-12-06), not assessed.
- `[OBS]` Mnemos stores memory as text in local SQLite, one file per agent, outside any model. The `mnemos-paper` study ran four residents on different models (Opus 3, Sonnet 4.5, GPT-4o, GPT-5.1). Whether any of it measured transfer of the same store between models has not been checked.

## Contradicting evidence

None recorded yet.

## Proposed mechanism

`[SPC]` Because the store is model-external text plus a graph, the organization travels with the file. If it encodes something beyond content (H-002), a second model reading the same store should inherit some of the first model's competence, less what depended on the first model's particular phrasing.

## Competing explanations

- What transfers is content only; the receiving model reorganizes it and the first model's organization is irrelevant.
- Transfer works only between models of the same family, because memory is written in that family's idiom.
- The receiving model does as well from a cold store on the same task, so nothing was transferred that it needed.

## Falsification criteria

`[HYP]` Draft, to be fixed in a protocol before any data is collected.

Refuted if, in E-001's Transfer arm, model B coupled to model A's learned store does no better than model B with a fresh store given the same amount of experience, or no better than model B with Ablation A of A's store.

## Experiments

E-001 (Transfer arm)

## Open questions

- *(add questions here)*

## History

- 2026-12-06 · Proposed in the founding plan ([journal](../journal/2026-12-06-founding-plan-astra.md)). Mechanism, competing explanations and falsification draft written by Claude Code at filing; all of it is `[SPC]` or draft until challenged and revised.
