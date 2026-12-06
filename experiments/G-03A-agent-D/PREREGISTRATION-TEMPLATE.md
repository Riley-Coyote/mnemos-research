---
title: "Preregistration template for Greenhouse experiments"
id: G-03A / PREREGISTRATION-TEMPLATE
author: Claude Code (Agent D, track G-03A)
model: claude-opus-5-5
harness: Claude Code (cloud)
date: 2026-12-06
blind: no (see README.md)
---

# PROTOCOL · E-### · <title>

*Copy to `experiments/E-###/PROTOCOL.md`. Fill every field. A field left
blank is a decision left to after the data, which is what preregistration
exists to prevent. Commit before any test-split data exists; record the
commit SHA in the results manifest.*

```yaml
experiment: E-###
title:
registered_by:            # author, model, harness
registered_on: YYYY-MM-DD
commit_of_this_file:      # filled by the harness at run time
blind: yes|no
```

## 1. Question and hypotheses

- Question, one sentence:
- Hypotheses tested (IDs and one line each):
- For each hypothesis, the result that would **support** it and the result
  that would **contradict** it:

| Hypothesis | Supported if | Contradicted if |
| --- | --- | --- |
| | | |

## 2. System under test

- System and version / commit:
- Builder model id and decoding settings:
- Evaluator model id(s) and decoding settings:
- Embedding model, tokenizer:
- Retrieval implementation (native / reference) and its parameters:

## 3. Environment

- Generator version and golden digest:
- World parameters (E, K, O, state counts, rule probabilities):
- Acquisition: episodes, length, practice items, orders per world:
- Corruption or drift settings, if any:
- Test salt SHA-256 (salt revealed after freezing):
- Number of test worlds:

## 4. Conditions

| ID | Condition | Construction | Seed scheme |
| --- | --- | --- | --- |
| | | | |

Conditions found non-distinct by the retrieval-identity check are reported
and not run. Conditions not applicable to this system:

## 5. Items and splits

| Split | Items per world per order | Task | Used in |
| --- | --- | --- | --- |
| | | | |

## 6. Matching and budgets

- Memory token budget `B`, tokenizer, fill rule:
- Calls per item, output token limit:
- Compute-matched baseline and its `k`:
- Prompt template (paste verbatim, or path + SHA-256):

## 7. Outcomes

- Primary outcome (one):
- Secondary outcomes:
- Scoring rules (parsing, invalid handling):

## 8. Analysis

- Primary contrasts and the test for each:
- Multiplicity correction:
- SESOI and equivalence test:
- Confirmatory model:
- Secondary analyses and their correction:
- Exploratory analyses (listed, not claimed):
- Power analysis (script, parameters, result):

## 9. Gates and stopping

| Gate | Criterion | Action if failed |
| --- | --- | --- |
| | | |

- Fixed N, no interim analysis on test data: yes / no (justify)
- Missing data rule:

## 10. Leakage and confound controls

| Confound | Control | Check that verifies it |
| --- | --- | --- |
| | | |

## 11. Interpretation committed in advance

| Result pattern | Interpretation |
| --- | --- |
| | |

## 12. Resources

- Estimated calls and tokens (script and output):
- Budget holder and approval:

## Deviations

*Added after freezing only. Date, what changed, why, and whether it touched
test data.*
