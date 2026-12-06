---
id: H-011
name: Compositional development
status: Exploratory
proposed_by: Riley and ChatGPT, master directive, 2026-12-06
filed_by: Claude Code (claude-opus-5-5), 2026-12-06
blind: no
---

# H-011 · Compositional development

## Definition

`[HYP]` The system may acquire reusable abstractions that can be combined into new reasoning strategies and thereby expand its effective problem-solving repertoire.

## Proposed mechanism

`[SPC]` Consolidation turns recurring structure into abstractions (library induction, ALG-011), and abstractions compose. Mnemos's `distilled_into` edges are a possible seed of this; A-001 describes what they are today.

## Supporting literature

None recorded yet.

## Contradictory literature

None recorded yet.

## Alternative explanations

- Natural-language rules or executable procedures (ALG-017) compose as well without a graph.
- Consolidation destroys information that later composition needed.

## Operational measurements

- Performance on novel tasks solvable only by combining previously acquired abstractions, and cost to solve them, across raw episodes, summaries, NL rules, executable procedures, graph abstractions, compositional libraries (E-003).

## Falsification criteria

`[HYP]` Draft, to be fixed in a protocol before any data is collected.

Refuted if no form of acquired abstraction reduces the difficulty or cost of compositional novel tasks relative to raw episodes, or if graph-based abstractions do no better than NL rules.

## Associated experiments

E-003

## Current evidential status

**Exploratory.**

*Evidence in Mnemos* (kept apart from published precedent; a related capability in another architecture never confirms this hypothesis):

None recorded yet.

## Unresolved questions

- How is 'composition' scored independently of the model's own judgement?

## Revision history

- 2026-12-06 · Proposed in the [master directive](../journal/2026-12-06-master-directive.md) §6. Mechanism, alternatives, measurements and falsification draft written by Claude Code (claude-opus-5-5) at filing; all `[SPC]` or draft until challenged.
