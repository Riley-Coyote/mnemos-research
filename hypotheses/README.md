---
author: Claude Code
model: claude-opus-5-5
harness: Claude Code (cloud)
date: 2026-12-06
blind: no
source: index; written at filing
---

# Hypotheses

The registry: the scientific backbone of the initiative. Each hypothesis has a
persistent ID that agents, conversations, code and experiments can cite.
Definitions follow the [master directive](../journal/2026-12-06-master-directive.md) §6;
H-001…H-008 were first stated in [the founding plan](../journal/2026-12-06-founding-plan-astra.md).

| ID | Hypothesis | Status | Tested by |
| --- | --- | --- | --- |
| [H-001](H-001-frozen-model-cumulative-competence.md) | **External continual learning** · A frozen foundation model coupled to an adaptive persistent architecture can exhibit cumulative, measurable improvement in competence through experience. | Related published evidence · untested in Mnemos | E-001A/B, E-007 |
| [H-002](H-002-topology-independent-of-content.md) | **Structural contribution** · The learned relational organization of a memory graph contributes to cognitive performance beyond the informational content of its individual memories. | Mechanism verified in Mnemos; contradicting evidence at defaults; competence untested | E-001A/B, E-008 |
| [H-003](H-003-semantic-plasticity-durable-adaptation.md) | **Semantic plasticity** · Experience-dependent changes to the accessibility, relationships, and organization of semantic memory can produce durable changes in subsequent reasoning and behavior. | Untested in Mnemos | E-002 |
| [H-004](H-004-organization-transfers-across-models.md) | **Cognitive portability** · Some externally acquired cognitive competence can survive migration between different foundation models. | Related published evidence · untested in Mnemos | E-004 |
| [H-005](H-005-learning-to-learn-efficiency.md) | **Learning acceleration** · Accumulated cognitive organization can improve the efficiency with which subsequent knowledge and capabilities are acquired. | Untested in Mnemos | E-007 |
| [H-006](H-006-minimal-developmental-primitives.md) | **Minimal developmental kernel** · A relatively small set of architectural primitives may be sufficient to produce useful, increasingly complex cognitive organization. | Exploratory | E-008, G-04A/B |
| [H-007](H-007-architecture-improves-own-learning.md) | **Recursive cognitive development** · A persistent architecture may eventually support bounded improvements to the mechanisms through which it learns and develops. | Exploratory | G-04B v5 |
| [H-008](H-008-continuity-in-relational-organization.md) | **Structural continuity** · Some measurable dimensions of cognitive and behavioral continuity may be encoded in persistent relational organization rather than individual memory contents alone. | Exploratory | — |
| [H-009](H-009-developmental-path-dependence.md) | **Developmental path dependence** · Systems exposed to identical collections of experiences in different sequences may develop measurably different cognitive organization and behavioral dispositions. | Exploratory | E-005 |
| [H-010](H-010-cognitive-resilience.md) | **Cognitive resilience** · A sufficiently developed adaptive memory architecture may recover acquired competence following partial disruption, memory loss, or structural damage. | Exploratory | E-006 |
| [H-011](H-011-compositional-development.md) | **Compositional development** · The system may acquire reusable abstractions that can be combined into new reasoning strategies and thereby expand its effective problem-solving repertoire. | Exploratory | E-003 |

## Two kinds of evidence, kept apart

Every file separates **published precedent** (Supporting / Contradictory
literature) from **evidence in Mnemos** (under Current evidential status). A
related capability in another architecture never confirms a hypothesis here.
Literature counts only at level `read` or better (see `literature/README.md`);
on 2026-12-06 nothing had reached that level.

## Statuses

`Exploratory` → `Untested in Mnemos` → `Preregistered` → `Supported` /
`Refuted` / `Mixed` → `Revised` (as a new ID that cites the old) or `Retired`.
"Related published evidence" can sit beside any of these. Hypotheses are never
deleted; a refuted one stays with its evidence. Agreement between agents is not
evidence: do not raise a status because several agents repeat a claim.

## Sections in every file

Definition · Proposed mechanism · Supporting literature · Contradictory
literature · Alternative explanations · Operational measurements ·
Falsification criteria · Associated experiments · Current evidential status ·
Unresolved questions · Revision history.

## Adding one

Copy [`_TEMPLATE.md`](_TEMPLATE.md) to `H-###-short-slug.md` with the next free
number, fill every section ("None recorded yet." rather than leave one out),
add a row above, and open a pull request. Researchers working **blind** do not
edit these files; they report into their own folders.
