# Hypotheses

The registry. The scientific backbone of the initiative: each hypothesis has a
persistent ID that agents, conversations, code and experiments can cite.

| ID | Hypothesis | Status | Tested by |
| --- | --- | --- | --- |
| [H-001](H-001-frozen-model-cumulative-competence.md) | Frozen-model systems can acquire cumulative competence through external cognitive structures. | Related empirical evidence | E-001 |
| [H-002](H-002-topology-independent-of-content.md) | Learned graph topology contributes to cognition independently of stored content. | Untested in Mnemos | E-001 |
| [H-003](H-003-semantic-plasticity-durable-adaptation.md) | Semantic plasticity can produce durable behavioral adaptation. | Untested in Mnemos | — |
| [H-004](H-004-organization-transfers-across-models.md) | Acquired cognitive organization can transfer between foundation models. | Related empirical evidence | E-001 |
| [H-005](H-005-learning-to-learn-efficiency.md) | External cognitive architecture can improve the efficiency of subsequent learning. | Untested in Mnemos | — |
| [H-006](H-006-minimal-developmental-primitives.md) | A minimal set of developmental primitives can produce complex cognitive organization. | Exploratory | G-04 |
| [H-007](H-007-architecture-improves-own-learning.md) | The architecture can improve its own learning mechanisms. | Exploratory | G-04 |
| [H-008](H-008-continuity-in-relational-organization.md) | Some dimensions of cognitive continuity are encoded in relational organization. | Exploratory | — |

"Related empirical evidence" means published work bears on the claim; it has
not been checked in Mnemos. On 2026-12-06 the related papers had been confirmed
to exist but not yet read (see `literature/`).

## Statuses

`Exploratory` → `Untested in Mnemos` → `Preregistered` → `Supported` /
`Refuted` / `Mixed` → `Revised` (as a new ID that cites the old) or `Retired`.

"Related empirical evidence" can sit beside any of these. A hypothesis is never
deleted; a refuted one stays here with its evidence. We should be equally
willing to document a hypothesis being disproven as one being confirmed.

## Adding one

Copy [`_TEMPLATE.md`](_TEMPLATE.md) to `H-###-short-slug.md` with the next
free number, fill every section (write "None recorded yet." rather than leave
one out), add a row above, and open a pull request.

Only someone **not blind** to the garden hypotheses should edit these files.
Blind researchers report into `results/` or `architecture/` instead.
